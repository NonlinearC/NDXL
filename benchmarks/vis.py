# Packages
import matplotlib
matplotlib.rcParams['pgf.texsystem'] = 'pdflatex'
matplotlib.rcParams.update({
	'font.family': 'serif', 'font.size': 12,
	'axes.labelsize': 12,
	'axes.titlesize': 12,
	'figure.titlesize': 16
})
matplotlib.rcParams['text.usetex'] = True

import matplotlib.pyplot as plt
import numpy as np

p = np.linspace(0.1, 1.0, 10)
fig, ax = plt.subplots(3, 2, sharex=True, figsize=(7, 8))
lbl_ax1 = fig.add_subplot(111, frameon=False)
lbl_ax1.tick_params(labelcolor="none", which="both", top=False, bottom=False, left=False, right=False)
lbl_ax2 = lbl_ax1.twinx()
lbl_ax2.tick_params(labelcolor="none", which="both", top=False, bottom=False, left=False, right=False)
ax[0][1].yaxis.tick_right()
ax[1][1].yaxis.tick_right()
ax[2][1].yaxis.tick_right()


# NDXL Benchmarks
set_mean, set_std, sim_mean, sim_std = np.loadtxt("NDXL/ndxl.csv", delimiter=',', unpack=True)
ax[0][0].errorbar(p, set_mean[:10], yerr=set_std[:10], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='b')
ax[1][0].errorbar(p, set_mean[10:20], yerr=set_std[10:20], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='b')
ax[2][0].errorbar(p[:7], set_mean[20:], yerr=set_std[20:], lw=0.5, elinewidth=1., capsize=2, marker='o', ms=2.5, c='b')
ax[0][1].errorbar(p, sim_mean[:10], yerr=sim_std[:10], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='b', label="$NDXL$")
ax[1][1].errorbar(p, sim_mean[10:20], yerr=sim_std[10:20], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='b')
ax[2][1].errorbar(p[:7], sim_mean[20:], yerr=sim_std[20:], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='b')


# NetworkDynamics.jl Benchmarks
set_mean, set_std, sim_mean, sim_std = np.loadtxt("NetworkDynamics/julia.csv", delimiter=',', unpack=True)
ax[0][0].errorbar(p, set_mean[:10], yerr=set_std[:10], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c="orange")
ax[1][0].errorbar(p, set_mean[10:20], yerr=set_std[10:20], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c="orange")
ax[2][0].errorbar(p, set_mean[20:], yerr=set_std[20:], lw=0.5, elinewidth=1., capsize=2, marker='o', ms=2.5, c="orange")
ax[0][1].errorbar(p, sim_mean[:10], yerr=sim_std[:10], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c="orange", label="$NetworkDynamics.jl$")
ax[1][1].errorbar(p, sim_mean[10:20], yerr=sim_std[10:20], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c="orange")
ax[2][1].errorbar(p, sim_mean[20:], yerr=sim_std[20:], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c="orange")


# SciPy Benchmarks
set_mean, set_std, sim_mean, sim_std = np.loadtxt("SciPy/scipy.csv", delimiter=',', unpack=True)
ax[0][0].errorbar(p, set_mean[:10], yerr=set_std[:10], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='g')
ax[1][0].errorbar(p, set_mean[10:20], yerr=set_std[10:20], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='g')
ax[2][0].errorbar(p, set_mean[20:], yerr=set_std[20:], lw=0.5, elinewidth=1., capsize=2, marker='o', ms=2.5, c='g')
ax[0][1].errorbar(p, sim_mean[:10], yerr=sim_std[:10], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='g', label="$SciPy$")
ax[1][1].errorbar(p, sim_mean[10:20], yerr=sim_std[10:20], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='g')
ax[2][1].errorbar(p, sim_mean[20:], yerr=sim_std[20:], lw=0.5, elinewidth=1., capsize=2., marker='o', ms=2.5, c='g')


# Plot formatting
ax[0][1].legend(loc="upper right", fontsize=9)
ax[0][0].set_yscale('log')
ax[1][0].set_yscale('log')
ax[2][0].set_yscale('log')
ax[0][1].set_yscale('log')
ax[1][1].set_yscale('log')
ax[2][1].set_yscale('log')

x0 = ax[0][1].get_position().x0 + 0.5 * (ax[0][0].get_position().x0 + ax[0][1].get_position().x1)
ax[0][0].set_title("$N=20$", x=x0)
ax[1][0].set_title("$N=200$", x=x0)
ax[2][0].set_title("$N=2000$", x=x0)
lbl_ax1.set_xlabel("Edge probability $p$")
lbl_ax1.set_ylabel("Setup time $(s)$", va='bottom', labelpad=10)
lbl_ax2.set_ylabel("Simulation runtime $(s)$", rotation=270, va='bottom', labelpad=8)
fig.tight_layout()
plt.savefig("bm.pdf", bbox_inches='tight')