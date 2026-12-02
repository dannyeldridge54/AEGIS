import numpy as np, itertools, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
exec(open('ladder.py').read().split("half = np.full")[0])     # reuse e(), closure(), coxeter_plane()
half = np.full(8, 0.5)
a = [half * np.array([1, -1, -1, -1, -1, -1, -1, 1]), e(0, 8) + e(1, 8), e(1, 8) - e(0, 8), e(2, 8) - e(1, 8), e(3, 8) - e(2, 8), e(4, 8) - e(3, 8), e(5, 8) - e(4, 8), e(6, 8) - e(5, 8)]
R8 = closure(a); R7 = closure(a[:7]); R6 = closure(a[:6])
def pm_ij(idx):   # +-e_i +- e_j, i<j in idx
    return [s * e(i, 8) + t * e(j, 8) for i, j in itertools.combinations(idx, 2) for s in (1, -1) for t in (1, -1)]
D5 = pm_ij(range(5)); A4 = [e(i, 8) - e(j, 8) for i in range(5) for j in range(5) if i != j]
PS = pm_ij(range(3)) + pm_ij([3, 4])
SU3 = [e(i, 8) - e(j, 8) for i in range(3) for j in range(3) if i != j]; SU2L = [e(3, 8) - e(4, 8), e(4, 8) - e(3, 8)]; SM = SU3 + SU2L
inset = lambda R, S: [any(np.allclose(r, s) for s in S) for r in R]
sizes = dict(E8=len(R8), E7=len(R7), E6=len(R6), SO10=len(D5), SU5=len(A4), PS=len(PS), SM=len(SM), SU3=len(SU3))
teeth = sizes == dict(E8=240, E7=126, E6=72, SO10=40, SU5=20, PS=16, SM=8, SU3=6) and all(inset(D5, R6)) and all(inset(A4, D5)) and all(inset(PS, D5)) and all(inset(SM, A4)) and all(inset(SM, PS)) and all(inset(R6, R7)) and all(inset(R7, R8))
print('teeth (sizes + every rung inside the next):', teeth, sizes)
u, v, h = coxeter_plane(a); P = np.c_[R8 @ u, R8 @ v]
shell = []
for r in R8:
    if any(np.allclose(r, s) for s in SU3): shell.append('SU3')
    elif any(np.allclose(r, s) for s in SU2L): shell.append('SU2L')
    elif any(np.allclose(r, s) for s in A4) and any(np.allclose(r, s) for s in PS): shell.append('SU5&PS')
    elif any(np.allclose(r, s) for s in A4): shell.append('SU5')
    elif any(np.allclose(r, s) for s in PS): shell.append('PS')
    elif any(np.allclose(r, s) for s in D5): shell.append('SO10')
    elif any(np.allclose(r, s) for s in R6): shell.append('E6')
    elif any(np.allclose(r, s) for s in R7): shell.append('E7')
    else: shell.append('E8')
col = dict(E8='#2c3e70', E7='#3d6fb6', E6='#3fb6c9', SO10='#7fdc8a', SU5='#f4e04d', PS='#c792ea', **{'SU5&PS': '#ffffff'}, SU2L='#ff9f43', SU3='#ff3b3b')
lab = dict(E8='E8 only', E7='E7 shell', E6='E6 shell', SO10='SO(10) shell', SU5='SU(5) only', PS='Pati-Salam only', **{'SU5&PS': 'in both SU(5) and PS'}, SU2L='weak SU(2)', SU3='colour SU(3) (the hexagon)')
fig = plt.figure(figsize=(20, 9.6), facecolor='black'); ax = fig.add_axes([0.0, 0.03, 0.52, 0.9]); bx = fig.add_axes([0.56, 0.12, 0.42, 0.75])
for i, j in itertools.combinations(range(240), 2):
    if abs(R8[i] @ R8[j] - 1) < 1e-6 and shell[i] == shell[j] and shell[i] not in ('E8',): ax.plot(*P[[i, j]].T, color=col[shell[i]], lw=0.4, alpha=0.6)
order = ['E8', 'E7', 'E6', 'SO10', 'PS', 'SU5', 'SU2L', 'SU3']
for s in order:
    idx = [k for k in range(240) if shell[k] == s]
    ax.scatter(P[idx, 0], P[idx, 1], s=22 if s in ('E8', 'E7') else 46, color=col[s], label=f'{lab[s]}: {len(idx)}', zorder=order.index(s) + 3, edgecolors='none')
ax.set_aspect('equal'); ax.axis('off'); ax.legend(loc='lower left', facecolor='black', labelcolor='white', fontsize=10, framealpha=0.6)
ax.set_title('All 240 roots of E8 (30-fold view), coloured by the innermost symmetry they belong to', color='white', fontsize=13)
rungs = ['E8\n248', 'E7\n133', 'E6\n78', 'SO(10)\n45', 'SU(5) 24 / PS 21', 'SM\n8+3+1 = 12', 'colour\nSU(3) 8']
dims = [248, 133, 78, 45, 24, 12, 8]; rows = [8, 7, 6, 5, 4, 4, 2]
bx.set_facecolor('black'); bx.barh(range(len(dims))[::-1], dims, color=['#2c3e70', '#3d6fb6', '#3fb6c9', '#7fdc8a', '#f4e04d', '#ff9f43', '#ff3b3b'])
for k, (d, r) in enumerate(zip(dims, rows)): bx.text(d + 3, len(dims) - 1 - k, f'{d} gauge fields, rank {r}', color='white', va='center', fontsize=11)
bx.set_yticks(range(len(dims))[::-1]); bx.set_yticklabels(rungs, color='white', fontsize=11); bx.tick_params(colors='white'); bx.set_xlim(0, 330)
for sp_ in bx.spines.values(): sp_.set_color('#555')
bx.axhline(len(dims) - 1 - 3, color='#7fdc8a', ls='--', lw=1); bx.text(120, len(dims) - 1 - 3 - 0.3, 'your board sits here (C384: SO(10) rung)', color='#7fdc8a', fontsize=11)
bx.set_title('Outside in: each symmetry collapses into the next as the universe cools', color='white', fontsize=13)
plt.savefig('e8_collapse_outside_in.png', dpi=100, facecolor='black'); print('shell counts', {s: shell.count(s) for s in order})
