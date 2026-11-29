"""D2554 (PREREG_D2554_TANDEM): geometry sequencing x UFE, with primes and Mersenne numbers."""
import json, math, os, sys
from fractions import Fraction as F
from scipy.stats import hypergeom
H = os.path.dirname(os.path.abspath(__file__))
g = {}; exec(open(os.path.join(H, 'layer2_d2552.py')).read().split("# sanity")[0], g)
c = {}; exec(open(os.path.join(H, 'cy_grower_d2549.py')).read().split("# validation")[0], c)
def age1(gg, a): return sum(1 for k in range(1, gg) if sum(F(k*x % gg, gg) for x in a) == 1)
def hodge(w, d, mons):
    try: pts, curves = g['scan'](w, mons)
    except StopIteration: return None, 'scan failed', []
    if curves: return None, 'singular curves', pts
    h11 = 1
    for p in pts:
        if 'note' in p or 0 in p['a']: return None, 'non-isolated', pts
        I = p['I']
        if len(I) == 1: n = 1
        else:
            P, Q = I; rm = [m for m in mons if all(m[j] == 0 for j in range(5) if j not in I)]
            al = min(m[P] for m in rm); be = min(m[Q] for m in rm); Dh = d - al*w[P] - be*w[Q]
            n = F(Dh*p['g'], w[P]*w[Q])
            if n.denominator != 1: return None, f'non-integer n {n}', pts
            n = int(n)
        h11 += n*age1(p['g'], p['a'])
    ch, _ = c['chi']([F(x, d) for x in w]); return (h11, int(h11 - ch/2)), 'ok', pts
fer = lambda ws, d: [[d//x if i == j else 0 for j in range(5)] for i, x in enumerate(ws)]
v1 = hodge([1,1,1,6,9], 18, fer([1,1,1,6,9], 18))[0]; v2 = hodge([1,1,1,1,4], 8, fer([1,1,1,1,4], 8))[0]
print('validation', v1, v2)
if v1 != (2, 272) or v2 != (1, 149): print('STOP'); raise SystemExit
MERS_N = {3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047}; MERS_P = {3, 7, 31, 127}
isprime = lambda n: n > 1 and all(n % k for k in range(2, int(n**0.5) + 1))
lib = json.load(open(os.path.join(H, '../../geometry/cy_library_v1.json')))
rows = []
for r in lib['all_models']:
    if not isinstance(r['chi'], int): continue
    st = [tuple(b) for b in r['struct']]; mons = g['monomials'](st, r['exps'])
    hd, why, pts = hodge(r['weights'], r['d'], mons)
    orders = sorted({p['g'] for p in pts})
    rows.append(dict(weights=r['weights'], d=r['d'], chi=r['chi'], orders=orders, h=hd, why=why,
                     S1=isprime(r['d']), S2=r['d'] in MERS_N, S3=bool(set(orders) & MERS_P), S4=3 in orders, S5=2 in orders,
                     S6=(hd is not None and r['chi'] > 0 and r['chi']//2 in MERS_N)))
win = [x for x in rows if 4 <= x['chi'] <= 14]; M, N = len(rows), len(win)
T = {}
for S in ('S1', 'S2', 'S3', 'S4', 'S5'):
    K = sum(x[S] for x in rows); k = sum(x[S] for x in win); p = hypergeom.sf(k - 1, M, K, N)
    T[S] = dict(library_rate=K/M, window=f'{k}/{N}', p=p, verdict='ALIGN' if p < 0.01/6 else ('HINT' if p < 0.05 else 'NULL'))
wh = [x for x in win if x['h']]; T['S6'] = dict(window_with_h=len(wh), hits=sum(x['S6'] for x in wh), note='reported only' if len(wh) < 5 else 'tested')
ranked = sorted(wh, key=lambda x: x['h'][0])
hall = [x for x in rows if x['h']]
out = dict(validation=[v1, v2], n_library=M, n_window=N, n_with_hodge=len(hall), tandem=T, window_ranked_by_h11=ranked,
           lowest_h11_overall=sorted(hall, key=lambda x: x['h'][0])[:10], ufe_integers=[2, 3, 3, 9, 4])
json.dump(out, open(os.path.join(H, '../../field_tests/results/d2554_tandem.json'), 'w'), indent=1, default=str)
for k, v in T.items(): print(k, v)
print('Hodge known for', len(hall), 'of', M, '; window shapes with Hodge:', [(x['weights'], x['d'], x['chi'], x['h']) for x in ranked])
print('lowest h11 overall:', [(x['weights'], x['d'], x['chi'], x['h']) for x in out['lowest_h11_overall'][:6]])
