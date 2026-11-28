import matplotlib.pyplot as plt
import numpy as np

t, e1, e2, e3, e4, e5, e6, e7, e8, e9, e10 = np.loadtxt("cascfail-addgen.csv", skiprows=1, delimiter=',', unpack=True)

plt.plot(t, e1, label="Line $1$")
plt.plot(t, e2, label="Line $2$")
plt.plot(t, e3, label="Line $3$")
plt.plot(t, e4, label="Line $4$")
plt.plot(t, e5, label="Line $5$")
plt.plot(t, e6, label="Line $6$")
plt.plot(t, e7, label="Line $7$")
plt.plot(t, e8, label="Line $8$")
plt.plot(t, e9, label="Line $9$")
plt.plot(t, e10, label="Line $10$")

plt.xlabel("Time, $t$")
plt.ylabel("Power flow, $A$")
plt.legend(loc="upper right")
plt.tight_layout()
plt.savefig("cascfail-addgen.png", bbox_inches='tight')