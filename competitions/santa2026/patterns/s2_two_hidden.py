import sys, json, collections, math; sys.path.insert(0, '/home/claude/santa2026/src'); from scorer import load_puzzles
Z = range(-16, 17); TH = 1 << 20
def hit(a, b):
    if math.gcd(a, b) >= TH: return 'plain'
    A = [a - z for z in Z if a - z > 0]; B = [b - z for z in Z if b - z > 0]
    for x in A:
        for y in B:
            if math.gcd(x, y) >= TH: return 'offset'
    return None
def scan(ps):
    c = collections.Counter(); n = 0
    for p in ps:
        T = p['targets']
        for i, a in enumerate(T):
            for b in T[i+1:]: n += 1; c[hit(a, b)] += 1
    return dict(pairs=n, offset_hits=c['offset'], plain_hits=c['plain'], offset_share=round(c['offset'] / max(n, 1), 5))
Pp = load_puzzles('/home/claude/santa2026/data/practice_puzzles.csv'); Ps = load_puzzles('/home/claude/santa2026/data/puzzles.csv')
out = {f: scan([p for p in Pp.values() if p['family'] == f]) for f in ('independent', 'mixed', 'multiplicative', 'shared')}
out['scored_every5th'] = scan(list(Ps.values())[::5])
ind = out['independent']['offset_share']
ok = any(out[f]['offset_share'] >= max(5*ind, 0.01) for f in ('shared', 'mixed'))
out['verdict'] = 'PASS' if ok else 'FAIL'
print(json.dumps(out, indent=1)); json.dump(out, open('patterns/s2_result.json', 'w'), indent=1)
