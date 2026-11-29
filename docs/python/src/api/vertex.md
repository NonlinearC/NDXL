# Vertex
The `vertex` module defines the `vertex` wrapper class, which represents a node in a graph.
Each vertex is described by its array of time-dependent parameters $\vec{x}$ called its [state vector][ndxl.vertex.vertex.state], and set of time-invariant parameters $\mathcal{P}$ (constants) defined by the `args` parameter during [construction][ndxl.network.network.create_vertex].

## Dynamics
Vertex dynamics describe the evolution of $\vec{x}$ over time $t$ as IVPs.
In `NDXL`, they are described by `Python callable`s with the signature `dynamics(vert, x, t, *args)`, where `vert` is the calling vertex.
For example, if we want the dynamics of a vertex to follow $\frac{dx}{dt} = Axt;~x(t=0)=1$, in `Python` we would write:

```python
import ndxl

def dynamics(vert, x, t, A):
	return A * x * t

nwk = ndxl.create_network()
v = nwk.create_vertex(1., dynamics=dynamics)
nwk.simulate(4.)
```

The return value must either be a scalar or an iterable with the same shape as `x`.

## Noise
Vertex noise imposes random fluctuations on the state vector in the form of Brownian motion.
In `NDXL`, they are described by `Python callable`s with the signature `noise(vert, x, t, *args)`, where `vert` is the calling vertex.
For example, if we want to modify the above example to be subject to a constant noise amplitude of $1.5$, in `Python` we would write:

```python
import ndxl

def dynamics(vert, x, t, A):
	return A * x * t

def noise(vert, x, t, A):
	return 1.5

nwk = ndxl.create_network()
v = nwk.create_vertex(1., dynamics=dynamics, noise=noise)
nwk.simulate(4., method="heun")
```

The return value must either be a scalar or an iterable with shape `(`[`dimension`][ndxl.vertex.vertex.dimension]`, `[`noise_dimension`][ndxl.vertex.vertex.noise_dimension]`)`.
See the [channel](channel.md) page for more information.

## Callbacks
Vertex callbacks are evaluated after a successful integration step, enabling post-step modification of the object.
In `NDXL`, they are described by `Python callable`s with the signature `cb(vert, x, t, *args)`, where `vert` is the calling vertex.
For example, we modify the above example to reset $x$ to $x_0$ at $t=2$.

```python
import ndxl

def dynamics(vert, x, t, A):
	return A * x * t

def noise(vert, x, t, A):
	return 1.5

def cb(vert, x, t, A):
	if t == 2.:
		x[0] = x.initial_state

nwk = ndxl.create_network()
v = nwk.create_vertex(1., dynamics=dynamics, noise=noise, cb=cb)
nwk.simulate(4., method="heun", tstops=2.)
```

Callbacks must have no return value (or return `None`).

::: ndxl.vertex