# N-Body Problem

!!! note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/many-body)</b>.

Suppose we want to simulate a network of interacting objects whose dynamics are defined by second-order differential equations $\frac{d^2\vec{x}}{dt^2}$.
A famous example of this is the $N$-body problem, in which the motion of each body is driven by the forces exerted on it by the other $N-1$ bodies, similar to the Kuramoto model (though the coupling is fundamentally different).
The $i^{th}$ body's position vector $\vec{r}$ evolves according to

$$
    \frac{d^2\vec{r}_i}{dt^2} = -G \sum_{\substack{j=1 \\ j \neq i}}^{N}{m_j \frac{\vec{r}_i - \vec{r}_j}{|\vec{r}_i - \vec{r}_j|^3}},
$$

where $G$ is the <b>[gravitational constant](https://physics.nist.gov/cgi-bin/cuu/Value?bg)</b>, and $m$ is the mass of the body.
To solve this, we transform the second-order equation into a set of two coupled first-order differential equations, by means of a change of variables, where the derivative of the first variable will be fed into the solution of the second.
We define two auxillary variables $u$ and $v$ such that

$$
    \vec{u}=\vec{r},
$$

and

$$
    \vec{v}=d\vec{u}=d^2\vec{r}.
$$

Then the chain rule gives their derivatives

$$
    d\vec{u}=d\vec{r}=\vec{v}
$$

and

$$
   d\vec{v} = -G \sum_{\substack{j=1 \\ j \neq i}}^{N}{m_j \frac{\vec{u}_i - \vec{u}_j}{|\vec{u}_i - \vec{u}_j|^3}},
$$

which are coupled and first-order.
Because we now have effectively twice the number of differential equations, our state vector also doubles in size; instead of simply describing position, it must describe the position and velocity.

!!! note
	This process can be generalised to $n^{th}$-order equations, where the derivative of the $i^{th}$ variable is used to solve the derivative of the $(i+1)^{th}$ variable.

Since $G$ is constant for all bodies, it does not make sense to assign `G` to the `*args` of each vertex, and we will rather use the `vertex *args` for the masses of the bodies.
Instead, we will make $G$ part of the network's parameters.
Additionally, the scale of the variables involved differ by several orders of magnitude, making numerical stability over even short simulations becomes difficult to achieve, so we shift to a unitised reference frame  where $G=m_1=m_2=\dots=m_N=1$.

```python
# ...

nwk = ndxl.create_network(1., [], [])
```

We will demonstrate here the $N$-body problem in two dimensions, meaning our state vector has four elements: the first two are the position coordinates, and the second two are the velocities along those axes.
Because each body depends on all other bodies, it would be a waste of memory and time to explicitly define the all-to-all coupling topology; instead, we shall query each body's <b>[parent network](../../api/vertex.md/#ndxl.vertex.vertex.network)</b>, which we can then use to iterate over all other bodies to compute the interaction sum.

```python
# ...

def drdt(body, state, t, m):
	# Extract parameters
	G = body.network.params[0]
	u = state[0, :]
	v = state[1, :]

	# Compute force sum in both dimensions
	F_sum = np.zeros(2, dtype=float)
	for bod in body.network.vertices:
		if bod != body:
			r_diff = u - bod.state[0, :]
			F_sum += (bod.params[0] * r_diff / (np.linalg.norm(r_diff)**3))

	# Return derivatives, preserve state shape
	du = v
	dv = -G * F_sum
	return np.array([du, dv])
```

We define our bodies with random uniform initial positions on a circular orbit between $8$ and $10$ distance units away, and initial velocities perpendicular to the initial position vectors from the origin.

```python
# ...

for i in range(N):
	dist = np.random.uniform(8., 10.)
	ang = 0.2 * i * np.pi
	pos = [dist * np.cos(ang), dist * np.sin(ang)]
	vel = [0.5 * dist * np.cos(ang + 0.5 * np.pi), 0.5 * dist * np.sin(ang + 0.5 * np.pi)]
	nwk.create_vertex([pos, vel], dynamics=drdt, args=1.)
```

We will then simulate the network for a duration of $4.5$, with time stops at $1.5$ and $3$ to get four evenly spaced snapshots of the bodies' orbits.

```python
# ...

def cb(net, t, G, t_eval, r_eval):
	global N, t_stops
	if np.isclose(t % 1.5, 0.):
		t_eval.append(t)
		r_eval.append([v.state.copy() for v in net.vertices])

# We use the Cash-Karp method for variety :)
nwk.simulate(4.5, method=ndxl.methods.rkck, tstops=t_stops, cb=cb)
r_eval = np.array(nwk.params[2])
```

![N-Body](nbody.png)