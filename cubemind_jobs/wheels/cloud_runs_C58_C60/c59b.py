"""C59b: three-family search on 467f with the refined 29-class ring (C59a).
Stacks: invariant plain toric divisors (even flux) and single Z11 copies (image = sigma partner; flux free).
FW: F = D_a/2 + L, L integral (from the 33 generators; invariant stacks use sigma-even generators).
Indices (1209.3740 eq.4 generalised): I_aa' = int D_a D_a' (F_a - F_a'), F_a' = -sigma F_a; I_aO7 = int D_a D_O7 F_a;
I_S = -1/2 (I_aa' + I_aO7) must be 0; doublets |I_ab_bar| + |I_ab'| = 3. Cost N(-1/2 int_Da F^2) with F^2 <= 0.
Joint D-terms: one J = sum lambda_r (toric Kahler cone generators, lambda >= 1e-3) with int D_a F_a J = 0 on both stacks."""
import json, itertools, numpy as np
from scipy.optimize import linprog
from cytools import Polytope, config
config.enable_experimental_features()
z = np.load('C59_ring.npz'); Ke, c2e, lab, P, sig = z['Ke'], z['c2e'], [tuple(x) for x in z['lab']], z['P'], z['sig']; m = len(lab)
D = json.load(open('C58_toric.json')); cy = Polytope(D['coords']).dual().triangulate().get_cy()
basis = list(cy.divisor_basis()); rays = np.array(cy.toric_kahler_cone().rays())
Jgen = (P[basis].T @ rays.T).T                      # each toric cone generator as an extended class (33)
S = np.zeros((m, m)); S[sig, range(m)] = 1           # sigma acting on class vectors
O = lab.index((1, -1)); eO = np.eye(m)[O]
even = [np.eye(m)[x] for x, (r, k) in enumerate(lab) if k == -1 and r != 1] + \
       [np.eye(m)[lab.index((r, k))] + np.eye(m)[lab.index((r, k + 1))] for r in range(14, 19) for k in (0, 2)]
allg = [np.eye(m)[x] for x in range(m) if x != O]
stacks = [x for x, (r, k) in enumerate(lab) if (k == -1 and r != 1) or k == 0]
def lattice(a):
    gens = allg if lab[a][1] >= 0 else even
    M = Ke[a]; sel = []; R = []
    for g in gens:
        rr = M @ g
        if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(g)
    return np.array(sel)
def scan(a):
    ea = np.eye(m)[a]; ia = sig[a]; eap = np.eye(m)[ia]; G = lattice(a); r = len(G)
    rng = (-2, -1, 0, 1, 2) if 5**r <= 2e6 else (-1, 0, 1)
    if 3**r > 3e6: G = G[:13]; r = 13
    C = np.array(list(itertools.product(rng, repeat=r)), dtype=float)
    keep = []
    for s in range(0, len(C), 300000):
        F = C[s:s+300000] @ G + 0.5*ea
        MF = F @ Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
        Fp = -(F @ S.T)                                   # image flux
        Iaap = (F - Fp) @ Ke[a] @ eap if ia != a else 2*(MF @ ea)
        IaO = MF @ eO; IS = -0.5*(Iaap + IaO)
        mk = (np.abs(IS) < 1e-9) & (F2 < -1e-9)
        if not mk.any(): continue
        v = (F[mk] @ Ke[a]) @ Jgen.T
        ok = (v.min(1) < -1e-9) & (v.max(1) > 1e-9)
        for f, c in zip(F[mk][ok], -0.5*F2[mk][ok]): keep.append((float(c), f))
    keep.sort(key=lambda t: t[0]); return keep, r
Sc = {}
for a in stacks:
    Sc[a], r = scan(a); print('stack', lab[a], 'rank', r, 'clean fluxes', len(Sc[a]), 'min cost', Sc[a][0][0] if Sc[a] else None, flush=True)
out = []
for a, b in itertools.permutations([s for s in stacks if Sc[s]], 2):
    if not np.any(Ke[a, b]) : continue
    best = None
    for (ca, Fa), (cb, Fb) in itertools.product(Sc[a][:120], Sc[b][:120]):
        Fbp = -(S @ Fb); bp = sig[b]
        Ibb = float(Fa @ Ke[a] @ np.eye(m)[b] - Fb @ Ke[b] @ np.eye(m)[a])
        Ibp = float((Fa - Fbp) @ Ke[a] @ np.eye(m)[bp]) if bp != b else float(Fa @ Ke[a] @ np.eye(m)[b] + Fb @ Ke[b] @ np.eye(m)[a])
        if abs(abs(Ibb) + abs(Ibp) - 3) > 1e-9: continue
        tot = 3*ca + 2*cb
        if best and tot >= best['total']: continue
        ra = Jgen @ (Fa @ Ke[a]); rb = Jgen @ (Fb @ Ke[b])
        lp = linprog(np.zeros(len(Jgen)), A_eq=np.vstack([ra, rb]), b_eq=[0, 0], bounds=[(1e-3, None)]*len(Jgen), method='highs')
        if lp.status == 0: best = dict(a=str(lab[a]), b=str(lab[b]), total=tot, cost_a=ca, cost_b=cb, I_ab_bar=Ibb, I_abp=Ibp, Fa=Fa.tolist(), Fb=Fb.tolist())
    if best: out.append(best)
out.sort(key=lambda r: r['total']); print('clean three-family configs:', len(out))
for r in out[:8]: print({k: v for k, v in r.items() if k not in ('Fa', 'Fb')})
json.dump(out, open('C59_families_refined.json', 'w'), indent=1)
