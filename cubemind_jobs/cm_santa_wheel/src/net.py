"""Net: keep the cheapest VALID program per puzzle across any number of submission files.
usage: python3 src/net.py data/puzzles.csv out.csv sub_a.csv sub_b.csv ...   (every program re-verified by scorer.run)"""
import sys, csv, json, collections
from scorer import load_puzzles, run
csv.field_size_limit(10**9)
P = load_puzzles(sys.argv[1]); out = sys.argv[2]; best = {}; won = collections.Counter()
for path in sys.argv[3:]:
    for r in csv.DictReader(open(path)):
        i = r['id']
        if i not in P: continue
        prog = json.loads(r['program']); ok, n, _ = run(P[i], prog)
        if ok and (i not in best or n < best[i][0]): best[i] = (n, prog, path)
missing = [i for i in P if i not in best]
if missing: sys.exit('missing valid program for %d puzzles, e.g. %s' % (len(missing), missing[:3]))
with open(out, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'program'])
    for i in P: n, prog, src = best[i]; won[src] += 1; w.writerow([i, json.dumps(prog, separators=(',', ':'))])
print('NET TOTAL', sum(b[0] for b in best.values()), 'wins by file', dict(won))
