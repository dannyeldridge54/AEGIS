"""Number / multiplier / variable lens: which small divisors and residues the targets carry above chance, by puzzle type."""
import json, sys, math, collections; sys.path.insert(0, 'src'); from scorer import load_puzzles
P = load_puzzles('data/puzzles.csv'); M = {json.loads(l)['id']: json.loads(l) for l in open('map_scored.jsonl')}
Pp = load_puzzles('data/practice_puzzles.csv')
sets = collections.defaultdict(list)
for i, p in P.items(): sets['scored:' + M[i]['type']].append(p)
for p in Pp.values(): sets['practice:' + p['family']].append(p)
for name in sorted(sets):
    if 'tiny' in name: continue
    T = [t for p in sets[name] for t in p['targets']]; n = len(T)
    enr = []
    for d in range(2, 1025):
        obs = sum(t % d == 0 for t in T) / n; exp = 1 / d
        z = (obs - exp) / math.sqrt(exp*(1 - exp)/n)
        enr.append((obs/exp, d, z))
    top = sorted([e for e in enr if e[2] > 4], reverse=True)[:8]
    # residue lens: mod m, is one residue class (not 0) over-represented?  (additive constants)
    res = []
    for m in (3, 4, 5, 7, 8, 9, 16, 32):
        c = collections.Counter(t % m for t in T); r, k = max(((r, k) for r, k in c.items() if r), key=lambda z: z[1])
        res.append('%d:%d(%.2fx)' % (m, r, k/(n/m)))
    print('%-26s targets %5d | divisor enrichment (x chance, divisor): %s' % (name, n, ', '.join('%.1fx d=%d' % (a, d) for a, d, z in top) or 'none'))
    print('%-26s       top nonzero residue m:r(x): %s' % ('', ' '.join(res)))
