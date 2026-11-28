import matplotlib.pyplot as plt
import numpy as np

t, x1, x2_0, x2_1, x3 = np.loadtxt("hetero.csv", skiprows=1, delimiter=',', unpack=True)

plt.plot(t, x1)
plt.plot(t, x2_0)
plt.plot(t, x2_1)
plt.plot(t, x3)
plt.yscale('log')
plt.xlabel("Time, $t$")
plt.ylabel("$y=f(t)$")
plt.savefig("hetero.png", bbox_inches='tight')