"""C58j: same as c58h plus no chiral symmetric/antisymmetric exotics on either stack:
int D_a^2 F_a = 0 and int D_O7 D_a F_a = 0 (convention-independent sufficient condition). Tries every stack pair."""
import json, numpy as np, itertools
from scipy.optimize import linprog
exec(open('c58g.py').read().split('res = []')[0])
o = np.zeros(n); o[1] = 1
def clean(a, F):
    e = np.zeros(n); e[a] = 1
    return abs(np.einsum('ijk,i,j,k', K, e, e, F)) < 1e-9 and abs(np.einsum('ijk,i,j,k', K, o, e, F)) < 1e-9
Cc = {a: sorted([t for t in C[a] if clean(a, t[1])], key=lambda t: t[0]) for a in C}
print('clean candidates:', {a: len(v) for a, v in Cc.items()})
out = []
for a, b in pairs:
    for Na, Nb in ((3, 2), (2, 3)):
        best = None
        for (ca, Fa), (cb, Fb) in itertools.product(Cc[a][:80], Cc[b][:80]):
            if abs(abs(float(np.dot(K[a, b], Fa - Fb))) - 3) > 1e-9: continue
            tot = Na*ca + Nb*cb
            if best and tot >= best['total']: continue
            ra = rays @ np.tensordot(Fa, Kb[a], axes=(0, 0)); rb = rays @ np.tensordot(Fb, Kb[b], axes=(0, 0))
            lp = linprog(np.zeros(len(rays)), A_eq=np.vstack([ra, rb]), b_eq=[0, 0], bounds=[(1e-3, None)]*len(rays), method='highs')
            if lp.status == 0: best = dict(a=a, b=b, Na=Na, Nb=Nb, total=tot, Fa={i: v for i, v in enumerate(Fa) if v}, Fb={i: v for i, v in enumerate(Fb) if v})
        if best: out.append(best)
out.sort(key=lambda r: r['total']); print('clean three-family configs:', len(out))
for r in out[:6]: print(r)
json.dump(out, open('C58_families_clean.json', 'w'), indent=1, default=float)
