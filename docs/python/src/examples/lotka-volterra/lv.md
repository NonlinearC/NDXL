# Lotka-Volterra Model

!!! Note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/lotka-volterra)</b>.

Consider a Lotka-Volterra type interaction between a predator $N_{pred}$ and prey $N_{prey}$ population, given by

$$
    \frac{{\rm d}N_{prey}}{{\rm d}t} = \alpha N_{prey} - \beta N_{prey}N_{pred},
$$

$$
    \frac{{\rm d}N_{pred}}{{\rm d}t} = \delta N_{prey}N_{pred} - \gamma N_{pred}.
$$

We define the interplay for each vertex (predator and prey)...

```python
# ...

def lv_prey(prey, N_prey, t, alpha, beta):
	N_pred = prey.neighbour_state(prey.edges[0])
	return alpha * N_prey - beta * N_prey * N_pred

def lv_pred(pred, N_pred, t, delta, gamma):
	N_prey = pred.neighbour_state(pred.edges[0])
	return delta * N_prey * N_pred - gamma * N_pred
```

...and assign the respective dynamics to each during creation:

```python
# ...

v_prey = nwk.create_vertex(40, dynamics=lv_prey, args=(1., 0.1))
v_pred = nwk.create_vertex(9, dynamics=lv_pred, args=(0.075, 1.5))
v_prey.create_edge(v_pred)
```

Note that we need the edge between the vertices so that `prey.edges[0]` and `pred.edges[0]` do not come up empty.
Of course, this is one way to simulate heterogeneous dynamics, but not the only way; one could just as easily combine the state vectors of all the vertices into a single, contiguous vector, and define the heterogeneous dynamics in the dynamics function.
Instead of defining separate vertices for the populations, we shall use a single vertex whose state vector contains both populations.
In our dynamics function, we then simply write either equation to its corresponding index in the output vector.

```python
def lv(pops, N, t, alpha, beta, delta, gamma):
	return [alpha * N[0] - beta * N[0] * N[1], delta * N[0] * N[1] - gamma * N[1]]
```

Then we set up the network as usual, this time having only one vertex but two output lists.
Output capturing remains semantically unchanged, though we will use a static stepping simulation method here instead to illustrate the parameter differences.

```python
def cb(net, t, t_eval, prey_pop, pred_pop):
	t_eval.append(t)
	prey_pop.append(net.vertices[0].state[0])
	pred_pop.append(net.vertices[1].state[0])

# We use the ralston method for dense and evenly spaced output
nwk.simulate(20., method="ralston", cb=cb)
```

![Lotka-Volterra](lotka-volterra.png)