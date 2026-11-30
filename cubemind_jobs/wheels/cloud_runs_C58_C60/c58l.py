"""C58l: lattice scan. F_a = D_a/2 + sum_j n_j B_j over the 14 basis divisors, n_j in {-1,0,1} (FW automatic).
Keep I_S = 0, F^2 <= 0, D-term sign change in the Kahler cone. Then pair search (sourced indices, joint D-term LP)."""
import json, numpy as np, itertools
from scipy.optimize import linprog
exec(open('c58g.py').read().split('coeffs =')[0])
o = np.zeros(n); o[1] = 1
NB = len(basis); grid = np.array(list(itertools.product((-1, 0, 1), repeat=NB)), dtype=np.int8)
def scan(a):
    e = np.zeros(n); e[a] = 1; M = K[a]
    keep = []
    for s in range(0, len(grid), 400000):
        g = grid[s:s+400000].astype(float); F = np.zeros((len(g), n)); F[:, basis] = g; F += 0.5*e
        MF = F @ M; F2 = np.einsum('ij,ij->i', MF, F); IS = -0.5*(MF @ o) - (MF @ e)
        m = (np.abs(IS) < 1e-9) & (F2 < -1e-9)
        if not m.any(): continue
        Fm = F[m]; v = (Fm @ Kb[a]) @ rays.T
        ok = (v.min(1) < -1e-9) & (v.max(1) > 1e-9)
        for f, c in zip(Fm[ok], -0.5*F2[m][ok]): keep.append((float(c), f))
    keep.sort(key=lambda t: t[0]); return keep
stacks = sorted({x for p in pairs for x in p}); S = {}
for a in stacks: S[a] = scan(a); print('stack', a, 'I_S=0 primitive-solvable fluxes:', len(S[a]), 'min cost', S[a][0][0] if S[a] else None, flush=True)
out = []
for a, b in pairs:
    best = None
    for (ca, Fa), (cb, Fb) in itertools.product(S[a][:150], S[b][:150]):
        Ibb = float(np.dot(K[a, b], Fa - Fb)); Ib = float(np.dot(K[a, b], Fa + Fb))
        if abs(abs(Ibb) + abs(Ib) - 3) > 1e-9: continue
        tot = 3*ca + 2*cb
        if best and tot >= best['total']: continue
        ra = rays @ (Fa @ Kb[a]); rb = rays @ (Fb @ Kb[b])
        lp = linprog(np.zeros(len(rays)), A_eq=np.vstack([ra, rb]), b_eq=[0, 0], bounds=[(1e-3, None)]*len(rays), method='highs')
        if lp.status == 0:
            ea = np.zeros(n); ea[a] = 1; eb = np.zeros(n); eb[b] = 1
            IA = lambda d, ed, F: float(0.5*(ed @ K[d] @ o * 0 + np.einsum('ijk,i,j,k', K, ed, o, F)) - np.einsum('ijk,i,j,k', K, ed, ed, F))
            best = dict(a=a, b=b, total=tot, cost_a=ca, cost_b=cb, I_ab_bar=Ibb, I_ab=Ib, IA_a=IA(a, ea, Fa), IA_b=IA(b, eb, Fb),
                        Fa=Fa.tolist(), Fb=Fb.tolist())
    if best: out.append(best)
out.sort(key=lambda r: r['total']); print('configs:', len(out))
for r in out[:6]: print({k: v for k, v in r.items() if k not in ('Fa', 'Fb')})
json.dump(out, open('C58_families_lattice.json', 'w'), indent=1)
