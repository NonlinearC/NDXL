import matplotlib.pyplot as plt
import numpy as np

t, x1, x2, x3, x4 = np.loadtxt("kuramoto.csv", skiprows=1, delimiter=',', unpack=True)

plt.plot(t, x1, lw=0.5, marker='o', ms=2., label="Oscillator $1$")
plt.plot(t, x2, lw=0.5, marker='o', ms=2., label="Oscillator $2$")
plt.plot(t, x3, lw=0.5, marker='o', ms=2., label="Oscillator $3$")
plt.plot(t, x4, lw=0.5, marker='o', ms=2., label="Oscillator $4$")
plt.xlabel("Time, $t$")
plt.ylabel("Phase, $\\theta$")
plt.legend()
plt.savefig("kuramoto.png", bbox_inches='tight')