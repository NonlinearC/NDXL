import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

# Do not parse header labels
t, *X = np.loadtxt("ou.csv", delimiter=',', skiprows=1, unpack=True)
t, *Y = np.loadtxt("ou_1chan.csv", delimiter=',', skiprows=1, unpack=True)
X = np.asarray(X).T
Y = np.asarray(Y).T

# Visualisation
fig, ax = plt.subplots(4, 2, figsize=(7, 8))
for i in range(8):
	t = 2.0 * i
	x = np.sort(X[i])
	u = -1.0 * np.exp(-1.5 * t)
	var = 1.0 / 3.0 * (1. - np.exp(-3.0 * t))
	P = np.exp(-(x - u)**2 / (2. * var)) / np.sqrt(2. * np.pi * var)
	ax[i // 2][i % 2].hist(x, bins=50, density=True, stacked=True)
	ax[i // 2][i % 2].plot(x, P)
	x_pos = -0.5325 if i == 0 else 0.85 * ax[i // 2][i % 2].get_xlim()[1]
	ax[i // 2][i % 2].text(x_pos, 0.8 * ax[i // 2][i % 2].get_ylim()[1], "$t=" + str(t) + "$", ha='right', va='top')

fig.supxlabel("Position, $x$")
fig.supylabel("Distribution, $P(x,~t)$")
fig.tight_layout()
fig.savefig("ou.png", bbox_inches='tight')

fig, ax = plt.subplots(4, 2, figsize=(7, 8))
for i in range(8):
	t = 2.0 * i
	x = np.sort(Y[i])
	u = -1.0 * np.exp(-1.5 * t)
	var = 1.0 / 3.0 * (1. - np.exp(-3.0 * t))
	P = np.exp(-(x - u)**2 / (2. * var)) / np.sqrt(2. * np.pi * var)
	ax[i // 2][i % 2].hist(x, bins=50, density=True, stacked=True)
	ax[i // 2][i % 2].plot(x, P)
	x_pos = -0.5325 if i == 0 else 0.85 * ax[i // 2][i % 2].get_xlim()[1]
	ax[i // 2][i % 2].text(x_pos, 0.8 * ax[i // 2][i % 2].get_ylim()[1], "$t=" + str(t) + "$", ha='right', va='top')

fig.supxlabel("Position, $x$")
fig.supylabel("Distribution, $P(x,~t)$")
fig.tight_layout()
fig.savefig("ou_1chan.png", bbox_inches='tight')