"""Santa 2026 solver v1: digit table 1..K + variable-radix Horner (exact divisors first) + delta-from-previous-target; exact BFS for tiny puzzles."""
import csv, json, sys, itertools
from collections import deque
sys.path.insert(0, __import__('os').path.dirname(__file__)); from scorer import load_puzzles, run
def decompose(t, K):
    """Top-down: t -> list of steps from a table value up to t. Greedy: largest divisor m <= K (1 op), else best of acc*m + r / acc*m - r' (2 ops)."""
    steps = []
    while t > K:
        m = next((m for m in range(K, 1, -1) if t % m == 0), None)
        if m and t // m >= 1:
            steps.append(('*', m, 0)); t //= m; continue
        best = None
        for m in range(K, 1, -1):
            q, r = divmod(t, m)
            if q >= 1 and r <= K: c = (q, ('*', m, r)); best = c; break
        steps.append(best[1]); t = best[0]
    return t, steps[::-1]          # base value (<= K, in table) and forward steps
def cost(t, K):
    if t <= K: return 0
    b, st = decompose(t, K); return sum(1 + (s[2] != 0) for s in st)
def emit(base, steps, K, dst, T):
    """forward program writing into dst; T(v) = register of table value v."""
    prog = []; first = True
    for op, m, r in steps:
        if first: prog.append(['*', T(base), T(m), dst]); first = False
        else: prog.append(['*', dst, T(m), dst])
        if r: prog.append(['+', dst, T(r), dst])
    return prog
def solve_big(p, K):
    start, targets, L = p['start'], p['targets'], p['limit']
    K = min(K, L, 44); prog = []
    T = lambda v: v - 1                                  # table value v lives in register v-1
    ACC, TMP = 45, 46
    # build 1 from a seed into register 47, then the table 1..K into registers 0..K-1 (overwrites seeds; seeds copied first if needed)
    s0 = 0; prog.append(['/', s0, s0, 47]); one = 47
    prog.append(['+', 47, 47 - 47 + 47, 47]) if False else None
    prog = [x for x in prog if x]
    prog.append(['/', 47, 47, 0])                         # register 0 = 1
    for v in range(2, K + 1): prog.append(['+', v - 2, 0, v - 1])   # v = (v-1) + 1
    covered = set(start) | set(range(1, K + 1)); prev = None
    for t in targets:
        if t in covered: continue
        c_full = cost(t, K)
        opt = ('full', c_full)
        if prev is not None:
            if t > prev and t - prev <= K: opt = min(opt, ('dplus', 1), key=lambda x: x[1])
            elif prev > t and prev - t <= K: opt = min(opt, ('dminus', 1), key=lambda x: x[1])
            elif t > prev:
                cd = cost(t - prev, K) + 1
                if cd < opt[1]: opt = ('dbig', cd)
        if opt[0] == 'full':
            b, st = decompose(t, K)
            if not st: continue
            prog += emit(b, st, K, ACC, T)
        elif opt[0] == 'dplus': prog.append(['+', ACC, T(t - prev), ACC])
        elif opt[0] == 'dminus': prog.append(['-', ACC, T(prev - t), ACC])
        else:
            d = t - prev
            if d <= K: prog.append(['+', ACC, T(d), ACC])
            else:
                b, st = decompose(d, K); prog += emit(b, st, K, TMP, T); prog.append(['+', ACC, TMP, ACC])
        covered.add(t); prev = t
    return prog
def solve_tiny(p, maxdepth=8):
    """exact iterative deepening over value multisets (small numbers only)."""
    start, targets, L = tuple(p['start']), set(p['targets']), p['limit']
    need0 = targets - set(start)
    if not need0: return []
    for depth in range(1, maxdepth + 1):
        res = _dfs(list(start), need0, L, depth, [])
        if res is not None: return res
    return None
def _dfs(vals, need, L, depth, prog):
    if not need: return prog
    if len(need) > depth: return None
    n = len(vals)
    for i in range(n):
        for j in range(n):
            a, b = vals[i], vals[j]
            for op in '+-*/':
                if op == '+': v = a + b
                elif op == '-': v = a - b if a > b else None
                elif op == '*': v = a*b
                else: v = a//b if a % b == 0 else None
                if v is None or v > L or v in vals: continue
                if n >= 48: continue
                r = _dfs(vals + [v], need - {v}, L, depth - 1, prog + [[op, i, j, n]])
                if r is not None: return r
    return None
def solve(p):
    best = None
    if max(p['targets']) <= 64 and len(p['targets']) <= 6:
        t = solve_tiny(p)
        if t is not None: best = t
    for K in (12, 16, 20, 24, 28, 32, 36, 40, 44):
        if K > p['limit']: continue
        try: prog = solve_big(p, K)
        except Exception: continue
        ok, n, why = run(p, prog)
        if ok and (best is None or n < len(best)): best = prog
    return best
if __name__ == '__main__':
    P = load_puzzles(sys.argv[1]); out = sys.argv[2]; tot = 0; fails = []
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for k, (pid, p) in enumerate(P.items()):
            prog = solve(p)
            if prog is None: fails.append(pid); prog = []
            ok, n, why = run(p, prog)
            if not ok: fails.append((pid, why))
            tot += len(prog); w.writerow([pid, json.dumps(prog, separators=(',', ':'))])
            if k % 200 == 0: print(k, tot, flush=True)
    print('TOTAL', tot, 'fails', fails[:10], len(fails))
