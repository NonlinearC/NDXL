import matplotlib.pyplot as plt
import numpy as np

t, *X = np.loadtxt("cars.csv", skiprows=1, delimiter=',', unpack=True)
X = np.array(X).T

fig, ax = plt.subplots(2, 3, figsize=(9.5, 6.5))
for i in range(6):
	x_vals = X[i] * 0.02 * np.pi
	x_coords = 50. * np.cos(x_vals) / np.pi
	y_coords = 50. * np.sin(x_vals) / np.pi
	ax[i // 3][i % 3].scatter(x_coords, y_coords, c='b')
	ax[i // 3][i % 3].text(0., 0., "$t=" + str(i * 20.) + "$", va='center', ha='center', size=12)

fig.tight_layout()
fig.savefig("cars.png", bbox_inches='tight')