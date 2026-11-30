"""C95 dark axis on fold 45 (cached ring): hidden cycle volumes over the D-term Kahler region -> tau_H, Lambda, glueball mass; thread coupling b (two branches)."""
import json, pickle, sys, math, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog
from fold_wheel import FoldWheel
key = ('w1-3-6-13-22d45', 'x4'); c = pickle.load(open(f'ring_cache/{key[0]}_{key[1]}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
f = json.load(open('C90s3_w1-3-6-13-22d45_x4.json'))[0]['found']; lab, Ke, I = W.lab, W.Ke, W.I
A, B, C = (lab.index((f['U4'], -1)), lab.index((f['SpL'], -1)), lab.index((f['SpR'], -1))); F = np.array(f['F'])
SF = [x for x in json.load(open('C92_scalar_fit.json')) if x['hash'] == key[0]][0]; H = [lab.index((h['D'], -1)) for h in SF['hidden_clean']]
rng = np.random.default_rng(5); n = W.GJ.shape[0]; Aeq = (W.GJ @ (F @ Ke[A]))[None, :]; P = []
for t in range(80):
    lp = linprog(rng.normal(size=n), A_ub=-W.CURVE_ROWS, b_ub=-1e-2*np.ones(len(W.curves)), A_eq=Aeq, b_eq=[0], bounds=[(-50, 50)]*n, method='highs')
    if lp.status == 0: P.append(lp.x)
P = np.array(P); P = np.vstack([P] + [w @ P for w in rng.dirichlet(np.ones(len(P)), 400)])
vol = lambda j, X: 0.5*float(np.einsum('ijk,i,j,k', Ke, j @ W.GJ, j @ W.GJ, I[X]))
tauB = 40.83; Vol = 1.4385e5; Ms = 2.435e18/math.sqrt(Vol)
res = dict(M_s=Ms, hidden={})
for h in H:
    rat = [vol(j, h)/vol(j, B) for j in P if vol(j, B) > 0 and vol(j, h) > 0]
    tau = [r*tauB for r in rat]; row = dict(tau_H=[min(tau), max(tau)])
    for N in (2, 3, 5, 8):
        Lam = [Ms*math.exp(-2*math.pi*t/(3*N)) for t in (max(tau), min(tau))]
        row[f'N{N}_glueball_GeV'] = [7*L for L in Lam]
    res['hidden'][lab[h][0]] = row
# thread branches
res['b_volume_branch'] = -math.sqrt(3/8)          # m ~ M_s ~ Vol^-1/2, phi = sqrt(2/3) ln Vol
fib = [lab[x][0] for x in range(W.m) if lab[x][1] == -1 and lab[x][0] != 0 and np.allclose(Ke[x, x], 0)]
res['fibre_divisors'] = fib
print(json.dumps(res, indent=1, default=float)); json.dump(res, open('C95_dark.json', 'w'), indent=1, default=float)
