from time import perf_counter_ns as ns

import jitcdde
import matplotlib.pyplot as plt
import ndxl
import numpy as np
import symengine
import sympy

f_bm = open("dde.csv", "a")
t_set = []
t_sim = []
t_span = np.arange(0., 100.1, 0.1)

for _ in range(30):
	dx, dv = [], []
	N = 20
	v_max = 60. * (1000. / 3600.)
	d_safe = 1.5
	
	t_set0 = ns()
	tau = np.random.uniform(0.5, 1.5, size=N)
	a = np.random.uniform(0.1, 0.3, size=N)
	x0 = np.linspace(0., 100., N, endpoint=False)
	v0 = np.random.uniform(10., 15., size=N)
	for i in range(N):
		del_xp1 = jitcdde.y((i + 1) % N, jitcdde.t - tau[i])
		del_x = jitcdde.y(i, jitcdde.t - tau[i])
		V = v_max * (symengine.tanh(del_xp1 - del_x - d_safe) + np.tanh(d_safe)) / (1. + np.tanh(d_safe))
		dx.append(jitcdde.y(i + N, jitcdde.t))
		dv.append(a[i] * (V - jitcdde.y(i + N, jitcdde.t)))
	DDE = jitcdde.jitcdde(dx + dv, max_delay=1.5)
	DDE.constant_past(list(x0) + list(v0))
	DDE.adjust_diff()
	t_set1 = ns()
	t_set.append(t_set1 - t_set0)
	
	t_sim0 = ns()
	for tp in t_span:
		DDE.integrate(tp)
	t_sim1 = ns()
	t_sim.append(t_sim1 - t_sim0)

f_bm.write(f"{np.mean(t_set) * 1e-9},{np.std(t_set) * 1e-9},{np.mean(t_sim) * 1e-9},{np.std(t_sim) * 1e-9}\n")
f_bm.close()