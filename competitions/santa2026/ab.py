import sys, time, importlib; sys.path.insert(0, '/home/claude/santa2026/src')
from scorer import load_puzzles, run
from multiprocessing import Pool
P = load_puzzles('/home/claude/santa2026/data/practice_puzzles.csv'); ids = [i for i, p in P.items() if p['family'] != 'tiny'][::4]
variants = [(m, eval('dict(%s)' % kw)) for m, kw in (a.split(':', 1) for a in sys.argv[1:])]
def one(args):
    i, k = args; m, kw = variants[k]; mod = importlib.import_module(m); prog = mod.solve(P[i], **kw); ok, n, w = run(P[i], prog); assert ok, (m, i, w); return i, k, n
if __name__ == '__main__':
    t0 = time.time()
    with Pool(2) as pool: res = pool.map(one, [(i, k) for i in ids for k in range(len(variants))])
    tot = [0]*len(variants); fam = {}
    for i, k, n in res: tot[k] += n; fam.setdefault(P[i]['family'], [0]*len(variants))[k] += n
    print(' | '.join('%s %s: %d' % (m, kw, t) for (m, kw), t in zip(variants, tot)), '(%.0fs)' % (time.time() - t0))
    for f, v in fam.items(): print('  ', f, v)
