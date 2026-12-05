# Cascading Power Grid Failure

!!! note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/dynnet-cascfail)</b>.

In this example, we will use a model power grid to analyse how a single failure on one edge can propagate through the network, a phenomenon known as a cascading failure.
Power grids are often expressed as networks of generator and load nodes (vertices) coupled by power lines (edges), where the phase angle $\Theta$ of node $i$ is given by the swing equation

$$
    \frac{{\rm d}^2\Theta_i}{{\rm d}t^2} + I_i\frac{{\rm d}\Theta_i}{{\rm d}t} = p_i + \sum_{j=1}^N{A_{ij}\sin{\left(\Theta_j - \Theta_i\right)}}.
$$

Generator (load) nodes are identified by $p$ greater (less) than zero, and power flow $A$ is the edge state vector.
Traditionally, "failure" in these models is modelled by zeroing the power flow $A$ through an edge $ij$; in `NDXL`, we simply remove the edge.
We start as usual by defining our dynamics, though with a twist: while the edges are static, since we are treating their state vector as the power flowing through them, we must update this power flow even though the dynamics are zero.
We will do this by means of an edge callback.

```python
# ...

/def swing(node, y, t, P, I):
	du = y[1]
	dv = P - I * y[1] + np.sum([e.state[0] * np.sin(node.neighbour(e).state[0] - y[0]) for e in node.edges])
	return [du, dv]

def power_line(line, y, t, lim):
	y[1] = y[0] * np.sin(line.dest.state[0] - line.src.state[0])
```

Next, we define the vertices and edges within the network.
Our grid shall have two generators (nodes $1$ and $4$; $p=1.5$) and three loads (nodes $0$, $2$, and $3$; $p=-1$), with adjacency matrix

$$
\begin{array}{|ccccc|}
    0 & 1 & 1 & 0 & 1 \\
    1 & 0 & 1 & 1 & 0 \\
    1 & 1 & 0 & 1 & 0 \\
    0 & 1 & 1 & 0 & 1 \\
    1 & 0 & 0 & 1 & 0 \\
\end{array}
$$

The initial conditions used are extracted from the <b>[NetworkDynamics.jl cascading failure example](https://juliadynamics.github.io/NetworkDynamics.jl/dev/generated/cascading_failure/)</b>, which correspond to a steady state (no fluctuations in frequency or phase angle).
Similar to the <b>[failing vertices model](../dynnet-simple/dynnet.md)</b>, we check each edge's state (power flow) in the network callback against its limit, and destroy those that have surpassed it.

```python
grid = [
	[0, 1, 1, 0, 1],
	[1, 0, 1, 1, 0],
	[1, 1, 0, 1, 0],
	[0, 1, 1, 0, 1],
	[1, 0, 0, 1, 0]
]

theta0 = [0.8031776440871194, 1.076515586764153, 0.6863392710509373, 0.8031776440871194, 1.28131103515625]
p = [-1., 1.5, -1., -1., 1.5]

power_grid = ndxl.create_network([], [[], [], [], [], [], [], []])
nodes = [power_grid.create_vertex([theta0[i], 0.0], dynamics=swing, args=(p[i], 0.1)) for i in range(5)]

for i in range(5):
	for j in range(i, 5):
		if grid[i][j] == 1:
			K0 = 1.63 * np.sin(nodes[i].state[0] - nodes[j].state[0])
			nodes[j].create_edge(nodes[i], [1.63, K0], cb=power_line, args=1.)

def cb(net, t, t_eval, l_eval):
	t_eval.append(t)
	for line in net.edges:
		if np.abs(line.state[1]) >= line.params[0]:
			print(f"Line {line.index} tripped near {t=}")
			line.destroy()
```

Because the initial conditions represent a steady state of the power grid, running this simulation will only produce flat lines for the power flow of each edge.
We must therefore inject a failure at a time of our choosing to initiate the cascade; we modify `power_line` to force edge $4$ to fail at $t=1$ by artifically overloading its power flow so that `np.abs(line.state[1]) >= line.params[0]` evaluates to true.

```python
# ...

def power_line(line, y, t, lim):
	if np.isclose(t, 1.) and (line.index == 4):
		y[1] = 2.
	else:
		y[1] = y[0] * np.sin(line.dest.state[0] - line.src.state[0])
```

One last thing to do before we simulate: we must revisit our output capturing strategy.
Previously, the network callback we used to capture simulation outputs assumed the number and order of agents remained constant, which is no longer true for dynamic networks.
We will therefore again make use of the edge objects' "index" we assigned them, ensuring that the index of the edge we are currently observing matches the current corresponding output `list`.

```python
# ...

def cb(net, t, t_eval, l_eval):
	t_eval.append(t)
	for line in net.edges:
		if np.abs(line.state[1]) >= line.params[0]:
			print(f"Line {line.index} tripped near {t=}")
			line.destroy()
		else:
			l_eval[line.index].append(line.state[1])
```

As witb the <b>[failing vertices model](../dynnet-simple/dynnet.md)</b>, we simulate this network with a sufficiently small time step so that the reported time of a component failing is sufficiently close to the actual time of failure.
We again use the Nystrom method as the swing equation is second order.

```python
# ...

power_grid.simulate(6., method=ndxl.methods.nystrom, h=1e-3, cb=cb)
```

![Cascading Failure](cascfail.png)