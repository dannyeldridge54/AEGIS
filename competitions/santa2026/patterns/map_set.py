"""Map every puzzle: structural markers per puzzle, a type classifier trained on the labelled practice set (leave-one-out
accuracy reported), predicted type for every scored puzzle, and cost per puzzle from the best submission so far.
Output: patterns/map_scored.jsonl (one line per puzzle) + patterns/map_summary.json."""
import sys, json, math, csv, collections, statistics as st
sys.path.insert(0, '/home/claude/santa2026/src'); from scorer import load_puzzles
from sympy import factorint
csv.field_size_limit(10**9)
def rels(a, b, qmax=4096):
    x, y = b, a; h0, h1, k0, k1 = 0, 1, 1, 0
    while y:
        c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
        if k1 > qmax: return None
        e = b*k1 - a*h1
        if h1 and abs(e) < max(a // h1, 1) >> 12: return h1, k1, e
def markers(p):
    T = sorted(p['targets']); n = len(T); pairs = 0; linked = 0; mult = collections.Counter(); best = 1
    for i, a in enumerate(T):
        for b in T[i+1:]:
            pairs += 1; r = rels(a, b)
            if not r: continue
            linked += 1; mult['1' if r[0] == 1 and r[1] == 1 else 'k' if r[1] == 1 else 'p/q'] += 1
            if r[1] >= 2:
                X = round(a / r[1])
                if X >= 4096: best = max(best, sum(1 for t in T if 1 <= round(t / X) <= 4096 and abs(t - round(t / X)*X) < X >> 12))
    lpf = [math.log2(max(factorint(t))) / math.log2(t) for t in T if t > 3]
    gaps = [math.log2(b - a) - math.log2(b) for a, b in zip(T, T[1:])]
    return dict(n=n, bits=round(math.log2(T[-1]), 2), lim_bits=round(math.log2(p['limit']), 2), seeds=len(p['start']), seed_max=max(p['start']),
                link_share=round(linked / max(pairs, 1), 4), link_unit=mult['1'], link_k=mult['k'], link_pq=mult['p/q'], hidden_x=best,
                lpf_med=round(st.median(lpf), 3) if lpf else None, lpf_low=round(sum(x < .5 for x in lpf) / max(len(lpf), 1), 3),
                gap_med=round(st.median(gaps), 2) if gaps else 0, near_dup=round(sum(g < -20 for g in gaps) / max(len(gaps), 1), 3))
KEYS = ['bits', 'lim_bits', 'link_share', 'hidden_x', 'lpf_med', 'lpf_low', 'gap_med', 'near_dup', 'seeds']
def vec(m): return [float(m[k] or 0) for k in KEYS]
Pp = load_puzzles('/home/claude/santa2026/data/practice_puzzles.csv'); Ps = load_puzzles('/home/claude/santa2026/data/puzzles.csv')
prac = [(markers(p), p['family']) for p in Pp.values() if p['family'] != 'tiny']
cols = list(zip(*[vec(m) for m, _ in prac])); mu = [st.mean(c) for c in cols]; sd = [st.pstdev(c) or 1 for c in cols]
z = lambda m: [(x - a) / b for x, a, b in zip(vec(m), mu, sd)]
Z = [(z(m), f) for m, f in prac]
def knn(v, pool, k=7):
    d = sorted(pool, key=lambda q: sum((a - b)**2 for a, b in zip(v, q[0])))[:k]; c = collections.Counter(f for _, f in d)
    f, n = c.most_common(1)[0]; return f, round(n / k, 2)
loo = sum(knn(v, Z[:i] + Z[i+1:])[0] == f for i, (v, f) in enumerate(Z)) / len(Z)
best = {}
for path in ['/home/claude/santa2026/sub_net.csv', '/home/claude/santa2026/sub_v7.csv']:
    try:
        for r in csv.DictReader(open(path)):
            n = len(json.loads(r['program'])); best[r['id']] = min(n, best.get(r['id'], 10**9))
    except FileNotFoundError: pass
rows = []; by = collections.defaultdict(list)
with open('patterns/map_scored.jsonl', 'w') as fh:
    for i, p in Ps.items():
        m = markers(p)
        if max(p['targets']) <= 64: f, conf = 'tiny', 1.0
        else: f, conf = knn(z(m), Z)
        m.update(id=i, type=f, type_conf=conf, cost=best.get(i), cost_per_target=round(best[i] / m['n'], 2) if i in best else None)
        fh.write(json.dumps(m) + '\n'); by[f].append(m)
summ = dict(classifier='kNN k=7 on z-scored markers ' + ','.join(KEYS), practice_loo_accuracy=round(loo, 3), types={})
for f, ms in sorted(by.items()):
    c = [m['cost'] for m in ms if m['cost']]
    summ['types'][f] = dict(puzzles=len(ms), mean_conf=round(st.mean(m['type_conf'] for m in ms), 2), cost_total=sum(c),
        cost_per_target=round(sum(c) / sum(m['n'] for m in ms), 2), hidden_x_ge3=round(sum(m['hidden_x'] >= 3 for m in ms) / len(ms), 3),
        link_share=round(st.mean(m['link_share'] for m in ms), 4), lpf_med=round(st.median(m['lpf_med'] for m in ms if m['lpf_med']), 3), bits=round(st.mean(m['bits'] for m in ms), 1))
json.dump(summ, open('patterns/map_summary.json', 'w'), indent=1); print(json.dumps(summ, indent=1))
