import sys, csv, json, functools; sys.path.insert(0, 'src')
import solver_v15 as V; from scorer import load_puzzles, run
from multiprocessing import Pool
def f(p): return V.solve(p, w=32)
if __name__ == '__main__':
    P = load_puzzles(sys.argv[1]); ids = list(P)
    with Pool(2) as pool: progs = pool.map(f, [P[i] for i in ids], chunksize=5)
    tot = 0; bad = []
    with open(sys.argv[2], 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['id', 'program'])
        for pid, prog in zip(ids, progs):
            ok, n, why = run(P[pid], prog or [])
            if not ok: bad.append((pid, why))
            tot += len(prog or []); w.writerow([pid, json.dumps(prog, separators=(',', ':'))])
    print('TOTAL', tot, 'invalid', len(bad), bad[:5])
