# Kuramoto Model

!!! note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/kuramoto-model/)</b>.

Adding multiple agents to a network allows us to simulate a wider variety of dynamical conditions.
As an example, we will simulate a network of $4$ Kuramoto oscillators, where the dynamics for each oscillator describes the evolution of its phase $\theta$ as

$$
\frac{d\theta_i}{dt} = \omega_i + \frac{1}{N_i}\displaystyle\sum_{j=1}^N{K_{ij}\sin{\left(\theta_j - \theta_i\right)}}.
$$

Here, $\omega$ is the eigenfrequency of oscillator $i$, $N_i$ its degree, and $K_{ij}$ the coupling between oscillators $i$ and $j$.
Graphically, each coupling is represented as an edge, so we can compute the coupling term by iterating over the edges and neighbouring vertices of vertex $i$.

```python
# ...

def kuramoto(vert, theta, t, w):
	N_i = vert.degree
	return w + np.sum([e.state * np.sin(vert.neighbour_state(e) - theta) for e in vert.edges]) / N_i
```

Two modifications to the previous code are now required:

1. We need to capture the states across four vertices, not just one
1. We need to define the edges between the vertices for the `vert.edges` iteration to work

Modifying the network callback is trivial.

```python
# ...

# Five lists: one for time, four for phases
nwk = ndxl.create_network([], [], [], [], [])

# Create oscillators
N = 4
omega = np.random.uniform(0.9, 1.1, size=N)
theta0 = np.random.uniform(-np.pi, np.pi, size=N)
verts = np.empty(4, dtype=ndxl.vertex)
for i in range(N):
	verts[i] = nwk.create_vertex(theta0[i], dynamics=kuramoto, args=omega[i])

# Restructure network callback
def cb(net, t, t_eval, *v_states):
	global N
	t_eval.append(t)
	for i in range(N):
		v_states[i].append(net.vertices[i].state[0])
```

We explicitly store the `vertex` objects returned by `create_vertex` to make edge creation easier.

## Defining the Topology
We will create a ring network with adjacency matrix

$$
\begin{array}{|cccc|}
    0 & 1 & 1 & 0 \\
    1 & 0 & 0 & 1 \\
    1 & 0 & 0 & 1 \\
    0 & 1 & 1 & 0 \\
\end{array}
$$

Although there are eight entries, we will only have four edges, each connecting a unique pair of vertices.
The "duplicate" entries are a result of the edges being undirected i.e., if oscillator $i$ is connected to $j$, then oscillator $j$ is also connected to oscillator $i$ via the same edge.

```python
# ...

# Define adjacency matrix (not strictly necessary, just makes life easier)
coupling = np.array([
	[0, 1, 1, 0],
	[1, 0, 0, 1],
	[1, 0, 0, 1],
	[0, 1, 1, 0]
], dtype=float)

# We will use K = 1 for all edges, and iterate only over the upper triangle of the adjacency matrix to avoid double-counting edges
for i in range(N):
	for j in range(i, N):
		if coupling[i, j] == 1:
			verts[i].create_edge(verts[j], 1.)
```

## Injecting Perturbations
Like network callbacks, we can define discrete callbacks on agents to inject time-based perturbation events.
Here, we reset the phase of oscillator $4$ (`verts[3]`) to zero at $t=2.5$.

```python
# ...

# Define the vertex callback
def vcb(v, y, t, w):
	if t == 2.5:
		y[0] = 0.0

# Set oscillator 4 to use the callback
verts[3].callback = vcb

# Alternatively, we could do this during construction:
verts[3] = nwk.create_vertex(theta0[3], dynamics=kuramoto, args=omega[3], cb=vcb)
```

We can now simulate our network as before; however, as mentioned in the <b>[Forcing Evaluations](../simulation.md/#timestops)</b> section, adaptive methods like `ndxl.dopri` do not guarantee that our target time in our `vcb` callback will be evaluated.
We therefore have two options for ensuring the condition `time == 2.5` eventually evaluates to true:

- Use a static method with a step size $h$ such that $2.5\mod h=0$
- Use the time stops parameter provided by adaptive methods

The first option works in theory, however, there is a computational issue, namely, floating point rounding.
Without convoluting the details:

- Computers have limited precision with which to represent decimal numbers, meaning repeated floating point addition accumulates rounding errors
- This means that, for a hypothetical $h=0.1$, `time` after the first integration step would be $0+0.1=0.1$, however, after the third step it would be $0.30000000000000004$
- So our theory of using $2.5\mod h=0$ is not wrong, but in programming $0.3\neq0.30000000000000004$ - the same might hold true for testing `time == 2.5`

!!! note
	In `NDXL`, networks and agents accumulate time differently. In a static method, agents use repeated addition, which magnifies their floating point error, while networks calculate their current time as their start time plus the number of steps multiplied by the step size. This makes network time "technically" more accurate, but still not fully reliable!

The second approach therefore appears to be our only option.
The `tstops` parameter, like a state vector, is an array containing a list of times the solver must evaluate; the array must be sorted and lie within the interval `[`<b>[network.time](../api/network.md/#ndxl.network.network.time)</b>`, `<b>[network.time](../api/network.md/#ndxl.network.network.time)</b>` + tspan``]`, where `tspan` is the simulation duration (second argument to the simulate function).

```python
# ...

# Simulate with the time stops parameter
nwk.simulate(5., cb=cb, tstops=2.5)
```

Our output verifies the perturbation at `time == 2.5`:

![Kuramoto](kuramoto.png)