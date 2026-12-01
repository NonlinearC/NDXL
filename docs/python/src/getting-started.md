# Getting Started
`NDXL` can be obtained from the Python Package Index (PyPI) <b>[here](https://pypi.org/project/ndxl/)</b>, or installed via a package manager like `pip`:

```
pip install ndxl
```

`NDXL` uses <b>[NumPy](https://numpy.org/)</b> under the hood for <b>[state vector](state-vectors.md)</b> management, so we recommend always importing the two packages in tandem:

```python
import ndxl
import numpy as np
```

We can verify that the installation was successful by setting up a minimal test simulation.
We will define a <b>[network](api/network.md)</b> with a single <b>[vertex](api/vertex.md)</b> whose <b>[state vector](state-vectors.md)</b> evolves according to the initial value problem (IVP)

$$
\frac{dx}{dt} = t;~x(t=0)=0
$$

The full analytical solution is $x(t)=\frac{1}{2}t^2$ - we will use this to verify our output is numerically accurate.

```python
import ndxl
import numpy as np

# Create host network
nwk = ndxl.create_network()

# Create vertex on which to define dynamics
v = nwk.create_vertex(0., dynamics=lambda v, y, t: t)

# Simulate the network
nwk.simulate(10.)

# Check the final state of the vertex, it should be 0.5 * (10^2) = 50
print(v.state)
```

## Capturing Simulation Output {#output-capture}
What if we want to visualise how $x(t)$ evolves over time, instead of just looking at the final state?
For this, we need to use a network callback to capture the simulation output after each successful simulation step.

```python
import ndxl
import numpy as np

# Modify network creation to include two output capture lists
nwk = ndxl.create_network([], [])
nwk.create_vertex(0., dynamics=lambda v, y, t: t)

# Define the output capture callback
def cb(net, t, t_eval, x_eval):
	t_eval.append(t)
	x_eval.append(net.vertices[0].state[0])

# Simulate the network using `cb`
nwk.simulate(2., cb=cb)

# Access output using the `params` getter on the network
times = nwk.params[0]
states = nwk.params[1]

# We could now plot these data using a library like matplotlib
import matplotlib.pyplot as plt

# Compare to analytical solution
t_ana = np.linspace(0., 2., 100)
x_ana = 0.5 * t_ana**2

plt.plot(times, states, label="Numerical")
plt.plot(t_ana, x_ana, label="Analytical")
plt.xlabel("Time, $t$")
plt.ylabel("State, $x$")
plt.legend(loc="upper left")
plt.savefig("example.png", bbox_inches='tight')
```

Note the use of indexing in `x_eval.append(net.vertices[0].state[0])`; this is because the vertex <b>[`state`](api/vertex.md/#ndxl.vertex.vertex.state)</b> getter returns a `view` of the underlying array, meaning that when the state changes, so will all references to it.
We must therefore take a copy of the array (e.g. `x_eval.append(net.vertices[0].state.copy())`), or use indexing as done here, to retain the actual values.
The same logic applies for capturing the <b>[`state` of an edge](api/edge.md/#ndxl.edge.edge.state)</b> as simulation output.

![States](examples/getting-started/example.png)