# Simulating Networks With Dynamic Topologies {#dynnet}
\note This page assumes familiarity with the basic layout and API usage described in the main @ref examples page.

\note The full code for these examples can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/NDXL/examples/failing-vertices/)</b>.

The focal point of `NDXL`'s architecture is its ability to simulate dynamic networks, which we @ref dyntop "outlined earlier".
This is facilitated first by constructing the network in the reverse order to convention: instead of defining our vertices and edges, then building a static network, we construct the agents directly on a pre-existing network host object.
Agents can therefore be added during simulation, though there are general guides for "when in a simulation" to do this.
For clarity on this process, we distinguish between <b>calculation</b> (something that evolves an agent's state vector) and <b>modification</b> (something that alters the dynamics, noise, `void* params`, callback, or existence of an agent).

### Agent dynamics (@ref NDXLVertexDynamics "NDXLVertexDynamics"; @ref NDXLEdgeDynamics "NDXLEdgeDynamics") and noise functions (@ref NDXLVertexNoise "NDXLVertexNoise"; @ref NDXLEdgeNoise "NDXLEdgeNoise") must ONLY be used for calculation
These functions are called multiple times per step, because all integration methods have multiple stages
Steps in an adaptive stepping algorithm may also fail, triggering a retry on the same initial time with a smaller step.
Furthermore, intermediate stages are evaluated at fractional increments of the time step between the previous and next step, meaning any modifications in these functions would happen at different times, on different scales, multiple times per step.
Such modifications could therefore cause, among other issues: unexpected arithmetic errors, numerical instability, and incorrect error calculations.
The only direct modifications that should be done in dynamics functions are in-place to the calling agent's state vector (in which case, the derivative should likely return zero as you are effectively providing the analytical solution).

<b>Your program may crash depending on which guidelines are not followed - and even if it doesn't, your simulation will likely be very, very wrong!</b>

### Agent callbacks (@ref NDXLVertexCallback "NDXLVertexCallback"; @ref NDXLEdgeCallback "NDXLEdgeCallback") must ONLY be used for calculation and modification of the calling agent
Callbacks are only evaluated once at the end of a successful time step, so modifications made will take effect on the next step.
You could even use the callback of one agent to destroy the calling agent (though this should be the last action taken in the callback to avoid dereferencing `NULL`).

<b>NEVER must one agent's callback modify a different agent in any way, as this could cause issues with the internal network array layouts, leading to duplicate evaluations, out-of-bounds reads/writes, and/or crashes.</b>

### Network callbacks (@ref NDXLNetworkCallback "NDXLNetworkCallback") can be used for calculation and modification
A network callback is like Annie Oakley: anything the agent callback can do, the network callback can do better.

Network callbacks, as we have seen before, are primarily used to capture simulation output over the whole network as once.
In the context of dynamic networks, they are also typically used to

- Update the states of agents based on network wide rules
- Evaluate agents and add or remove agents based on certain criteria
- Reconfigure the topology by changing edge properties

## Failing Vertices {#failvert}
As an introductory example, let us consider a network with \f$10\f$ homogeneous vertices whose state vectors evolve according to

\f[
    \frac{dx}{dt} = xt
\f]
\f[
    x_0 = 1
\f]

Each vertex is then given a unique "upper limit" to their state, uniformly random between \f$0.5\f$ and \f$7\f$.

```c
// ...

int dynamics(NDXLVertex* vert, double* dx, double* x, double t, void* p)
{
	dx[0] = x[0] * t;
	return 0;
}

int main(int argc, char** argv)
{
	NDXLNetwork* nwk = ndxlCreateNetwork(NULL);
	
	// Prepare initial state and space for each vertex's `void* params`
	double x0 = 1.0;
	double ulim[10];
	
	// Create vertices
	for (int i = 0; i < 10; i++)
	{
		// Define the upper limit
		ulim[i] = randdbl(0.5, 7.0);
		
		ndxlCreateVertex(nwk, &x0, 1, dynamics, NULL, NULL, 0, NULL, 0.0, 0.0, ulim + i);
	}
}
```

What makes this network dynamic is the upper limit: if the state of a vertex reaches or exceeds this limit, the vertex "fails" and is removed from the network.
To do this, we'll define a vertex callback which destroys its called if this condition is met.

```c
// ...

int callback(NDXLVertex* vert, double* x, double t, void* p)
{
	// Extract limit from `void* params`
	double limit = ((double*)p)[0];
	
	if (x[0] >= limit)
	{
		// We can check "which" vertex was destroyed by accessing its absolute index ("how manieth" vertex in the network's lifetime)
		printf("Vertex %d destroyed at t = %f\n", ndxlGetVertexIndex(vert), t);
		ndxlDestroyVertex(vert);
	}
	
	// Importantly, we do not operate on `vert` after it has been destroyed
	return 0;
}

// ...
```

We can then set the callback of each vertex either by modifying the creation loop...

```c
// ...

int main(int argc, char** argv)
{
	// ...
	
	// Create vertices
	for (int i = 0; i < 10; i++)
	{
		ulim[i] = randdbl(0.5, 7.0);
		ndxlCreateVertex(nwk, &x0, 1, dynamics, NULL, NULL, 0, callback, 0.0, 0.0, ulim + i);
	}
}
```

...or post-creation using @ref ndxlSetVertexCallback().

```c
// ...

int main(int argc, char** argv)
{
	// ...
	
	// Create vertices
	for (int i = 0; i < 10; i++)
	{
		ulim[i] = randdbl(0.5, 7.0);
		ndxlCreateVertex(nwk, &x0, 1, dynamics, NULL, NULL, 0, NULL, 0.0, 0.0, ulim + i);
	}
	
	// Assign callbacks
	for (size_t i = 0; i < ndxlGetNetworkOrder(nwk); i++)
		ndxlSetVertexCallback(ndxlNetworkVertex(nwk, i), callback);
}
```

Before simulating the network, there is one thing we need to decide, namely, time scale.
Because `callback` is evaluated after each successful time step, a vertex could be destroyed much later than it is supposed to be; consider, for example:

- Vertex \f$1\f$ has state \f$3\f$ at time \f$2\f$ with a `limit` of \f$5\f$
- The next time step size is 1.7, taking us to time \f$3.7\f$
- At \f$t=3.7\f$, vertex \f$1\f$ has a state of \f$6\f$, meaning it will be destroyed
- But \f$6\f$ is so much larger than \f$5\f$ that it should have been destroyed quite some time before \f$3.7\f$

Ordinarily this is solved with a continuous condition checker e.g., continuous callbacks in Julia's <b>[`DifferentialEquations.jl`](https://docs.sciml.ai/DiffEqDocs/stable/)</b>, or events in Python's <b>[`SciPy`](https://scipy.org/)</b>.
However, `NDXL` does not (yet) have a mechanism for this, so we must instead poll the callback on such a small time scale that the time of each vertex's destruction is sufficiently accurate.
We could do this in one of two ways:

- Use an adaptive method with time stops at regular intervals
- Use a static method with a very small step size

Efficiency points us to the second option, so we will use @ref ndxlNetworkSimulateRalston() with \f$h=10^{-3}\f$.
We will also print the number of vertices in `nwk` afterwards to verify the agents have all been destroyed.

```c
// ...

int main(int argc, char** argv)
{
	// ...
	
	ndxlNetworkSimulateRalston(nwk, 2.0, 1e-3, NULL);
	printf("After simulation, network has %d vertices left\n", ndxlGetNetworkOrder(nwk));

	return 0;
}
```

The simulation outputs to `stdout`:

```
Vertex 5 destroyed at t = 0.001000
Vertex 4 destroyed at t = 0.544000
Vertex 3 destroyed at t = 0.967000
Vertex 0 destroyed at t = 1.098000
Vertex 8 destroyed at t = 1.724000
Vertex 7 destroyed at t = 1.750000
Vertex 6 destroyed at t = 1.821000
Vertex 2 destroyed at t = 1.919000
Vertex 9 destroyed at t = 1.929000
Vertex 1 destroyed at t = 1.960000
After simulation, network has 0 vertices left
```

To see how one failure can induce another, and how agents can be re-added to a network, see @ref dynpow.