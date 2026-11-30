"""C99b: the balance wall on fold 45 is the U(4) D-term (F_A.A.J = 0) blocking the large-volume direction. Search the fold's other 3-family fluxes
(exact solver, same A, B, C, budget) for one whose D-term hyperplane admits a large Vol/tau_B^1.5."""
import json, pickle, sys, math, itertools, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog, minimize
from fold_wheel import FoldWheel
c = pickle.load(open('ring_cache/w1-3-6-13-22d45_x4.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
lab, Ke = W.lab, W.Ke; ix = lambda r: lab.index((r, -1)); A, B, C = ix(5), ix(4), ix(3); G = W.GJ; CR = W.CURVE_ROWS; n = G.shape[0]; rng = np.random.default_rng(13)
room = c['room']
def parts(j):
    J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); return float(J @ KJ)/6, 0.5*KJ
def maxratio(nF, starts=12):
    best = 0
    for t in range(starts):
        lp = linprog(rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=nF[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CR @ j - 1e-4), dict(type='ineq', fun=lambda j: 100 - np.abs(j)), dict(type='eq', fun=lambda j: nF @ j)]
        try: r = minimize(lambda j: -(math.log(max(parts(j)[0], 1e-12)) - 1.5*math.log(max(parts(j)[1][B], 1e-12))), lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=400))
        except Exception: continue
        if np.min(CR @ r.x) < -1e-6 or abs(nF @ r.x) > 1e-5: continue
        V, t_ = parts(r.x); best = max(best, V/t_[B]**1.5)
    return best
sols = []
for bits in itertools.product((0, 1), repeat=len(W.odd_half)):
    Bv = W.Bfield(list(bits))
    if not (np.allclose(Ke[C] @ Bv, 0) and np.allclose(Ke[B] @ Bv, 0)): continue
    sg, so = W.solve_flux(A, C, [B], Bv, room, kbox=1, kdim=10, maxsol=400)
    sols += so
print('flux solutions in the window:', len(sols))
seen = {}
for x in sols:
    nF = G @ (x['F'] @ Ke[A]); key = tuple(np.round(nF/ (np.abs(nF).max() or 1), 5)); seen.setdefault(key, (nF, x))
print('distinct D-term hyperplanes:', len(seen))
res = []
for k, (nF, x) in list(seen.items())[:60]:
    if not W.jointJ([(A, x['F'])]): continue
    res.append((maxratio(nF, 6), x['budget']))
res.sort(key=lambda t: -t[0])
print('best Vol/tau_B^1.5 over distinct fluxes (top 8):', [(round(r, 3), round(b, 1)) for r, b in res[:8]], ' -> Vol at tau_B 40.83 for the best: %.3e' % (res[0][0]*40.83**1.5 if res else 0))
json.dump(dict(n_solutions=len(sols), n_planes=len(seen), top=res[:20]), open('C99b_lvs_flux.json', 'w'), indent=1)
