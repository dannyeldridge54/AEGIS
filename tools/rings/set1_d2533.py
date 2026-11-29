"""D2533 Set 1 (PREREG_D2533_SET1): V2 engine check + V8 second-order fitter vs tester."""
import json, math, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
out = {}
# Part A
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
d3 = 1/0.11446 - 1/0.1175; A = {}
for dn in (0.080, 0.085, 0.090):
    E = ns['ev'](d3, dn); p = ns['pulls'](E); A[str(dn)] = dict(pulls=p, unmet=ns['unmet'](p), target=E['target'])
out['A'] = dict(rows=A, verdict='PASS' if all(not v['unmet'] for v in A.values()) else 'FAIL')
# Part B
bsrc = open(os.path.join(ROOT, 'tools/field_engine/branch_board_d2510.py')).read().split("board = {}")[0]
bns = {'__name__': 'bb', '__file__': os.path.join(ROOT, 'tools/field_engine/branch_board_d2510.py')}; exec(bsrc, bns)
ug, R2 = bns['ug'], math.sqrt(2)
def fitter2(Varr):
    S = CubicSpline(ug, Varr)
    eV = lambda u: (float(S(u, 1))/float(S(u)))**2                     # eps_V = (V_phi/V)^2/2, V_phi = sqrt2 V_u
    hV = lambda u: 2*float(S(u, 2))/float(S(u))                         # eta_V = V_phiphi/V = 2 V_uu/V
    eH = lambda u: eV(u) - 4/3*eV(u)**2 + 2/3*eV(u)*hV(u)
    grid = np.linspace(ug[5], ug[-200], 4000); ev = [eV(u) for u in grid]   # DEVIATIONS D1: end at eps_V = 1
    i = next(k for k in range(len(grid) - 1, 0, -1) if ev[k-1] >= 1 and ev[k] < 1)
    uend = brentq(lambda u: eV(u) - 1, grid[i-1], grid[i])
    N = lambda u: quad(lambda v: (1/R2)/math.sqrt(2*eH(v)), uend, u, limit=400)[0]   # dphi = du/sqrt2
    res = {}
    for Ns in (50, 55):
        u = brentq(lambda v: N(v) - Ns, uend + 1e-4, ug[-300]); e1 = eH(u)
        d = 1e-4; dNdu = (1/R2)/math.sqrt(2*e1)                        # N grows with u
        e2 = (math.log(eH(u + d)) - math.log(eH(u - d)))/(2*d) / dNdu * (-1)   # d/dN along the roll (u decreasing as N_elapsed grows)
        res[f'N{Ns}'] = dict(y=math.exp(u), n_s=1 - 2*e1 - e2, r=16*e1)
    return res
B = {}
for b in ('a', 'b', 'c', 'd'):
    f1 = bns['fitter'](bns['V'][b]); f2 = fitter2(bns['V'][b]); t = bns['tester'](bns['V'][b], f1['N70']['y'])
    cmp = {N: dict(dr=f2[N]['r']/t[N]['r'] - 1, dns=f2[N]['n_s'] - t[N]['n_s'], dr_first_order=f1[N]['r']/t[N]['r'] - 1) for N in ('N50', 'N55')}
    B[b] = dict(fit2=f2, test=t, cmp=cmp, ok=all(abs(c['dr']) < 0.05 and abs(c['dns']) < 1e-3 for c in cmp.values()))
out['B'] = dict(rows=B, verdict='PASS' if all(v['ok'] for v in B.values()) else 'FAIL')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2533_set1.json'), 'w'), indent=1, default=float)
print('A', out['A']['verdict'], {k: (v['unmet'], round(v['target'], 2)) for k, v in A.items()})
for k, v in A.items(): print(k, {q: (round(w, 2) if isinstance(w, float) else w) for q, w in v['pulls'].items()})
print('B', out['B']['verdict'])
for b, v in B.items(): print(b, {N: {q: f'{w:.4g}' for q, w in c.items()} for N, c in v['cmp'].items()})
