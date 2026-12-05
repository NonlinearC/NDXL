# Cascading Failure due to Generator Addition

!!! note
	The full code for this example can be found <b>[here](https://github.com/NonlinearC/NDXL/tree/main/bindings/python/examples/dynnet-cascfail)</b>.

Instead of just having the line fail, we will add a miniature generator ($p=0.5$) assumed to be the cause for the initial line failure, mimicking a line fault caused by an imbalanced grid ($\sum{p_i}\neq0$).
At the failure time, we couple the generator to the three load nodes, and assume an initial state of the mean phase and frequency across the network, before triggering the initial line failure.
This example serves as a demonstration of adding agents into a network during simulation as opposed to just destroying them.
Since we know we are adding three edges, modifying our output list indices and callback to include them is trivial.

```python
# ...

def cb(net, t, t_eval, l_eval):
	global l_idx
	t_eval.append(t)
	for line in net.edges:
		if np.abs(line.state[1]) >= line.params[0]:
			print(f"Line {line.index + 1} tripped near {t=}")
			line.destroy()
		else:
			l_eval[line.index].append((t, line.state[1]))
	if t == 1.:
		v_list = net.vertices
		theta0 = np.mean([v.state[0] for v in v_list])
		omega0 = np.mean([v.state[1] for v in v_list])
		g_new = net.create_vertex([theta0, omega0], dynamics=swing, args=(0.5, 0.1))
		e_new1 = g_new.create_edge(v_list[0], [1.63, 1.63 * np.sin(v_list[0].state[0] - g_new.state[0])], cb=power_line, args=1.)
		e_new2 = g_new.create_edge(v_list[2], [1.63, 1.63 * np.sin(v_list[2].state[0] - g_new.state[0])], cb=power_line, args=1.)
		e_new3 = g_new.create_edge(v_list[3], [1.63, 1.63 * np.sin(v_list[3].state[0] - g_new.state[0])], cb=power_line, args=1.)
		l_eval.append([(t, e_new1.state[1])])
		l_eval.append([(t, e_new2.state[1])])
		l_eval.append([(t, e_new3.state[1])])
```

![Cascading Failure](cascfail_restore.png)