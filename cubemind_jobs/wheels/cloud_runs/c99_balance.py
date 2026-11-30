import os
"""C99 balance wheel for fold 45: every derived requirement must hold at ONE Kahler point J (inside the cone, D-term of U(4) solved), with the overall scale
fixed by tau_B = alpha_L^-1(M_s) = 40.83 (string units, Einstein frame) and Vol = J^3/6 compared with the board volume (C fixed by n_s, chi = 168 -> Vol = 1.44e5).
Requirements (ratios are scale-free):
 R1 PS scale: vol(C)/vol(B) = alpha_R^-1/alpha_L^-1 in [1/0.569, 1/0.550]  (M_PS 6.3e6 .. 2e6)
 R2 couplings: Re S = (a4 - (tau_A/tau_B) aL)/c_A with c_A = 13 -> g_s = 1/Re S in (0, 1)
 R3 neutrinos: an E3 on D7 or D17 with tau = 0.378 (M_R = 6e14)
 R4 dark ladder: tau(D15) >= 2.52 (weak SU(2) dark sector), glueball near H_inf
 R5 volume: Vol(J) at tau_B = 40.83 vs board 1.44e5."""
import json, pickle, sys, math, numpy as np; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.optimize import minimize, linprog
from fold_wheel import FoldWheel
c = pickle.load(open('ring_cache/w1-3-6-13-22d45_x4.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
f = json.load(open('C90s3_w1-3-6-13-22d45_x4.json'))[0]['found']; lab, Ke, I = W.lab, W.Ke, W.I
ix = lambda r: lab.index((r, -1)); A, B, C, D7, D17, D15 = ix(5), ix(4), ix(3), ix(7), ix(17), ix(15); F = np.array(f['F'])
G = W.GJ; n = G.shape[0]; Aeq = (G @ (F @ Ke[A])); CR = W.CURVE_ROWS
def vols(j):
    J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); return 0.5*KJ, float(J @ KJ)/6
a4, aL, aR, cA, tauB = 49.3, 40.82, 72.4, 13.0, 40.83
def resid(j, which):
    v, V = vols(j); s = tauB/v[B]; tau = v*s; Vol = V*s**1.5
    r1 = math.log((v[C]/v[B])/(aR/aL)); ReS = (a4 - tau[A])/cA
    r2 = 0.0 if ReS > 1.0 else (1.0 - ReS)
    r3 = math.log(max(tau[which], 1e-9)/0.378)
    r4 = 0.0 if tau[D15] >= 2.52 else math.log(2.52/max(tau[D15], 1e-9))
    return np.array([r1, r2, r3, r4]), dict(tau_A=tau[A], tau_B=tau[B], tau_C=tau[C], tau_inst=tau[which], tau_D15=tau[D15], ReS=ReS, g_s=1/ReS if ReS > 0 else None, Vol=Vol)
rng = np.random.default_rng(11); best = {}
for which, nm in ((D7, 'D7'), (D17, 'D17')):
    bb = None
    for t in range(40):
        lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=Aeq[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CR @ j - 1e-3), dict(type='eq', fun=lambda j: Aeq @ j)]
        try:
            r = minimize(lambda j: float(np.sum(resid(j, which)[0]**2)), lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=300))
        except Exception: continue
        if not r.success and r.fun > 1e-3: pass
        if np.min(CR @ r.x) < 0 or abs(Aeq @ r.x) > 1e-6: continue
        R, info = resid(r.x, which)
        if bb is None or np.sum(R**2) < bb[0]: bb = (float(np.sum(R**2)), R.tolist(), info)
    best[nm] = bb; print(nm, 'loss %.2e' % bb[0], 'residuals', [round(x, 4) for x in bb[1]], {k: (round(v, 4) if isinstance(v, float) else v) for k, v in bb[2].items()})
json.dump(best, open('C99_balance.json', 'w'), indent=1, default=float)
print('--- R5 on: also ask for Vol = 1.44e5 at tau_B = 40.83 (Swiss-cheese direction) ---')
def resid5(j, which):
    R, info = resid(j, which); return np.append(R, math.log(info['Vol']/1.4385e5)), info
for which, nm in ((D7, 'D7'), (D17, 'D17')):
    bb = None
    for t in range(40):
        lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=Aeq[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CR @ j - 1e-3), dict(type='eq', fun=lambda j: Aeq @ j)]
        try: r = minimize(lambda j: float(np.sum(resid5(j, which)[0]**2)), lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=400))
        except Exception: continue
        if np.min(CR @ r.x) < 0 or abs(Aeq @ r.x) > 1e-6: continue
        R, info = resid5(r.x, which)
        if bb is None or np.sum(R**2) < bb[0]: bb = (float(np.sum(R**2)), R.tolist(), info)
    print(nm, 'loss %.2e' % bb[0], 'residuals [PS, gs, inst, dark, Vol]', [round(x, 3) for x in bb[1]], 'Vol %.3e' % bb[2]['Vol'], 'g_s %.3f' % (bb[2]['g_s'] or -1))
    best[nm + '_withVol'] = bb
# largest volume reachable at tau_B = 40.83 anywhere in the D-term region (no other constraint)
mx = 0
for t in range(200):
    lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=Aeq[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
    if lp.status: continue
    v, V = vols(lp.x); mx = max(mx, V*(tauB/v[B])**1.5)
print('max Vol at tau_B = 40.83 over sampled D-term region: %.3e' % mx); best['maxVol'] = mx
json.dump(best, open('C99_balance.json', 'w'), indent=1, default=float)
