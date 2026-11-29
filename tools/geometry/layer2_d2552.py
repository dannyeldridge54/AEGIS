"""D2552 (PREREG_D2552_LAYER2): isolated point singularities and compact exceptional divisors of the saved shapes."""
import itertools, json, math
from fractions import Fraction as F
def monomials(struct, exps):
    N = 5; A = [[0]*N for _ in range(N)]; pos = 0; it = iter(exps)
    for typ, k in struct:
        idx = list(range(pos, pos + k)); pos += k
        for j, i in enumerate(idx):
            A[i][i] = next(it)
            if typ == 'chain' and j < k - 1: A[i][idx[j+1]] = 1
            if typ == 'loop': A[i][idx[(j+1) % k]] = 1
    return A
def compact_divs(g, a):
    out = []
    for k in range(1, g):
        f = [F(k*x % g, g) for x in a]
        if all(x > 0 for x in f) and sum(f) == 1: out.append(k)
    return out
def scan(w, mons):
    N = 5; pts = []; curves = 0
    for r in (1, 2, 3):
        for I in itertools.combinations(range(N), r):
            g = 0
            for i in I: g = math.gcd(g, w[i])
            if g <= 1: continue
            inI = any(all(m[j] == 0 for j in range(N) if j not in I) for m in mons)
            if r == 2 and inI:
                T = [j for j in range(N) if j not in I]
            elif r == 1 and not inI:
                i = I[0]; row = next(m for m in mons if m[i] > 1 and sum(1 for x in m if x) == 2)
                jel = next(j for j in range(N) if j != i and row[j] == 1); T = [j for j in range(N) if j not in (i, jel)]
            else:
                if r == 3 and inI: curves += 1
                continue
            a = [w[j] % g for j in T]
            if sum(a) % g: pts.append(dict(I=I, g=g, a=a, note='NOT SL - check')); continue
            cd = compact_divs(g, a)
            pts.append(dict(I=list(I), g=g, a=a, compact_divisors=len(cd), P2=(g == 3 and sorted(a) == [1, 1, 1])))
    return pts, curves
# sanity: P(1,1,1,6,9)[18], Fermat
w0 = [1, 1, 1, 6, 9]; m0 = [[18,0,0,0,0],[0,18,0,0,0],[0,0,18,0,0],[0,0,0,3,0],[0,0,0,0,2]]
p0, _ = scan(w0, m0); sane = any(p.get('P2') for p in p0)
print('sanity P(1,1,1,6,9)[18]:', p0, 'OK' if sane else 'STOP')
if not sane: raise SystemExit
lib = json.load(open('geometry/cy_library_v1.json'))
res = []
for r in lib['layer1_positive']:
    st = [tuple(b) for b in r['struct']]; mons = monomials(st, r['exps']); pts, curves = scan(r['weights'], mons)
    nc = sum(p.get('compact_divisors', 0) for p in pts); p2 = any(p.get('P2') for p in pts)
    res.append(dict(chi=r['chi'], weights=r['weights'], d=r['d'], points=pts, singular_curves=curves, compact_exceptional=nc, has_P2=p2,
                    verdict='HAS-P2' if p2 else ('HAS-COMPACT' if nc else 'NONE')))
json.dump(dict(sanity=p0, shapes=res), open('field_tests/results/d2552_layer2.json', 'w'), indent=1, default=list)
for x in res: print(x['chi'], x['weights'], x['d'], x['verdict'], 'compact', x['compact_exceptional'], 'curves', x['singular_curves'], [(p['g'], p['a'], p.get('compact_divisors')) for p in x['points']])
print('counts', {v: sum(1 for x in res if x['verdict'] == v) for v in ('HAS-P2', 'HAS-COMPACT', 'NONE')})
