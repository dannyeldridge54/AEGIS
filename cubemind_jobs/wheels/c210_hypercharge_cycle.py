import sys, numpy as np, math
sys.path.insert(0, '/home/claude/wheels'); import os; os.chdir('/home/claude/wheels')
import fold_board as FB
from scipy.optimize import linprog
c, W = FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl'); G = W.GJ; CR = W.CURVE_ROWS; Ke = W.Ke; lab = [tuple(x) for x in W.lab]; n = G.shape[0]
rng = np.random.default_rng(210); pts = []
for _ in range(400):
    lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), bounds=[(-60, 60)]*n, method='highs')
    if lp.status == 0: pts.append(lp.x)
P = np.array(pts); S = []
for _ in range(4000):
    k = rng.integers(1, 5); w = rng.dirichlet(np.ones(k)); S.append(w @ P[rng.choice(len(P), k)])
S += list(P); V0 = 4.52e4; res = {l: [1e99, -1e99] for l in lab}; ctl = 0.0
qi = lab.index((1, -1)) if (1, -1) in lab else None
for j in S:
    J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); vol = float(J @ KJ)/6
    if vol <= 0: continue
    tau = 0.5*KJ*(V0/vol)**(2/3)
    for i, l in enumerate(lab): res[l][0] = min(res[l][0], tau[i]); res[l][1] = max(res[l][1], tau[i])
    for q in [lab.index(x) for x in [(1, -1), (5, -1), (9, -1), (14, -1)] if x in lab]:
        if KJ[q] > 0: ctl = max(ctl, vol/(0.5*KJ[q])**1.5)
need = {c_: (79*0.25/c_**2, 89*0.25/c_**2) for c_ in (1/6, 1/3, 1/2, 2/3, 1, 1.5)}
print('control max Vol/tau_dP3^1.5 = %.3g' % ctl, 'PASS' if ctl > 1e3 else 'FAIL')
for l, (a, b) in res.items():
    hits = [f'c={c_:.3g}' for c_, (lo, hi) in need.items() if a <= hi and b >= lo]
    print(l, 'tau %.3g .. %.3g' % (a, b), hits)
