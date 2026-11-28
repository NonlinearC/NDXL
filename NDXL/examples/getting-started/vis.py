import matplotlib.pyplot as plt
import numpy as np

# Do not parse header labels
t_num, x_num = np.loadtxt("states.csv", delimiter=',', skiprows=1, unpack=True)

# Analyical solution
t_ana = np.linspace(0., 2.5, 50)
x_ana = np.exp(t_ana**2)

# Visualisation
plt.plot(t_num, x_num, label="Numerical solution")
plt.plot(t_ana, x_ana, ls='--', label="Analytical solution")
plt.xlabel("Time, $t$")
plt.ylabel("$x=f(x,~t)$")
plt.legend(loc="upper left")
plt.savefig("states.png", bbox_inches='tight')