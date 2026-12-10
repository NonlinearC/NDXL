from time import perf_counter_ns as ns

import jitcsde
import matplotlib.pyplot as plt
import ndxl
import numpy as np
import symengine

f_bm = open("sde.csv", "a")
t_set = []
t_sim = []
t_span = np.arange(0., 100.1, 0.1)

for _ in range(30):
	N = 1000
	x0 = -1.
	Gamma = 1.5
	sigma = 1.
	ts = 2.

	t_set0 = ns()
	jit_f = [-Gamma * jitcsde.y(i) for i in range(N)]
	jit_g = [sigma for _ in range(N)]

	SDE = jitcsde.jitcsde(jit_f, jit_g)
	SDE.set_initial_value([x0 for _ in range(N)], time=0.0)

	jit_t = np.arange(0., ts * 7 + 0.01, 0.01)
	jit_X = []
	t_set1 = ns()
	t_set.append(t_set1 - t_set0)
	
	t_sim0 = ns()
	for _t in jit_t:
		SDE.integrate(_t)
	t_sim1 = ns()
	t_sim.append(t_sim1 - t_sim0)

f_bm.write(f"{np.mean(t_set) * 1e-9},{np.std(t_set) * 1e-9},{np.mean(t_sim) * 1e-9},{np.std(t_sim) * 1e-9}\n")
f_bm.close()