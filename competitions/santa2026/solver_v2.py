"""v2: beam-search decomposition (width W) replacing v1's greedy; same table + delta logic."""
import csv, json, sys, math, os
sys.path.insert(0, os.path.dirname(__file__)); import solver_v1 as V1
from scorer import load_puzzles, run
W = 16
def decompose_beam(t, K, L, w=W):
    """states: (cost, value, steps_reversed). Reduce value to <= K. h = log(value)/log(K)*1.5."""
    if t <= K: return t, []
    lk = math.log(K); h = lambda v: math.log(v)/lk*1.5
    beam = [(0, t, ())]; best = None
    while beam:
        cand = {}
        for c, v, st in beam:
            for m in range(2, K + 1):
                q, r = divmod(v, m)
                if q < 1: continue
                if r == 0: opts = [(c + 1, q, ('*', m, 0, '+'))]
                else:
                    opts = [(c + 2, q, ('*', m, r, '+'))]
                    if (q + 1)*m <= L and m - r <= K: opts.append((c + 2, q + 1, ('*', m, m - r, '-')))
                for c2, q2, s in opts:
                    if q2 <= K:
                        if best is None or c2 < best[0]: best = (c2, q2, st + (s,))
                        continue
                    if best is not None and c2 + 1 >= best[0]: continue
                    if q2 not in cand or cand[q2][0] > c2: cand[q2] = (c2, q2, st + (s,))
        beam = sorted(cand.values(), key=lambda x: x[0] + h(x[1]))[:w]
    return best[1], list(best[2])[::-1]
def emit(base, steps, dst, T):
    prog = []; first = True
    for op, m, r, sg in steps:
        prog.append(['*', T(base) if first else dst, T(m), dst]); first = False
        if r: prog.append([sg, dst, T(r), dst])
    return prog
def cost_steps(st): return sum(1 + (s[2] != 0) for s in st)
def solve_big(p, K):
    start, targets, L = p['start'], p['targets'], p['limit']
    K = min(K, L, 44); T = lambda v: v - 1; ACC, TMP = 45, 46
    prog = [['/', 0, 0, 47], ['/', 47, 47, 0]] + [['+', v - 2, 0, v - 1] for v in range(2, K + 1)]
    covered = set(start) | set(range(1, K + 1)); prev = None
    for t in targets:
        if t in covered: continue
        b, st = decompose_beam(t, K, L); best = ('full', cost_steps(st), (b, st))
        if prev is not None:
            d = t - prev
            if 0 < d <= K: best = min(best, ('dplus', 1, None), key=lambda x: x[1])
            elif 0 < -d <= K: best = min(best, ('dminus', 1, None), key=lambda x: x[1])
            elif d > 0:
                bd, sd = decompose_beam(d, K, L, w=8); cd = cost_steps(sd) + 1
                if cd < best[1]: best = ('dbig', cd, (bd, sd))
            elif d < 0:
                bd, sd = decompose_beam(-d, K, L, w=8); cd = cost_steps(sd) + 1
                if cd < best[1]: best = ('dbigm', cd, (bd, sd))
        kind = best[0]
        if kind == 'full':
            if best[2][1]: prog += emit(best[2][0], best[2][1], ACC, T)
        elif kind == 'dplus': prog.append(['+', ACC, T(t - prev), ACC])
        elif kind == 'dminus': prog.append(['-', ACC, T(prev - t), ACC])
        else:
            bd, sd = best[2]
            if sd: prog += emit(bd, sd, TMP, T); src = TMP
            else: src = T(bd)
            prog.append(['+' if kind == 'dbig' else '-', ACC, src, ACC])
        covered.add(t); prev = t
    return prog
def solve(p):
    best = V1.solve(p)
    for K in (24, 32, 40, 44):
        if K > p['limit']: continue
        try: prog = solve_big(p, K)
        except Exception as e: continue
        ok, n, why = run(p, prog)
        if ok and (best is None or n < len(best)): best = prog
    return best
if __name__ == '__main__':
    from multiprocessing import Pool
    P = load_puzzles(sys.argv[1]); out = sys.argv[2]; ids = list(P)
    with Pool(2) as pool: progs = pool.map(solve, [P[i] for i in ids], chunksize=10)
    tot = 0; bad = []
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for pid, prog in zip(ids, progs):
            ok, n, why = run(P[pid], prog or [])
            if not ok: bad.append((pid, why))
            tot += len(prog or []); w.writerow([pid, json.dumps(prog, separators=(',', ':'))])
    print('TOTAL', tot, 'invalid', len(bad), bad[:5])
