import sys, time, math, statistics as st; sys.path.insert(0, '/home/claude/santa2026/src')
import mitm, beam5 as B5, beam4 as B; from scorer import load_puzzles
P = load_puzzles('/home/claude/santa2026/data/practice_puzzles.csv')
for fam in ('independent', 'mixed', 'shared', 'multiplicative'):
    ps = [p for p in P.values() if p['family'] == fam][:2]; rows = []
    for p in ps:
        L = p['limit']; V = set(p['start']) | set(range(1, 21)) | set(h for h in B.HC[:24] if h <= L)
        t0 = time.time(); lv = mitm.build_levels(V, L); tb = time.time() - t0
        M = [v for v in V if 2 <= v <= 10**6]; R = list(V); term = set(V)
        for t in p['targets'][:12]:
            if t in V: continue
            b = B5.decompose(t, M, R, term, L, w=32); bc = b[0] if b else 99
            r = mitm.best_tree(lv, t, maxcost=min(bc - 1, 7)); mc = r[0] if r else 99
            rows.append((math.log2(t), bc, mc))
    n = len(rows); bc = sum(r[1] for r in rows); mc = sum(min(r[1], r[2]) for r in rows)
    print('%-14s targets %d  bits %.0f | beam %.2f/target | min(beam, tree) %.2f/target (%+.1f%%) | tree wins %d | level sizes %s | build %.0fs' % (
        fam, n, st.mean(r[0] for r in rows), bc/n, mc/n, 100*(mc/bc - 1), sum(r[2] < r[1] for r in rows), [len(l['v']) for l in lv], tb))
