"""D2550 (PREREG_D2550_CY_LIBRARY): build and save the CY library (grower of D2549, cap 12)."""
import itertools, json, math, os, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cy_grower_d2549.py')).read().split("seen, found, models")[0].replace("E = 9", "E = 12")
g = {'__name__': 'lib'}; exec(src, g)
solve, chi, blocks_matrix, structs, N = g['solve'], g['chi'], g['blocks_matrix'], g['structs'], g['N']
K = 4*(2*math.pi)**3; lib, seen, bad = [], set(), []
for st in sorted({tuple(sorted(s)) for s in structs(N)}):
    st = list(st)
    for exps in itertools.product(range(2, 13), repeat=N):
        A = blocks_matrix(st, exps); q = solve(A)
        if q is None or any(x <= 0 for x in q) or sum(q) != 1: continue
        c, d = chi(q); key = (tuple(sorted(q)), c)
        if key in seen: continue
        seen.add(key)
        c3 = sum(1 - 2*x for x in q); mu = math.prod(1/x - 1 for x in q)
        row = dict(struct=[list(b) for b in st], exps=list(exps), weights=[int(x*d) for x in q], d=d, chi=(int(c) if c.denominator == 1 else str(c)),
                   c_over_3=str(c3), milnor=(int(mu) if mu.denominator == 1 else str(mu)))
        if c3 != 3 or mu.denominator != 1 or c.denominator != 1: bad.append(row)
        if c.denominator == 1 and 4 <= c <= 14:
            row['engine'] = {'C_Vol_1.03e4': float(c)/(K*1.03e4), 'C_Vol_1.16e4': float(c)/(K*1.16e4), 'Vol_for_C_3.4e-7': float(c)/(K*3.4e-7), 'Vol_for_C_1.25e-6': float(c)/(K*1.25e-6)}
        lib.append(row)
pos = [r for r in lib if isinstance(r['chi'], int) and 4 <= r['chi'] <= 14]
neg = [r for r in lib if isinstance(r['chi'], int) and -14 <= r['chi'] <= -4]
out = dict(source='D2550, grower of D2549 (invertible LG / weighted-P4 hypersurfaces), exponents 2-12', validation=g['val'] and {k: str(v) for k, v in g['val'].items()},
           n_models=len(lib), n_bad=len(bad), chi_histogram={}, layer1_positive=pos, sign_partners_negative=neg, all_models=lib,
           owed=['h11, h21 (twisted-sector count or toric data)', 'del Pezzo divisors (layer 2)', 'c2 and intersection numbers (layer 3)', 'true BH mirror with the dual group'],
           verdict='BUILT' if not bad else 'FAILURES')
for r in lib:
    k = str(r['chi']); out['chi_histogram'][k] = out['chi_histogram'].get(k, 0) + 1
json.dump(out, open('geometry/cy_library_v1.json', 'w'), indent=1, default=str)
print(out['verdict'], 'models', len(lib), 'bad', len(bad), 'layer1(+4..+14)', len(pos), 'negative partners(-14..-4)', len(neg))
print('positive chi values', sorted({r['chi'] for r in pos}), '| negative', sorted({r['chi'] for r in neg}))
for r in pos: print(r['chi'], r['weights'], r['d'], 'mu', r['milnor'], 'Vol for C range', round(r['engine']['Vol_for_C_3.4e-7']), '-', round(r['engine']['Vol_for_C_1.25e-6']))
