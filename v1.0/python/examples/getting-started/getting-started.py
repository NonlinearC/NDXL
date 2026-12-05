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

t_ana = np.linspace(0., 2., 100)
x_ana = 0.5 * t_ana**2

plt.plot(times, states, label="Numerical")
plt.plot(t_ana, x_ana, label="Analytical")
plt.xlabel("Time, $t$")
plt.ylabel("State, $x$")
plt.legend(loc="upper left")
plt.savefig("example.png", bbox_inches='tight')