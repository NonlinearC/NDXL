# State Vectors
A state vector is the collection of <b>time-dependent</b> parameters that uniquely define a particular agent.
These can be a scalar or iterable like a `numpy.ndarray`, `tuple`, `list`, etc.; all iterables are converted to a `numpy.ndarray` under the hood, and scalars are treated as arrays with length one.
This is distinguished from an agent's `*args`, which are the set of <b>time-invariant</b> parameters (constants) that help define the agent's dynamics.
Like state vectors, passing a scalar as an agent's `*args` will get converted into a `tuple` of length one.

Consider an ensemble of gas particles at RTP; each one has a position, velocity, mass `m`, and colour `col`.
Over time, the mass and colour do not change - these are constants, denoted by the particles `*args` tuple.

```python
particle_args = (m, col)
```

The position and velocity of each does change, however - and they (could) change in all three dimensions.
The state vector of any particle therefore contains six elements; three for position (`x`, `y`, `z`), and three for velocity (`vx`, `vy`, `vz`).
The `shape` of the state vector is how we decide to present these data; we could have a flat (row) vector...

```python
particle_state = [x0, y0, z0, vx0, vy0, vz0]
```

...or a $3\times2$ matrix, so that position and velocity are defined column-wise...

```python
particle_state = [
	[x0, vx0],
	[y0, vy0],
	[z0, vz0]
]
```

...or a $2\times3$ matrix, so that position and velocity are defined row-wise.

```python
particle_state = [
	[x0, y0, z0],
	[vx0, vy0, vz0]
]
```

Let us now introduce into this network a stationary object at the center of the ensemble, so that velocity is no longer part of its state vector.
`NDXL` completely allows this, as long as we remember the shape of each agent wherever necessary (see <b>[agent dynamics](dynamics.md)</b>).

```python
obj_state = [x0, y0, z0]
```

In general, any two state vectors do not necessarily have to

- be defined by the same parameters,
- have the same cardinality or shape
- have the same values

In other words, state vectors and their properties are not required to be homogeneous, and in fact this is one mechanism for creating heterogeneous networks.