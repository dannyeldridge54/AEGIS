"""D2557: index every generated shape with a symmetry signature and a short hash (storage for the hypothesis section)."""
import hashlib, json, math, os
from fractions import Fraction as F
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '../..')
g = {}; exec(open(os.path.join(H, 'layer2_d2552.py')).read().split("# sanity")[0], g)
lib = json.load(open(os.path.join(R, 'geometry/cy_library_v1.json')))
tand = {(tuple(x['weights']), x['d']): x for x in json.load(open(os.path.join(R, 'field_tests/results/d2554_tandem.json')))['window_ranked_by_h11'] + json.load(open(os.path.join(R, 'field_tests/results/d2554_tandem.json')))['lowest_h11_overall']}
tilt = json.load(open(os.path.join(R, 'field_tests/results/d2556_geometry_tilt.json')))['rows']
isprime = lambda n: n > 1 and all(n % k for k in range(2, int(n**0.5) + 1))
idx = []
for r in lib['all_models']:
    w, d = r['weights'], r['d']; st = [tuple(b) for b in r['struct']]
    try: pts, curves = g['scan'](w, g['monomials'](st, r['exps']))
    except StopIteration: pts, curves = [], -1
    orders = sorted({p['g'] for p in pts}); q = sorted(F(x, d) for x in w)
    p2 = any(p['g'] == 3 and sorted(x % 3 for x in p['a']) in ([1, 1, 1], [2, 2, 2]) for p in pts)
    sig = f"CY3|d{d}|q{'.'.join(f'{x.numerator}/{x.denominator}' for x in q)}|chi{r['chi']:+d}|Z{'.'.join(map(str, orders)) or '1'}|curves{curves}|P2{int(p2)}"
    hid = hashlib.sha256(sig.encode()).hexdigest()[:12]
    den = sorted({x.denominator for x in q})
    e = dict(hash=hid, signature=sig, weights=w, d=d, charges=[str(x) for x in q], chi=r['chi'], point_orders=orders, singular_curves=curves, P2=p2,
             struct=r['struct'], exps=r['exps'], denominators=den, prime_denominators=[x for x in den if isprime(x)],
             mersenne_numbers_in_denominators=[x for x in den if (x + 1) & x == 0 and x > 1], d_prime=isprime(d))
    t = tand.get((tuple(w), d)); e['hodge'] = t['h'] if t else None
    if isinstance(r['chi'], int) and 4 <= r['chi'] <= 14:
        e['ufe_tilt_D2556'] = {k: v['verdict'] for k, v in tilt.items() if k.startswith(f"chi={r['chi']},") and 'dN=0.12' in k}
    e['sources'] = ['D2550 library', 'D2552 scan', 'D2554 Hodge' if t else None, 'D2556 tilt' if 'ufe_tilt_D2556' in e else None]
    idx.append(e)
hs = [e['hash'] for e in idx]
out = dict(note='D2557 index of every shape grown by the engine (D2549/D2550 grower). hash = first 12 hex of sha256(signature); signature = CY3|degree|sorted charges|chi|singular-point orders|curves|P2.',
           n=len(idx), unique_hashes=len(set(hs)), by_hash={e['hash']: e for e in idx})
json.dump(out, open(os.path.join(R, 'geometry/cy_index_v1.json'), 'w'), indent=1, default=str)
print('indexed', len(idx), 'unique hashes', len(set(hs)))
for e in idx:
    if e['P2'] and e['chi'] == 12 or e['weights'] == [8, 5, 11, 12, 9]: print(e['hash'], e['signature'], e['hodge'])
