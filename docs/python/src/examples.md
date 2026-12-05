# Basic Network
The examples shown here are those used in the `NDXL` publication.
For a brief introductory example using the Kuramoto model, see the <b>[`NDXL` Python repository](https://github.com/NonlinearC/NDXL/tree/main/bindings/python)</b>.

We strongly recommend reading through the previous sections before continuing with the examples, as this section assumes familiarity with network construction, simulation output capture, dynamics, noise, state vectors, and simulation methods.

<b>NOTE:</b> This is NOT a replacement for the <b>[API documentation](api/index.md)</b>, which provides detailed explanations on functions, classes, and error codes in `NDXL`. The sections should be absorbed in tandem.

## Getting Started

!!! note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/getting-started/)</b>.

The core object in `NDXL` is a <b>[network](api/network.md/#ndxl.network.network)</b>, which is a (initially empty) host object for creating vertices, edges, and noise channels, and which later is used to <b>[simulate](api/network.md/#ndxl.network.network.simulate)</b> networks.
We will start by defining an empty network using <b>[create_network](api/network.md/#ndxl.network.create_network)</b>, which takes in a single parameter, an `*args` tuple containing any extra data we want the network to use.
We will leave this empty for now, since we do not yet have any data the network should rely on.

```python
import ndxl
import numpy as np

nwk = ndxl.create_network()
```

We now need to populate `nwk` with some vertices, so that we have components to simulate.
Each vertex needs a <b>[dynamics function](dynamics.md)</b> that describes how its state vector evolves over time $t$, expressed as a time ordinary differential equation (ODE).
For example, if we want a vertex wtih state vector $\vec{x}$ to evolve according to

$$
\frac{d\vec{x}}{dt} = A\vec{x}t
$$

where $A$ is some constant, and $\vec{x}$ has one element (is a scalar), then in `NDXL` we write:

```python
# ...

def dynamics(vert, x, t, A):
	return A * y * t
```

\note The `# ...` comments are used throughout the documentation to indicate "same as before".

In our function, we exctract $A$ from the user-defined `*args` that we will pass to the vertex constructor, and the differential equation is the return value.
We can now create the vertex, baring in mind that whatever `*args` we pass to the vertex will be unpacked on a call to the `dynamics` function.

```python
v = nwk.create_vertex(
	1.,					# Inital value x(t=0) = x0
	dynamics=dynamics,	# State vector evolution
	args=2.				# A
)
```

We could now simulate `nwk`, but we have no way of retrieving the simulated outputs, as `NDXL` does not automatically store these.
To capture simulation output, we use a <b>[discrete callback](getting-started/#output-capture)</b> that operates on the network object.
Here, we will append the current time `t`, state vector of `v`, to `Python list`s associated with the network.

```python
# Alter network construction to use two lists for output capture
nwk = ndxl.create_network([], [])

# Vertex creation as before
v = nwk.create_vertex(1., dynamics=dynamics, args=2.)

# Define output capture callback
def cb(net, t, t_eval, x_eval):
	t_eval.append(t)
	x_eval.append(net.vertices[0].state[0])
```

We are now ready to simulate our network using one the <b>[simulate](api/network.md/#ndxl.network.network.simulate)</b> function on `nwk`.
We will use the default Dormand-Prince Runge-Kutta pair of order 5(4) to integrate the network agents.
Integration starts at the network's current local simulation time, which is set to `0` by default when we created the network, and we simply specify the duration of the simulation.
We can also verify the success of the simulation by checking the return value against <b>[NDXL_ERR](api/core.md/#ndxl.core.NDXL_ERR)</b>.

```python
res = nwk.simulate(
	2.5,	# Simulation duration
	cb=cb	# Output capture callback
)

if res == NDXL_ERR:
	ndxl.print_error()
```

If the network successfully simulates, `nwk.params[0]` and `nwk.params[1]` will contain respectively the evaluated times, and the state of `v` at those times.
We can compare the outputs to the analytical solution of our dynamics function, which is

\f[
    x(t) = \exp{\left(\frac{A}{2}t^2\right)}
\f]

given that \f$x(t=0)=1\f$.
We plot the analytical and numerical solutions using a plotting library like <b>[matplotlib](https://matplotlib.org/)</b>.

```python
import matplotlib.pyplot as plt
import ndxl
import numpy as np

# ...

# Analyical solution
t_ana = np.linspace(0., 2.5, 50)
x_ana = np.exp(t_ana**2)

# Visualisation
plt.plot(nwk.params[0], nwk.params[1], label="Numerical solution")
plt.plot(t_ana, x_ana, ls='--', label="Analytical solution")
plt.xlabel("Time, $t$")
plt.ylabel("$x=f(x,~t)$")
plt.legend(loc="upper left")
plt.savefig("states.png", bbox_inches='tight')
```

![States](examples/getting-started/example.png)

Congratulations! You have successfully set up and simulated your first network in `NDXL`.
The remainder of the examples cover:

- Multiple agents, defining topologies, and injecting perturbations using the <b>[Kuramoto model](examples/kuramoto-model/km.md)</b>
- Simulating higher-order dynamics using the <b>[N-body problem](examples/many-body/nbody.md)</b>
- Networks with heterogeneous dynamics using the <b>[Lotka-Volterra model](examples/lotka-volterra/lv.md)</b>
- Delay differential equations (DDEs) using the <b>[optimal velocity model](examples/traffic-flow/ovm.md)</b>
- Stochastic differential equations (SDEs) using an <b>[Ornstein-Uhlenbeck particle ensemble](examples/ornstein-uhlenbeck/ou.md)</b>
- Dynamic topologies:
    - <b>[Failing vertex model](examples/dynnet-simple/dynnet.md)</b>
    - <b>[Cascading failure in a power grid](examples/dynnet-cascfail/pgrid.md)</b>
    - <b>[Cascading failure due to generator addition](examples/dynnet-cascfail/pgrid-restore.md)</b>