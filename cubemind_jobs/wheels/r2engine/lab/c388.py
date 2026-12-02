import os, sys, json, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lgorb as L, sympy as sp
x = sp.symbols('x1:6'); W = x[0]**4*x[1]+x[1]**15+x[2]**2*x[3]+x[3]**5+x[4]**10; w = (7,2,12,6,3); d = 30
S = L.states(W, list(x), w, d)
units = [u for u in range(1, d) if math.gcd(u, d) == 1]
orbits, seen = [], set()
for k in range(d):
    if k in seen: continue
    o = sorted({(u * k) % d for u in units}); seen |= set(o); orbits.append(o)
allc = collections.Counter(s['k'] for s in S)
proj = collections.defaultdict(list)
for s in S:
    if s['qL'].denominator == 1 and s['qR'].denominator == 1: proj[s['k']].append((int(s['qL']), int(s['qR'])))
T1 = all(len({allc[k] for k in o}) == 1 for o in orbits)
T2rows = []
for o in orbits:
    ref = sorted(proj[o[0]]); ok = True; kinds = set()
    for k in o:
        c = sorted(proj[k])
        if c == ref: kinds.add('same')
        elif c == sorted((b, a) for a, b in ref): kinds.add('swapped')
        else: ok = False
    T2rows.append(dict(orbit=o, gcd=math.gcd(o[0], d), states=allc[o[0]], projected=sorted(proj[o[0]]), consistent=ok, map=sorted(kinds)))
T2 = all(r['consistent'] for r in T2rows)
tw21 = sorted({s['k'] for s in S if s['k'] and (s['qL'], s['qR']) == (1, 1)})
T3 = all(math.gcd(k, d) > 1 for k in tw21)
res = dict(T1=T1, T2=T2, T3=T3, n_orbits=len(orbits), units=units, twisted_h21_sectors=tw21, orbits=T2rows)
print(json.dumps({k: v for k, v in res.items() if k != 'orbits'}))
for r in T2rows: print(r)
json.dump(res, open('lab/C388_out.json', 'w'), indent=1, default=str)
