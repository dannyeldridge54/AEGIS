#!/usr/bin/env python3
"""Reproducible benchmark for a closed, phenomenological layered-scalar lensing ansatz.

This is not a fit to observations. It assumes a flat, effective 5D interval after
integrating out internal coordinates, an open N-site discretization, fixed radion,
and a phenomenological Weyl coupling. Units: a0 is the base layer spacing; masses
are reported in a0^-1 and wavenumbers in a0^-1.
"""
from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

OUT = Path(__file__).resolve().parent
FIG = OUT / 'completion_figures'
FIG.mkdir(exist_ok=True)

# Explicit illustrative benchmark values; none were inferred from observations.
N = 8
Q = 1.6
A0 = 1.0
M5_A0 = 0.20
EPSILON = 0.05
PHASE = 0.0
KSTAR_A0_INV = 1.0
ALPHA_W_TOTAL = 0.10
Z_BENCH = 0.5
A_SCALE = 1.0 / (1.0 + Z_BENCH)

# Geometric interval lengths a_j = a0 q^j; endpoint half-cells and interior Voronoi weights.
intervals = A0 * Q ** np.arange(N - 1, dtype=float)
cell = np.empty(N, dtype=float)
cell[0] = intervals[0] / 2.0
cell[-1] = intervals[-1] / 2.0
for j in range(1, N - 1):
    cell[j] = (intervals[j - 1] + intervals[j]) / 2.0
L_total = intervals.sum()

# Finite-volume discretization of -d_y^2 + m5^2 with Neumann-like free endpoints.
# H = B^T diag(1/a_j) B + diag(cell_j*m5^2); K = diag(cell_j).
B = np.zeros((N - 1, N), dtype=float)
for j in range(N - 1):
    B[j, j] = -1.0
    B[j, j + 1] = 1.0
H = B.T @ np.diag(1.0 / intervals) @ B + np.diag(cell * M5_A0**2 / A0**2)
Kinvhalf = np.diag(1.0 / np.sqrt(cell))
M2 = Kinvhalf @ H @ Kinvhalf
mass2, O = np.linalg.eigh(M2)
mass2 = np.maximum(mass2, 0.0)
masses = np.sqrt(mass2)
# Endpoint source: canonical eigenmode weights sum to one.
weights = O[0, :] ** 2
weights /= weights.sum()
alpha_k = ALPHA_W_TOTAL * weights

# Dimensionless k a0 and transfer functions at z=0.5.
k = np.geomspace(1e-3, 1e3, 1200) / A0
phase_arg = 2.0 * np.pi * np.log(k / KSTAR_A0_INV) / np.log(Q) + PHASE
P_ratio = 1.0 + EPSILON * np.cos(phase_arg)
SigmaW = 1.0 + np.sum(alpha_k[:, None] * (k[None, :]**2) /
                        (k[None, :]**2 + (A_SCALE * masses[:, None])**2), axis=0)
C_ratio = P_ratio * SigmaW**2

# Output reproducible parameter and mode tables.
with (OUT / 'benchmark_modes.csv').open('w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['mode_k', 'mass_times_a0', 'endpoint_weight', 'alpha_W_k'])
    for i, (m, wt, ak) in enumerate(zip(masses, weights, alpha_k)):
        w.writerow([i, f'{m*A0:.12g}', f'{wt:.12g}', f'{ak:.12g}'])
with (OUT / 'benchmark_parameters.csv').open('w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['parameter','value','meaning'])
    for row in [
        ('N',N,'number of layer sites'),('q',Q,'ratio of adjacent interval lengths'),
        ('a0',A0,'base interval length; code units'),('Ltotal_over_a0',L_total/A0,'sum of geometric intervals'),
        ('m5_times_a0',M5_A0,'bulk scalar mass in base-spacing units'),('epsilon',EPSILON,'log-periodic matter-power amplitude'),
        ('phase',PHASE,'log-periodic phase'),('kstar_times_a0',KSTAR_A0_INV*A0,'reference wavenumber product'),
        ('alphaW_total',ALPHA_W_TOTAL,'total assumed Weyl-mode coupling strength'),
        ('redshift',Z_BENCH,'illustrative evaluation redshift'),
        ('scale_factor',A_SCALE,'scale factor at illustrative redshift'),
    ]: w.writerow(row)
with (OUT / 'benchmark_transfer.csv').open('w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['k_times_a0','matter_power_ratio','weyl_amplitude_transfer','lensing_power_ratio_at_fixed_geometry'])
    for row in zip(k*A0,P_ratio,SigmaW,C_ratio): w.writerow([f'{v:.12g}' for v in row])

# Figure: mass tower plus endpoint overlaps.
fig, ax = plt.subplots(1, 2, figsize=(9.2, 3.7))
idx = np.arange(N)
ax[0].bar(idx, masses*A0, color='#148A8A')
ax[0].set_xlabel('mode index k'); ax[0].set_ylabel(r'$m_k a_0$')
ax[0].set_title('Computed eigenmasses', color='#12253F', fontweight='bold')
ax[1].bar(idx, weights, color='#D9962B')
ax[1].set_xlabel('mode index k'); ax[1].set_ylabel(r'endpoint weight $|O_{0k}|^2$')
ax[1].set_title('Source overlap at site 0', color='#12253F', fontweight='bold')
fig.suptitle('Eight-site geometric finite-volume benchmark — illustrative, not fitted', color='#12253F', fontweight='bold')
fig.tight_layout(); fig.savefig(FIG/'benchmark_modes.png', dpi=220, bbox_inches='tight'); plt.close(fig)

fig, ax = plt.subplots(figsize=(8.7, 4.2))
ax.plot(k*A0, P_ratio, label=r'matter modulation $P/P_{GR}$', lw=1.8, color='#D9962B')
ax.plot(k*A0, SigmaW, label=r'assumed Weyl transfer $\Sigma_W$', lw=2.2, color='#148A8A')
ax.plot(k*A0, C_ratio, label=r'combined $C_\ell/C_{\ell,GR}$ at fixed geometry', lw=2.0, color='#7A67A8')
ax.axhline(1, color='#667788', ls=':', lw=1)
ax.set_xscale('log'); ax.set_xticks([1e-3,1e-2,1e-1,1,10,100,1000]); ax.set_xticklabels(['0.001','0.01','0.1','1','10','100','1000']); ax.set_xlabel(r'comoving wavenumber $k a_0$ (dimensionless)'); ax.set_ylabel('ratio to GR baseline')
ax.set_title('Closed phenomenological transfer template at z = 0.5', color='#12253F', fontweight='bold')
ax.legend(frameon=False, fontsize=8.5)
ax.text(.01,-.23,'Toy parameters only. The Weyl transfer is a declared phenomenological assumption, not derived from the supplied master action or fitted to data.', transform=ax.transAxes, fontsize=8, color='#667788')
fig.tight_layout(); fig.savefig(FIG/'benchmark_lensing_transfer.png', dpi=220, bbox_inches='tight'); plt.close(fig)

# Save constants in console for easy reproduction.
print('Benchmark only; not an observational fit.')
print(f'N={N}, q={Q}, Ltotal/a0={L_total/A0:.6g}, m5*a0={M5_A0}, z={Z_BENCH}')
print('m_k*a0 =', np.array2string(masses*A0, precision=6))
print('Σ_k alpha_W,k =', alpha_k.sum())
print(f'Wrote outputs under {OUT}')
