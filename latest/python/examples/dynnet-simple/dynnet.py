# Packages
import ndxl
import numpy as np


# Network
nwk = ndxl.create_network()
for i in range(10):
	destruct_state = np.random.uniform(0.5, 7.)
	nwk.create_vertex(1., dynamics=lambda v, y, t, *args: y * t, args=destruct_state)


# Callback and simulation
def cb(net, t):
	for v in net.vertices:
		if v.state[0] >= v.params[0]:
			print(f"Vertex {v.index} failed at {t=}")
			v.destroy()

nwk.simulate(2., method=ndxl.methods.ralston, step=1e-5, cb=cb)
print(f"After simulation, network has {nwk.order} vertices left")