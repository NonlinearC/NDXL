import ndxl
import numpy as np

nwk = ndxl.create_network([], [], [])

def vertex_cb(vert, x, t):
	if t == 1.:
		vert.noise = None

# Ellipses here indicate "same as before"
v1 = nwk.create_vertex(dynamics=lambda v, y, t: t, noise=lambda v, y, t: 0.25, channels=[nwk.create_channel(), nwk.create_channel()], cb=vertex_cb)

# Initial state of 1
v2 = nwk.create_vertex(1., dynamics=lambda v, y, t: -0.5 * y)

def v2_cb(vert, x, t):
	if t == 1.5:
		# Modify via index as `x` is an array view
		x[0] = 1.25

v2.callback = v2_cb

# Output capture and simulation as before
def cb(net, t, t_eval, x1_eval, x2_eval):
	t_eval.append(t)
	x1_eval.append(net.vertices[0].state[0])
	x2_eval.append(net.vertices[1].state[0])

# Let's use a different integration method for variety
nwk.simulate(2., method=ndxl.methods.heun, tstops=[1., 1.5], cb=cb)

# We could now plot these data using a library like matplotlib
import matplotlib.pyplot as plt

plt.plot(nwk.params[0], nwk.params[1], label="$v_1$ Numerical")
plt.plot(nwk.params[0], nwk.params[2], label="$v_2$ Numerical")
plt.axvline(x=1., c='k', ls='--')
plt.axvline(x=1.5, c='k', ls='--')
plt.xlabel("Time, $t$")
plt.ylabel("State, $x$")
plt.legend(loc="upper left")
plt.savefig("callback.png", bbox_inches='tight')