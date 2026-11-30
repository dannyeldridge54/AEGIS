"""C99d: joint balance R1 (PS ratio vol C/vol B = aR/aL, any M_PS in the running reach), R2 (g_s < 1 from tau_A, c_A), R5 (Vol = 1.44e5 at tau_B = 40.83) at ONE J."""
import json, glob, pickle, sys, math, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog, minimize
from fold_wheel import FoldWheel
src = open('c69_ps_axes.py').read(); exec(src[:src.index('f = lambda lm')])
grid = [10**(x/10) for x in range(64, 160)]; RUN = [(m, at_Ms(m)) for m in grid]
S3 = {(r['hash'], r['O7']): r for f in glob.glob('C90s3_*.json') for r in json.load(open(f)) if r.get('PASS3')}
rng = np.random.default_rng(21)
for h in sys.argv[1:]:
    key = (h, 'x4'); c = pickle.load(open(f'ring_cache/{h}_x4.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
    f = S3[key]['found']; lab, Ke = W.lab, W.Ke; A, B, C = (lab.index((f[k], -1)) for k in ('U4', 'SpL', 'SpR')); F = np.array(f['F'])
    cA = (f['budget'] - S3[key]['bulk'])/4; G = W.GJ; CR = W.CURVE_ROWS; n = G.shape[0]; nF = G @ (F @ Ke[A])
    def parts(j):
        J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); return float(J @ KJ)/6, 0.5*KJ
    def resid(j, MPS_run):
        V, v = parts(j); s = 40.83/v[B]; tau = v*s; Vol = V*s**1.5; r = MPS_run
        r1 = math.log((v[C]/v[B])/(r['aR']/r['aL'])); ReS = (r['a4'] - tau[A])/cA; r2 = 0.0 if ReS > 1 else 1 - ReS
        return np.array([r1, r2, math.log(Vol/1.4385e5)]), dict(ReS=ReS, Vol=Vol, tauA=tau[A], tauC=tau[C])
    best = None
    for m, run in RUN[::4]:
        for t in range(4):
            lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=nF[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
            if lp.status: continue
            cons = [dict(type='ineq', fun=lambda j: CR @ j - 1e-4), dict(type='ineq', fun=lambda j: 200 - np.abs(j)), dict(type='eq', fun=lambda j: nF @ j)]
            try: rr = minimize(lambda j: float(np.sum(resid(j, run)[0]**2)), lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=400))
            except Exception: continue
            if np.min(CR @ rr.x) < -1e-6 or abs(nF @ rr.x) > 1e-5: continue
            R, info = resid(rr.x, run)
            if best is None or np.sum(R**2) < best[0]: best = (float(np.sum(R**2)), R.tolist(), m, info)
    print(h, 'c_A %.1f' % cA, 'best loss %.2e' % best[0], 'residuals [PS, gs, Vol]', [round(x, 3) for x in best[1]], 'M_PS %.2e' % best[2], {k: round(v, 3) for k, v in best[3].items()}, flush=True)
