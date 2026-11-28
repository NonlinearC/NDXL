import matplotlib.pyplot as plt
import numpy as np

t, *X = np.loadtxt("nbody.csv", skiprows=1, delimiter=',', unpack=True)
r_eval = np.array(X).T

cols = ["blue", "orange", "magenta", "green", "black", "red", "grey", "brown", "navy", "olivedrab"]
fig, ax = plt.subplots(2, 2, figsize=(5, 5))
for i in range(4):
	x = r_eval[i, 0::4]
	y = r_eval[i, 1::4]
	xv = r_eval[i, 2::4]
	yv = r_eval[i, 3::4]
	for j in range(10):
		ax[i // 2][i % 2].scatter(x[j], y[j], c=cols[j])
	xl = ax[i // 2][i % 2].get_xlim()
	yl = ax[i // 2][i % 2].get_ylim()
	for j in range(10):
		ax[i // 2][i % 2].arrow(x[j], y[j], 0.1 * (xl[1] - xl[0]) * xv[j], 0.1 * (yl[1] - yl[0]) * yv[j], head_width=0.05 * (xl[1] - xl[0]), color=cols[j])
	ax[i // 2][i % 2].text(0., 0., "$t=" + str(i * 1.5) + "$", ha='center', va='center')

bbox_coords = [a.get_position() for a in ax.flat]
x0 = min(b.x0 for b in bbox_coords)
x1 = max(b.x1 for b in bbox_coords)
y0 = min(b.y0 for b in bbox_coords)
y1 = max(b.y1 for b in bbox_coords)

fig.tight_layout(rect=[0.03, 0.03, 0.999, 0.999])
fig.text(0.5 * (x0 + x1) + 0.03, y0 - 0.08, "$x$", ha='center', va='top', fontsize=12)
fig.text(x0 - 0.08, 0.5 * (y0 + y1) + 0.03, "$y$", ha='right', va='center', rotation='vertical', fontsize=12)
fig.savefig("nbody.png", bbox_inches='tight')