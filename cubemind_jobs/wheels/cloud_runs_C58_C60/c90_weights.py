"""C90 make new folds: enumerate weighted P4 CY hypersurfaces (sum w = d, well-formed, quasi-smooth; Kreuzer-Skarke criterion via c14 quasi_smooth)
that are NOT in cy_index_v2. Each is a genuine CY threefold; output feeds the C84 triangle screen and the C87 wheel."""
import json, itertools, math, sys
G = {}; exec(open('c14_orientifold.py').read().split("out = {'validation'")[0], G)
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 120
L = json.load(open('/home/claude/dannyeldridge54/aegis/geometry/cy_index_v2.json'))['by_hash']
known = {tuple(sorted(e['weights'])) for e in L.values()}
def parts(d, k, lo):
    if k == 1:
        if d >= lo: yield (d,)
        return
    for a in range(lo, d//k + 1):
        for rest in parts(d - a, k - 1, a): yield (a,) + rest
new = []
for d in range(5, DMAX + 1):
    for w in parts(d, 5, 1):
        if w in known: continue
        if any(math.gcd(*[w[j] for j in range(5) if j != i]) > 1 for i in range(5)): continue                 # well-formed (gcd of any 4 = 1)
        if any(2*wi > d for wi in w): continue
        ok = True
        for i in range(5):                                                                                 # pointer pre-filter
            if d % w[i] == 0: continue
            if not any((d - w[j]) % w[i] == 0 and d - w[j] > 0 for j in range(5) if j != i): ok = False; break
        if not ok: continue
        mons = [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
        if not G['quasi_smooth'](mons)[0]: continue
        new.append(dict(weights=list(w), d=d)); print(w, d, flush=True)
json.dump(new, open(f'C90_new_weights_d{DMAX}.json', 'w'))
print('new quasi-smooth CY weight systems:', len(new))
