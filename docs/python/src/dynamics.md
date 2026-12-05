# Dynamics, Noise, and Callbacks
In [network construction](network-construction.md), we saw how to create a host `network` object on which to eventually create and simulate vertices and edges.
We also discussed what is meant by a "state vector" on the <b>[previous page](state-vectors.md)</b>.
Dynamics and noise are the next step in the `NDXL` workflow: once we have our state vectors, we need to define how they evolve over time.

## Creating a Vertex
The first object we will create is a <b>[vertex](api/vertex.md)</b>, which can be thought of as the resident components of the system we want to simulate:

- Indidivuals in an ecological predator-prey model
- Generators and loads in a power grid
- Machines in a client-server model

Vertices must be present in the network before we can create any edges, as an `edge` is always constructed between two vertices.
We use <b>[create_vertex](api/network.md/#ndxl.network.network.create_vertex)</b> directly on the `network` object to create a `vertex`.

```python
v1 = nwk.create_vertex()
```

Created `vertex` objects are registered with their host network, so you do not need to maintain a reference like `v1` unless you want to specifically modify/access properties of that vertex later (though you could also use <b>[nwk.vertices](api/network.md/#ndxl.network.network.vertices)</b> to get a full list of vertices currently residing in `nwk`).

## Vertex Dynamics
As it stands, `v1` is currently a very boring vertex - it has a <b>[state vector](state-vectors.md)</b> containing a single $0$, and no state evolution of any kind.
We will retain the initial conditions $x(t=0)=0$ for now, and define the rest of the IVP that the state should evolve according to.
We will use the same function as in the <b>[introductory example](getting-started.md)</b>, and assign it to the vertex using its [`dynamics setter`](api/vertex.md/#ndxl.vertex.vertex.dynamics).

```python
def dynamics(vert, x, t):
	return t

v1.dynamics = dynamics
```

The return value must have the same shape as `x`; it may also be a scalar if either:

- `x` itself is also a scalar
- all elements of `x` must have the same return value

Assigning the dynamics could alternatively have been done in the vertex constructor:

```python
def dynamics(vert, x, t):
	return t

v1 = nwk.create_vertex(func=dynamics)

# Or using a lambda:

v1 = nwk.create_vertex(func=lambda v, y, t: t)
```

As an example of a heterogeneous network, we will create a new vertex `v2` that has a different initial state vector and dynamics function.
We will then simulate the network and plot both outputs - recall that output capture is done via a <b>[network callback](getting-started.md/#output-capture)</b>.

```python
nwk = ndxl.create_network([], [], [])

# Ellipses here indicate "same as before"
v1 = nwk.create_vertex(...)

# Initial state of 1
v2 = nwk.create_vertex(1., dynamics=lambda v, y, t: -0.5 * y)

# Output capture and simulation as before
def cb(net, t, t_eval, x1_eval, x2_eval):
	t_eval.append(t)
	x1_eval.append(net.vertices[0].state[0])
	x2_eval.append(net.vertices[1].state[0])

# Let's use a different integration method for variety
nwk.simulate(2., method=ndxl.methods.cashkarp, cb=cb)
```

![Mixed States](examples/dynamics/dynamics.png)

## Vertex Noise {#vertnoise}
Vertices subject to a stochastic process require two additional components for modelling: a noise function, which returns its diffusion matrix, and an array of <b>[noise channels](api/channel.md/#ndxl.channel.channel)</b> that drive the stochastic process itself.
The number of columns in the diffusion matrix is equal to the number of noise channels affecting the vertex, called its <b>[noise dimension](api/vertex.md/#ndxl.vertex.vertex.noise_dimension)</b>.
When we define a noise function in `Python`, its return value is the diffusion matrix, which may be scalar if either:

- the shape of the diffusion matrix is `(1, 1)`
- all elements of the diffusion matrix must have the same value

```python
def noise(vert, x, t):
	return 0.25

# Assign the noise function at creation
v1 = nwk.create_vertex(dynamics=lambda v, y, t: t, noise=noise)
```

!!! note
    You can also set the noise function using the <b>[noise setter](api/vertex.md/#ndxl.vertex.vertex.noise)</b> e.g., `v1.noise = noise`.
    However, this should only be done once the noise channels for the vertex have been established - doing this without specifying `channels` will nullify the stochastic contribution entirely!

By default, if no noise channels are specified during creation, a new noise channel is created and assigned to the vertex.
We can also specify channels ourselves; this is useful if we want multiple agents to be affected by the same channels.

```python
def noise(vert, x, t):
	return 0.25

# Create two channels
c1 = nwk.create_channel()
c2 = nwk.create_channel()

# Assign the noise function at creation
v1 = nwk.create_vertex(dynamics=lambda v, y, t: t, noise=noise, channels=[c1, c2])
```

In this case, the $0.25$ returned by `noise` will be the amplitude across both channels; the diffusion matrix is a constant $[0.25,~0.25]$.
If another agent uses `c1` and/or `c2`, the same Wiener incremenets will be used to calculate their diffusion component, even if the noise function itself differs.

We retain the second vertex `v2` from earlier, which has no noise function or channels.
However, because `v1` is now described by a stochastic differential equation (SDE), we are forced to use one of the stochastic solvers:

- Heun-Euler adaptive Stratonovich solver of strong order 1: `ndxl.methods.heun` or the string `"heun"`
- Euler-Maruyama static It&ocirc; solver of strong order 0.5: `ndxl.methods.euler` or the string `"euler"`

This would be true even if a million agents were purely deterministic and only one stochastic; the moment stochastic agents are present, one of these solvers must be used.
The process for simulating SDEs in `NDXL` is further explained in the <b>[SDE example](examples/ornstein-uhlenbeck/ou.md)</b>.

```python
nwk.siumulate(2., method=ndxl.methods.heun)

# Alternatively

nwk.siumulate(2., method="heun")
```

![Noisy States](examples/dynamics/noise.png)

## Vertex Callbacks
Callbacks run after a successful simulation step, providing a mechanism to make modifications to the network and/or agent state-vectors after each time step.
We'll modify the above example to set the noise function of `v1` to `None` (no noise) at $t=1$ so that it follows a purely deterministic path thereafter.

```python
def vertex_cb(vert, x, t):
	if t == 1.:
		vert.noise = None

v1.callback = vertex_cb
```

Because Heun-Euler is an adaptive method, we are not guaranteed the condition `t==1` will ever evaluate to true.
We therefore specify that the solver must evaluate $t=1$ using the <b>[`tstops` parameter](api/network.md/#ndxl.network.network.simulate)</b> in the `simulate` function.

```python
nwk.siumulate(2., method=ndxl.methods.heun, tstops=1.)
```

Let us add also a callback to `v2` at $t=1.5$ to set its state to $1.25$, simulating a perturbation event.
We then also update the `tstops` parameter to also stop at $t=1.5$.

```python
def v2_cb(vert, x, t):
	if t == 1.5:
		# Modify via index as `x` is an array view
		x[0] = 1.25

v2.callback = v2_cb

nwk.siumulate(2., method=ndxl.methods.heun, tstops=[1., 1.5])
```

![Callback States](examples/dynamics/callback.png)

## Edges
The dynamics, noise, and callback signatures for <b>[`edges`](api/edge.md)</b> are identical to that for vertices.
We will wrap up all the concepts in one go, by defining an edge between `v1` and `v2` with the following dynamics, noise, and callback functions.

```python
def edge_dynamics(ed, y, t):
	# Take the sine of the difference between destination and source vertex states
	return np.sin(ed.dest.state - ed.src.state)

def edge_noise(ed, y, t):
	# Time-dependent amplitude, one channel
	return 0.15 * t**2

def edge_cb(ed, y, t):
	if t == 1.75:
		y[0] = 0.
```

For the channels, we will assign `c1` to the edge to show how noise channels can be shared without necessarily sharing noise functions.

```python
# Edges can be created directly on the source vertex...
v1.create_edge(v2, 0.5, dynamics=edge_dynamics, noise=edge_noise, channels=c1, cb=edge_cb)

# ...or on the network, in which case the first argument becomes the source vertex
nwk.create_edge(v1, v2, 0.5, dynamics=edge_dynamics, noise=edge_noise, channels=c1, cb=edge_cb)

# Don't forget to modify tstops to include 1.75
nwk.siumulate(2., method=ndxl.methods.heun, tstops=[1., 1.5, 1.75])
```

![Edge States](examples/dynamics/edge.png)