import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
# reading (C385) from the board text, computed here
board = dict(higgs=(1e-6, 2.8e-6), neutrino=(1e-20, 3.6e-20), photon=1e-12, mismatch=(2.76e-5, 2.07e-4), xi=0.2, rank_per_strand=8)
H4 = {k: round(b / v, 2) for k, (v, b) in [('higgs', board['higgs']), ('neutrino', board['neutrino'])]}
reading = dict(H1='PASS (dark = exact mirror; C384 SO(10) rung PASS)', H2='EDGE (rank 8 per strand = E8 rank: saturated)',
               H3=f"exact Z2 at M_s; breaking band {board['mismatch'][0]:.1e}-{board['mismatch'][1]:.1e}; xi = {board['xi']}",
               H4=('PASS' + (' with EDGE: ' + ', '.join(f'{k} margin x{m} < 3' for k, m in H4.items() if m < 3) if any(m < 3 for m in H4.values()) else '') + '; ' + ', '.join(f'{k} x{m}' for k, m in H4.items())), H5='PASS (U23 proton IN; dark_condensation IN; self_interaction IN)')
print(reading)
rungs = [('E8', 248), ('E7', 133), ('E6', 78), ('SO(10)', 45), ('Pati-Salam', 21), ('SM', 12), ('SU(3)', 8)]
n = len(rungs); z = np.linspace(0, -10, n); t = np.linspace(0, 2.2 * np.pi, n)
fig, ax = plt.subplots(figsize=(13, 15), facecolor='black'); ax.set_facecolor('black')
zz = np.linspace(0, -10, 400); tt = np.linspace(0, 2.2 * np.pi, 400); A = 3.2
for sgn, col, name in ((1, '#ffb347', 'visible strand'), (-1, '#8a7dff', 'dark (mirror) strand')):
    x = sgn * A * np.cos(tt); depth = np.sin(tt) * sgn
    for k in range(len(tt) - 1):
        ax.plot(x[k:k + 2], zz[k:k + 2], color=col, lw=2 + 2.5 * (depth[k] + 1) / 2, alpha=0.35 + 0.6 * (depth[k] + 1) / 2, solid_capstyle='round')
for (g, dim), zi, ti in zip(rungs, z, t):
    xv, xd = A * np.cos(ti), -A * np.cos(ti)
    ax.plot([xv, xd], [zi, zi], color='white', lw=1.2, ls=(0, (4, 3)), alpha=0.7)                     # Z2 swap rung
    for xx, col, pre in ((xv, '#ffb347', ''), (xd, '#8a7dff', 'dark ')):
        ax.scatter([xx], [zi], s=60 + dim * 2.2, color=col, edgecolors='white', zorder=5)
        ax.text(xx + (0.5 if xx >= 0 else -0.5), zi + 0.25, f'{pre}{g}\n{dim}', color='white', fontsize=10, ha='left' if xx >= 0 else 'right')
    if g == 'SO(10)':
        ax.text(0, zi + 0.55, 'board built here (C384)  ·  B−L lock lives in SO(10)', color='#7fdc8a', ha='center', fontsize=10)
ax.text(0, z[0] + 0.7, 'E8 × E8  —  the white dashed rungs are the Z₂ swap (your orientifold flip) pairing each level with its mirror', color='white', ha='center', fontsize=11)

# central climbing beam = the energy axis (board scales); rungs above M_s are not on the board
scales = [('SU(3)', 'proton ~0.94 GeV (QCD)'), ('SM', 'electroweak 246 GeV'), ('Pati-Salam', 'M_PS = 2.0e15 GeV (board)'), ('SO(10)', 'M_s = 2.0e15 GeV, alpha^-1 = 36.56 (board)'),
          ('E6', 'above M_s: not on the board'), ('E7', 'toward Planck 2.4e18 GeV'), ('E8', 'unification ceiling')]
zmap = {g: zi for (g, _), zi in zip(rungs, z)}
for k in range(60):
    y0 = z[-1] + (z[0] - z[-1]) * k / 60; y1 = z[-1] + (z[0] - z[-1]) * (k + 1) / 60
    ax.plot([0, 0], [y0, y1], color=plt.cm.plasma(0.15 + 0.8 * k / 60), lw=7, alpha=0.85, solid_capstyle='butt', zorder=2)
ax.annotate('', xy=(0, z[0] + 0.35), xytext=(0, z[0] - 0.2), arrowprops=dict(arrowstyle='-|>', color='#ffe066', lw=3), zorder=3)
for g, lbl in scales:
    ax.scatter([0], [zmap[g]], s=40, color='#ffe066', zorder=6)
    ax.text(0.25, zmap[g] - 0.42, lbl, color='#ffe066', fontsize=8.5, ha='left', zorder=7)
ax.text(-0.25, (z[0] + z[-1]) / 2, 'ENERGY  (climbing)', color='#ffe066', fontsize=11, rotation=90, ha='right', va='center', weight='bold')

zb = z[-1] - 1.3
ax.text(A * np.cos(t[-1]), zb, 'PROTON\n(locks: baryon number, B−L)', color='#ffb347', ha='center', fontsize=11, weight='bold')
ax.text(-A * np.cos(t[-1]), zb, 'DARK PROTON\n(dark locks)', color='#8a7dff', ha='center', fontsize=11, weight='bold')
ties = [('Higgs link 1e-6 (bound 2.8e-6)', -0.6), ('photon mixing 1e-12', -1.0), ('neutrino link 1e-20 (bound 3.6e-20)', -1.4)]
for lbl, dz in ties:
    ax.annotate('', xy=(-A * np.cos(t[-1]) * 0.55, zb + dz - 0.5), xytext=(A * np.cos(t[-1]) * 0.55, zb + dz - 0.5), arrowprops=dict(arrowstyle='<->', color='#ff6b6b', lw=1.2))
    ax.text(0, zb + dz - 0.42, lbl, color='#ff9999', ha='center', fontsize=9)
ax.add_patch(plt.Rectangle((-5.6, z[-1] - 3.6), 11.2, 15.2, fill=False, ec='#555', lw=1.5, ls='--'))
ax.text(0, z[-1] - 3.45, 'outer frame: spacetime (Poincaré) + supersymmetry + gravity — around both strands, not inside E8', color='#aaa', ha='center', fontsize=10)
ax.text(5.4, 1.2, 'Calabi-Yau finite symmetries choose\nhow each strand breaks (Z₁₀, Z₂ at the symmetric points)', color='#aaa', ha='right', fontsize=9)
txt = 'C385 pre-test reading\n' + '\n'.join(f'{k}: {v}' for k, v in reading.items())
fig.text(0.03, 0.015, txt, color='white', fontsize=10, family='monospace', va='bottom')
ax.set_xlim(-6, 6); ax.set_ylim(z[-1] - 4, 1.8); ax.axis('off'); ax.set_aspect('equal')
plt.savefig('double_helix_with_beam.png', dpi=100, facecolor='black', bbox_inches='tight')
