import matplotlib.pyplot as plt
import numpy as np

t, Nprey, Npred = np.loadtxt("lv.csv", skiprows=1, delimiter=',', unpack=True)

plt.plot(t, Nprey, marker='o', ms=5, lw=0.5, c='b', label="Prey")
plt.plot(t, Npred, marker='*', ms=5, lw=0.5, c="dodgerblue", label="Predator")
plt.xlabel("Time, $t$")
plt.ylabel("Population, $N$")
plt.legend(loc="upper right")
plt.tight_layout()
plt.savefig("lv.png", bbox_inches='tight')