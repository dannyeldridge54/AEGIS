import sys, numpy as np, itertools
sys.path.insert(0, '.'); import fold_board as FB
from scipy.optimize import linprog
c, W = FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl'); G = W.GJ; CR = W.CURVE_ROWS; Ke = W.Ke; lab = [tuple(x) for x in W.lab]; n = G.shape[0]
rng = np.random.default_rng(429); P = []
for _ in range(600):
    lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2 * np.ones(len(CR)), bounds=[(-60, 60)] * n, method='highs')
    if lp.status == 0: P.append(lp.x)
P = np.array(P); S = list(P)
for _ in range(6000):
    k = rng.integers(1, 5); w = rng.dirichlet(np.ones(k)); S.append(w @ P[rng.choice(len(P), k)])
S = np.array(S); S = S[(S @ CR.T > 0).all(1)]                     # Kahler cone enforced (C210 caveat)
V0 = 6.74e4; Js, taus = [], []
for j in S:
    J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); vol = float(J @ KJ) / 6
    if vol <= 0: continue
    s = (V0 / vol) ** (1 / 3); Js.append(J * s); taus.append(0.5 * KJ * s * s)
Js, taus = np.array(Js), np.array(taus); print('cone points', len(Js))
lo, hi = 79 * 0.25 / 0.25, 89 * 0.25 / 0.25                       # c = 1/2 -> 0.25/c^2 = 1
pos = [i for i in range(len(lab)) if (taus[:, i] > 0).all()]
print('divisors with tau > 0 on the whole cone sample:', [lab[i] for i in pos])
fluxes = []
for supp in itertools.combinations(range(len(lab)), 1): fluxes += [{supp[0]: a} for a in (-2, -1, 1, 2)]
for supp in itertools.combinations(range(len(lab)), 2): fluxes += [{supp[0]: a, supp[1]: b} for a in (-2, -1, 1, 2) for b in (-2, -1, 1, 2)]
res = {}
for Y in pos:
    win = (taus[:, Y] >= lo) & (taus[:, Y] <= hi)
    if not win.any(): res[lab[Y]] = (0, 0); continue
    Jw = Js[win]; KY = np.einsum('jk,nj->nk', Ke[Y], Jw)              # xi(f) = KY . f
    cnt = 0
    for f in fluxes:
        fv = np.zeros(len(lab)); [fv.__setitem__(k, v) for k, v in f.items()]
        xi = KY @ fv
        if (xi > 0).any() and (xi < 0).any(): cnt += 1
    res[lab[Y]] = (int(win.sum()), cnt)
for k, v in res.items(): print(k, 'window points', v[0], 'fluxes whose D-flat locus crosses', v[1])
tot = sum(v[1] for v in res.values()); print('free Kahler moduli after Vol, tau_s and one D-term:', n - 3)
print('VERDICT', 'BLOCKED' if tot == 0 else ('DERIVED' if tot == 1 else 'NON-UNIQUE'), 'crossings', tot)
