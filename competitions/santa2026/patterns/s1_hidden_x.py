import sys, json, collections; sys.path.insert(0, '/home/claude/santa2026/src'); from scorer import load_puzzles
def rels(a, b, qmax=4096):
    x, y = b, a; h0, h1, k0, k1 = 0, 1, 1, 0
    while y:
        c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
        if k1 > qmax: return None
        e = b*k1 - a*h1
        if h1 and abs(e) < max(a // h1, 1) >> 12: return h1, k1, e
def largest(T):
    best = 1
    for i, a in enumerate(T):
        for b in T[i+1:]:
            r = rels(a, b)
            if not r or r[1] < 2: continue
            X = round(a / r[1])
            if X < 2**12: continue
            n = sum(1 for t in T if 1 <= round(t / X) <= 4096 and abs(t - round(t / X)*X) < X >> 12)
            best = max(best, n)
    return best
out = {}
for path, lab in (('/home/claude/santa2026/data/practice_puzzles.csv', None), ('/home/claude/santa2026/data/puzzles.csv', 'scored')):
    agg = collections.defaultdict(list)
    for p in load_puzzles(path).values():
        f = lab or p['family']
        if f != 'tiny': agg[f].append(largest(sorted(p['targets'])))
    for f, v in agg.items(): out[f] = dict(puzzles=len(v), share_ge3=round(sum(x >= 3 for x in v)/len(v), 4), max=max(v), mean=round(sum(v)/len(v), 2))
ok = out['shared']['share_ge3'] >= 0.20 and out['independent']['share_ge3'] <= 0.02
out['verdict'] = 'PASS' if ok else 'FAIL'
print(json.dumps(out, indent=1)); json.dump(out, open('patterns/s1_result.json', 'w'), indent=1)
