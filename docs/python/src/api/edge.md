# Edge
The `edge` module defines the `edge` wrapper class, which represents a coupling between two nodes in a graph.
Each edge is described by its array of time-dependent parameters $\vec{y}$ called its [state vector][ndxl.edge.edge.state], and set of time-invariant parameters $\mathcal{Q}$ (constants) defined by the `args` parameter during [construction][ndxl.network.network.create_edge].

## Dynamics
Edge dynamics describe the evolution of $\vec{y}$ over time $t$ as IVPs.
In `NDXL`, they are described by `Python callable`s with the signature `dynamics(ed, y, t, *args)`, where `ed` is the calling edge.
For example, if we want the dynamics of a edge to follow $\frac{dy}{dt} = Ayt;~y(t=0)=1$, in `Python` we would write:

```python
import ndxl

def dynamics(ed, y, t, A):
	return A * y * t

nwk = ndxl.create_network()
v1 = nwk.create_vertex()
v2 = nwk.create_vertex()
v1.create_edge(v2, 1., dynamics=dynamics)
nwk.simulate(4.)
```

The return value must either be a scalar or an iterable with the same shape as `y`.
Note that we first created `v1` and `v2`, as an edge needs to be created between two vertices.

## Noise
Edge noise imposes random fluctuations on the state vector in the form of Brownian motion.
In `NDXL`, they are described by `Python callable`s with the signature `noise(ed, y, t, *args)`, where `ed` is the calling edge.
For example, if we want to modify the above example to be subject to a constant noise amplitude of $1.5$, in `Python` we would write:

```python
import ndxl

def dynamics(vert, y, t, A):
	return A * y * t

def noise(vert, y, t, A):
	return 1.5

nwk = ndxl.create_network()
v1 = nwk.create_vertex()
v2 = nwk.create_vertex()
v1.create_edge(v2, 1., dynamics=dynamics, noise=noise)
nwk.simulate(4., method="heun")
```

The return value must either be a scalar or an iterable with shape `(`[`dimension`][ndxl.edge.edge.dimension]`, `[`noise_dimension`][ndxl.edge.edge.noise_dimension]`)`.
See the [channel](channel.md) page for more information.

## Callbacks
Edge callbacks are evaluated after a successful integration step, enabling post-step modification of the object.
In `NDXL`, they are described by `Python callable`s with the signature `cb(ed, y, t, *args)`, where `ed` is the calling edge.
For example, we modify the above example to reset $y$ to $y_0$ at $t=2$.

```python
import ndxl

def dynamics(vert, y, t, A):
	return A * y * t

def noise(vert, y, t, A):
	return 1.5

def cb(vert, y, t, A):
	if t == 2.:
		y[0] = y.initial_state

nwk = ndxl.create_network()
v1 = nwk.create_vertex()
v2 = nwk.create_vertex()
v1.create_edge(v2, 1., dynamics=dynamics, noise=noise, cb=cb)
nwk.simulate(4., method="heun", tstops=2.)
```

Callbacks must have no return value (or return `None`).

::: ndxl.edge