# Optimal Velocity Model

!!! note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/traffic-flow)</b>.

Delay differential equations (DDEs) are characterised by delayed (historical) states influencing the current state of an agent, written as

$$
    \frac{d\vec{Y}}{dt} = \vec{F}(\vec{Y}(t),~\vec{Y}(t-\vec{\tau}_1),~\vec{Y}(t-\vec{\tau}_2),~\dots~\vec{Y}(t-\vec{\tau}_n),~t),
$$

where the $\tau_i$ are the delay terms.
Since ODE systems are only defined for $t\ge t_0$ (with $t_0=0$ in `NDXL`), one inevitably encounters the situation where $t-\tau<t_0$.
This is solved by use of a history function, which is a special function in DDEs defined for the interval $t_0-\tau$ that returns the historical states over that time period i.e., "what was the system doing before we started modelling/tracking it?"

In `NDXL`, delays have a physical interpretation as being the time taken for information to travel from vertex $i$ to $j$ along edge $ij$ i.e., the stage state is only delayed because the edge propagates that information at a finite speed.
This interpretation has several important implications:

- Delays are a property of an edge, with idealised instantaneous information transfer occuring only along edges whose delay is zero
- Information has not yet propagated between vertices $i$ and $j$ along edge $ij$ for $t<\tau_{ij}$
- Historical states for vertices $i$ and $j$ need only be stored up to $t-\tau_{ij}$

The first inference means that only vertex dynamics, never edge dynamics, can be described by DDEs in `NDXL`, and vertex $i$ can only ever depend on the delayed state of vertex $j$; for vertex $i$ to depend on its own delayed state, vertex $i$ and vertex $j$ must be the same vertex i.e., a self-coupled node.
For vertex $i$ to be affected by multiple delayed terms from vertex $j$, mutliple edges $ij$ must exist, each with its own unique delay.
The second inference implies that the history function for vertices is $\vec{x}_0$, and for edges is $\vec{0}$, for $t<\tau$; this is what the functions @ref ndxlGetVertexNeighbourState() @ref ndxlGetEdgeRelativeState() do, and is why they should almost always be used over retrieving agent states directly.
The third inference is more of a concern for memory management, where an indefinite number of historical states cannot be stored on a finite amount of memory, meaning `NDXL` only preserves historical states up to $t-\tau_{ij}$.
Historical states are further used to perform a cubic hermite interpolation when $t-\tau_{ij}$ does not correspond directly to a discrete stored state (we opted for cubic hermite interpolation due to its curvature preservation properties).

## Optimal Velocity Model
We consider a delayed optimal velocity model (OVM) with $20$ cars travelling in a circle, where the position $x$ and velocity $v$ of car $i$ are given by the already-deconstructed second-order ODE

$$
    \frac{dx_i}{dt} = v_i,
$$

$$
    \frac{dv_i}{dt} = a_i\left[V\left(\Delta x_i(t-\tau_{ii})\right) - v_i\right].
$$

The delays here refer to the drivers' reaction times, and the optimal velocity function $V$ typically takes on a sigmoid curve such as

$$
    V\left(\Delta x\right) = v_{max}\frac{\tanh{(\Delta x - d)} + \tanh{(d)}}{1 + \tanh{(d)}},
$$

where $\Delta x(t-\tau_{ij})$ is the distance between cars $i$ and $j$, $\tau_{ij}$ time ago.

We see that each car (vertex) depends on a delayed state from the car in front of it, and of itself.
Furthermore, each car is not influenced by the car behind it; our network therefore consists of vertices each with a directed edge to the vertex "behind" it, and a directed edge to itself (it is usually a good idea to make self-loops directed to avoid duplicate state storage and wasted memory).
We define the car dynamics function with this structure in mind, remembering also that the order in which edges are added is preserved.
In our dynamics function, we therefore query each edge for its neighbouring vertex, and query the network for common parameters like $v_{max}$.

```python
# ...

def acc(car, state, t, a, e_dict):
	vmax = car.network.params[0]["speed-limit"]
	d = car.network.params[0]["safe-distance"]
	x, v = state
	x_ahead = car.neighbour_state(e_dict["ahead"])[0]
	x_delayed = car.neighbour_state(e_dict["delayed"])[0]
	tanhd = np.tanh(d)
	V = vmax * (np.tanh(x_ahead - x_delayed - d) + tanhd) / (1. + tanhd)
	return [v, a * (V - v)]
```

We then create our cars and the edges between them, baring in mind that `directed` edges allow information to travel from its source vertex to its destination vertex, but not the other way around.
The order in which we specify the vertices in the <b>[edge constructor](../../api/vertex.md/#ndxl.vertex.vertex.create_edge)</b> therefore becomes important, although their states can still be left as `None`.

```python
# ...

# Simulation parameters
N = 20											# No. cars
tau = np.random.uniform(0.5, 1.5, size=N)		# Reaction times
a = np.random.uniform(0.1, 0.3, size=N)			# Reaction sensitivity
v_max = 60. * (1000. / 3600.)					# Speed limit (60 kph) in m/s
x0 = np.linspace(0., 100., N, endpoint=False)	# Initial spatial distribution = 1/L
v0 = np.random.uniform(10., 15., size=N)		# Initial velocity distribution
d_safe = 1.5									# Safe bumper-to-bumper distance

# Network
traffic = ndxl.create_network({"speed-limit": v_max, "safe-distance": d_safe}, [], [])
cars = np.empty(N, dtype=ndxl.vertex)
for i in range(N):
	cars[i] = traffic.create_vertex([x0[i], v0[i]], dynamics=acc, args=(a[i], {"ahead": None, "delayed": None}))
for i in range(N):
	cars[(i - 1) % N].params[1]["ahead"] = cars[i].create_edge(cars[(i - 1) % N], delay=tau[(i - 1) % N], directed=True)
	cars[i].params[1]["delayed"] = cars[i].create_edge(cars[i], delay=tau[i], directed=True)
	
def cb(net, t, road_dict, t_eval, s_eval):
	global N, cars
	t_eval.append(t)
	states = np.empty((N, 2), dtype=float)
	for i in range(N):
		states[i, :] = cars[i].state.copy()
	s_eval.append(states)
```

Since the governing equation is fundamentally second-order, we will use the static Nystr&ouml;m method to simulate the network, as it is better suited than the static Ralston method to second-order equations.
Outputs are plotted on a circle with circumference $100$ as that ringlike structure is how we defined our network in the first place.

```python
# ...
traffic.simulate(100., method="nystrom", cb=cb)
```

The output (blue circles) is compared to <b>[JiTCDDE](https://jitcdde.readthedocs.io/en/latest/)</b> (red triangles) and <b>[ddeint](https://pypi.org/project/ddeint/)</b> (green stars), with the RMSE shown in the bottom-right plot.

![](traffic.png)