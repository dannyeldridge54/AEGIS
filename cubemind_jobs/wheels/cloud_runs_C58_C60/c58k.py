"""C58k: three families with the sourced chiral indices (1209.3740 eq. 4 and sec. 4.2):
I_S,A = -/+ 1/2 int D_a D_O7 F_a - int D_a^2 F_a ;  I_ab_bar = int D_a D_b (F_a - F_b), I_ab = int D_a D_b (F_a + F_b).
Require: I_S = 0 on both stacks (no 6 of SU(3), no triplet of SU(2)); |I_ab_bar| + |I_ab| = 3 (three quark doublets);
FW-quantised fluxes; one Kahler point (strict interior) solving both D-terms; minimise tadpole cost Na*(-F_a^2/2) + Nb*(-F_b^2/2)."""
import json, numpy as np, itertools
from scipy.optimize import linprog
exec(open('c58g.py').read().split('res = []')[0])
o = np.zeros(n); o[1] = 1
def idx(a, F):
    e = np.zeros(n); e[a] = 1
    x = float(np.einsum('ijk,i,j,k', K, e, o, F)); y = float(np.einsum('ijk,i,j,k', K, e, e, F))
    return -0.5*x - y, 0.5*x - y                                  # (I_S, I_A)
Cs = {a: sorted([t for t in C[a] if abs(idx(a, t[1])[0]) < 1e-9], key=lambda t: t[0]) for a in C}
print('I_S = 0 candidates per stack:', {a: len(v) for a, v in Cs.items()})
out = []
for a, b in pairs:
    for Na, Nb in ((3, 2),):
        best = None
        for (ca, Fa), (cb, Fb) in itertools.product(Cs[a][:120], Cs[b][:120]):
            Ibb = float(np.dot(K[a, b], Fa - Fb)); Ib = float(np.dot(K[a, b], Fa + Fb))
            if abs(abs(Ibb) + abs(Ib) - 3) > 1e-9: continue
            tot = Na*ca + Nb*cb
            if best and tot >= best['total']: continue
            ra = rays @ np.tensordot(Fa, Kb[a], axes=(0, 0)); rb = rays @ np.tensordot(Fb, Kb[b], axes=(0, 0))
            lp = linprog(np.zeros(len(rays)), A_eq=np.vstack([ra, rb]), b_eq=[0, 0], bounds=[(1e-3, None)]*len(rays), method='highs')
            if lp.status == 0:
                best = dict(a=a, b=b, Na=Na, Nb=Nb, total=tot, I_ab_bar=Ibb, I_ab=Ib, IA_a=idx(a, Fa)[1], IA_b=idx(b, Fb)[1],
                            Fa={i: float(v) for i, v in enumerate(Fa) if v}, Fb={i: float(v) for i, v in enumerate(Fb) if v})
        if best: out.append(best)
out.sort(key=lambda r: r['total']); print('configs:', len(out))
for r in out[:6]: print(r)
json.dump(out, open('C58_families_sourced.json', 'w'), indent=1)
