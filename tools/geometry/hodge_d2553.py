"""D2553 (PREREG_D2553_HODGE)."""
import json, math, sys, os
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
g = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layer2_d2552.py')).read().split("# sanity")[0], g)
c = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cy_grower_d2549.py')).read().split("# validation")[0], c)
def age1(gg, a):
    return sum(1 for k in range(1, gg) if sum(F(k*x % gg, gg) for x in a) == 1)
def hodge(w, d, mons):
    pts, curves = g['scan'](w, mons); h11 = 1; detail = []
    for p in pts:
        I = p['I']
        n = F(d*p['g'], w[I[0]]*w[I[1]]) if len(I) == 2 else F(1)
        if 0 in p['a']: return None, 'non-isolated point', pts
        detail.append((p['g'], p['a'], str(n), age1(p['g'], p['a'])))
        if n.denominator != 1: return None, f'non-integer n at {p}', pts
        h11 += int(n)*age1(p['g'], p['a'])
    ch, _ = c['chi']([F(x, d) for x in w]); return (h11, int(h11 - ch/2), int(ch)), detail, curves
fermat = lambda ws, d: [[d//w if i == j else 0 for j in range(5)] for i, w in enumerate(ws)]
v1 = hodge([1,1,1,6,9], 18, fermat([1,1,1,6,9], 18)); v2 = hodge([1,1,1,1,4], 8, fermat([1,1,1,1,4], 8))
print('validation', v1[0], v2[0])
if v1[0][:2] != (2, 272) or v2[0][:2] != (1, 149): print('STOP'); raise SystemExit
lib = json.load(open('geometry/cy_library_v1.json'))
r = next(x for x in lib['layer1_positive'] if x['weights'] == [8, 5, 11, 12, 9])
mons = g['monomials']([tuple(b) for b in r['struct']], r['exps'])
res = hodge(r['weights'], r['d'], mons)
out = dict(validation=[v1[0], v2[0]], target=dict(weights=r['weights'], d=r['d'], struct=r['struct'], exps=r['exps'], result=res[0], detail=res[1]))
json.dump(out, open('field_tests/results/d2553_hodge.json', 'w'), indent=1, default=str); print(out['target'])
