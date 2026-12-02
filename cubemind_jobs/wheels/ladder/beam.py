import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
n = 900; L = 3.2; x = np.linspace(-L, L, n); X, Y = np.meshgrid(x, x)
lam = 1.0; k = 2 * np.pi / lam
def field(nbeams, axial, tilt):
    E = np.zeros_like(X, complex); d = 2 * r; kt = 4 * np.pi / (np.sqrt(3) * d)   # bright-spot spacing = circle-centre spacing
    for m in range(nbeams):
        th = np.pi / 6 + 2 * np.pi * m / nbeams
        E += np.exp(1j * kt * (X * np.cos(th) + Y * np.sin(th)))
    if axial: E += axial
    return E
# Metatron's cube: 13 circles (centre, inner 6, outer 6 at radius 2r) and lines joining all centres
r = 0.5       # circle radius matched to the hexagonal lattice spacing below
pts = [(0, 0)] + [(r * 2 * np.cos(a), r * 2 * np.sin(a)) for a in np.arange(6) * np.pi / 3] + [(r * 4 * np.cos(a), r * 4 * np.sin(a)) for a in np.arange(6) * np.pi / 3]
fig, ax = plt.subplots(1, 3, figsize=(18, 6.4), facecolor='black')
cases = [(6, 0.0, '6 beams at 60° (hexagonal mirror ring)'), (6, 2.0, '6 beams + central beam'), (12, 2.0, '12 beams + central beam (12-fold)')]
tilt = np.arcsin(lam / (r * 2 * np.sqrt(3) / 2 * 2))  # lattice period set so ring spacing = circle-centre spacing
for a, (nb, ax0, title) in zip(ax, cases):
    I = np.abs(field(nb, ax0, tilt)) ** 2
    a.imshow(I, extent=[-L, L, -L, L], cmap='magma', origin='lower')
    for (px, py) in pts:
        a.add_patch(plt.Circle((px, py), 2 * r, fill=False, color='cyan', lw=0.8, alpha=0.8))
    for i in range(13):
        for j in range(i + 1, 13):
            a.plot([pts[i][0], pts[j][0]], [pts[i][1], pts[j][1]], color='white', lw=0.35, alpha=0.5)
    a.set_title(title, color='white', fontsize=13); a.set_xlim(-L, L); a.set_ylim(-L, L); a.axis('off')
fig.suptitle("Light through a six-fold mirror arrangement (interference intensity) with Metatron's cube overlaid", color='white', fontsize=15)
plt.tight_layout(); plt.savefig('beam_metatron.png', dpi=110, facecolor='black')
# quantitative: do bright spots sit on the 13 circle centres?
I = np.abs(field(6, 2.0, tilt)) ** 2; Imax = I.max()
idx = [(np.argmin(abs(x - px)), np.argmin(abs(x - py))) for px, py in pts]
print('intensity at the 13 centres / max:', [round(I[j, i] / Imax, 2) for i, j in idx])
