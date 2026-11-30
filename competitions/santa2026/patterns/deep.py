import sys, math, collections, statistics as st; sys.path.insert(0, 'src'); from scorer import load_puzzles
def excess(a, b, qmax):
    x, y = b, a; h0, h1, k0, k1 = 0, 1, 1, 0; best = 0; bq = None
    while y:
        c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
        if k1 > qmax or k1 > (a >> 20): break
        e = abs(b*k1 - a*h1)
        s = 60 if e == 0 else math.log2(a / k1) - math.log2(e)   # bits explained beyond Dirichlet's chance level
        if s > best: best, bq = s, k1
    return best, bq
P = load_puzzles('data/practice_puzzles.csv')
for qmax in (2**12, 2**16, 2**20):
    row = []
    for fam in ('independent', 'mixed', 'multiplicative', 'shared'):
        v = []
        for p in [p for p in P.values() if p['family'] == fam][:20]:
            T = sorted(p['targets'])
            for i, a in enumerate(T):
                for b in T[i+1:]: v.append(excess(a, b, qmax)[0])
        row.append('%s %.1f%%' % (fam[:5], 100*sum(x > 12 for x in v)/len(v)))
    print('multipliers up to 2^%d:' % int(math.log2(qmax)), ' | '.join(row))
