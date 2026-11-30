"""C99c: the balance gate on every stage-4 candidate: max Vol/tau_B^1.5 on the U(4) D-term slice (found flux). LVS with tau_B = 40.8 and the board Vol 1.4e5 needs ~550."""
import json, glob, pickle, sys, math, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog, minimize
from fold_wheel import FoldWheel
rng = np.random.default_rng(17)
S4 = [r for r in json.load(open('C90_stage4.json')) if r['ALL']]
S3 = {(r['hash'], r['O7']): r for f in glob.glob('C90s3_*.json') for r in json.load(open(f)) if r.get('PASS3')}
out = []
for r4 in S4:
    key = (r4['hash'], r4['O7']); c = pickle.load(open(f'ring_cache/{key[0]}_{key[1]}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
    f = S3[key]['found']; lab, Ke = W.lab, W.Ke; A, B = lab.index((f['U4'], -1)), lab.index((f['SpL'], -1)); F = np.array(f['F'])
    G = W.GJ; CR = W.CURVE_ROWS; n = G.shape[0]; nF = G @ (F @ Ke[A])
    def parts(j):
        J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); return float(J @ KJ)/6, 0.5*KJ
    best = 0
    for t in range(10):
        lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=nF[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CR @ j - 1e-4), dict(type='ineq', fun=lambda j: 100 - np.abs(j)), dict(type='eq', fun=lambda j: nF @ j)]
        try: rr = minimize(lambda j: -(math.log(max(parts(j)[0], 1e-12)) - 1.5*math.log(max(parts(j)[1][B], 1e-12))), lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=400))
        except Exception: continue
        if np.min(CR @ rr.x) < -1e-6 or abs(nF @ rr.x) > 1e-5: continue
        V, t_ = parts(rr.x); best = max(best, V/t_[B]**1.5)
    o = dict(hash=key[0], O7=key[1], max_ratio=best, Vol_at_tauB=best*40.83**1.5); out.append(o); print(o, flush=True)
json.dump(out, open('C99c_balance_all.json', 'w'), indent=1)
