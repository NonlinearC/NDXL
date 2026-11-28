import matplotlib.pyplot as plt
import numpy as np

# Do not parse header labels
t_num, x_num1, x_num2, x_num3 = np.loadtxt("states3.csv", delimiter=',', skiprows=1, unpack=True)
A = np.array([2.0, 0.5, 1.75])

# Extract x0 and compute integration constants
x0 = np.array([x_num1[0], x_num2[0], x_num3[0]])
c = np.log(x0)

# Analyical solutions
t_ana = np.linspace(0., 2.5, 50)
x_ana1 = np.exp(0.5 * A[0] * t_ana**2 + c[0])
x_ana2 = np.exp(0.5 * A[1] * t_ana**2 + c[1])
x_ana3 = np.exp(0.5 * A[2] * t_ana**2 + c[2])

# Visualisation
plt.plot(t_num, x_num1)
plt.plot(t_num, x_num2)
plt.plot(t_num, x_num3)
plt.plot(t_ana, x_ana1, ls='--')
plt.plot(t_ana, x_ana2, ls='--')
plt.plot(t_ana, x_ana3, ls='--')
plt.xlabel("Time, $t$")
plt.ylabel("$x=f(x,~t)$")
plt.savefig("states3.png", bbox_inches='tight')