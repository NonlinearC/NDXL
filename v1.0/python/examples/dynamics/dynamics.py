import ndxl
import numpy as np

nwk = ndxl.create_network([], [], [])

# Ellipses here indicate "same as before"
v1 = nwk.create_vertex(dynamics=lambda v, y, t: t)

# Initial state of 1
v2 = nwk.create_vertex(1., dynamics=lambda v, y, t: -0.5 * y)

# Output capture and simulation as before
def cb(net, t, t_eval, x1_eval, x2_eval):
	t_eval.append(t)
	x1_eval.append(net.vertices[0].state[0])
	x2_eval.append(net.vertices[1].state[0])

# Let's use a different integration method for variety
nwk.simulate(2., method=ndxl.methods.cashkarp, cb=cb)

# We could now plot these data using a library like matplotlib
import matplotlib.pyplot as plt

t_ana = np.linspace(0., 2., 100)
x1_ana = 0.5 * t_ana**2
x2_ana = np.exp(-0.5 * t_ana)

plt.plot(nwk.params[0], nwk.params[1], label="$v_1$ Numerical")
plt.plot(nwk.params[0], nwk.params[2], label="$v_2$ Numerical")
plt.plot(t_ana, x1_ana, ls='--', label="$v_1$ Analytical")
plt.plot(t_ana, x2_ana, ls='--', label="$v_2$ Analytical")
plt.xlabel("Time, $t$")
plt.ylabel("State, $x$")
plt.legend(loc="upper left")
plt.savefig("dynamics.png", bbox_inches='tight')