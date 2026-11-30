"""v6 (from v5): chains may finish on a product/sum/difference of two registers.
v5 (from v4): keeps the seeds as free registers; wider (D, H) tuning; beam width option.
v4: register set fitted per puzzle = digits 1..D + highly composite multipliers + repeated gaps + hidden common factors; beam over (m in M, r in R)."""
import csv, json, sys, os, math
from math import gcd
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__)); import beam4 as B; import solver_v2 as V2
from scorer import load_puzzles, run
ACC, TMP, ONE = 46, 47, 47
PAIRS = {}
def chain_prog(base, steps, dst, reg):
    prog = []; first = True
    if isinstance(base, tuple):
        op, a, b2 = PAIRS[base[1]]; prog.append([op, reg[a], reg[b2], dst]); first = False
        if not steps: return prog
    for m, r, sg in steps:
        prog.append(['*', reg[base] if first else dst, reg[m], dst]); first = False
        if r: prog.append([sg, dst, reg[r], dst])
    return prog
def solve_big(p, D, H, use_gaps=True, use_factors=True, w=16, use_pairs=True):
    S, T, L = p['start'], p['targets'], p['limit']
    D = min(D, L); reg = {}; nxt = 0
    for k, v in enumerate(S):                       # spoke 4: seeds stay where they are (free values)
        if v not in reg: reg[v] = k
    nxt = len(S); prog = [['/', 0, 0, nxt]]; reg.setdefault(1, nxt); nxt += 1 if reg[1] == nxt else 0
    if reg[1] != len(S): prog = []
    for v in range(2, D + 1):                       # digits, reusing seeds that already are digits
        if v in reg: continue
        if nxt >= ACC: return None
        a = next(((x, v - x) for x in range(v - 1, 0, -1) if x in reg and v - x in reg), None)
        prog.append(['+', reg[a[0]], reg[a[1]], nxt]); reg[v] = nxt; nxt += 1
    for h in [h for h in B.HC if h <= L][:H]:                    # highly composite multipliers, each one product of pool values
        f = next(((a, h // a) for a in sorted(reg) if a > 1 and h % a == 0 and h // a in reg), None)
        if f is None or nxt >= ACC: continue
        prog.append(['*', reg[f[0]], reg[f[1]], nxt]); reg[h] = nxt; nxt += 1
    M = [v for v in reg if v >= 2 and v <= 10**6]; R = [v for v in reg if v <= max(D, 64)]
    pairs = {}
    if use_pairs:
        vals = sorted(reg)
        for i, a in enumerate(vals):
            for b2 in vals[i:]:
                for op, x in (('*', a*b2), ('+', a + b2)):
                    if x <= L and x not in reg and x not in pairs: pairs[x] = (op, a, b2)
                if a != b2:
                    hi, lo = max(a, b2), min(a, b2)
                    if hi - lo not in reg and hi - lo not in pairs: pairs[hi - lo] = ('-', hi, lo)
    PAIRS.clear(); PAIRS.update(pairs)
    def cost(t, term, R_=R):
        r = B.decompose(t, M, R_, term, L, w=w, pairs=pairs if use_pairs else None); return r
    term = set(reg)
    targets = [t for t in sorted(T) if t not in set(S) and t not in reg]
    # spoke 3: hidden common factors
    if use_factors:
        fc = Counter(g for i, a in enumerate(targets) for b in targets[i+1:] for g in [gcd(a, b)] if g > max(reg))
        for g, n in fc.most_common(6):
            if nxt >= ACC: break
            cg = cost(g, term)
            if cg is None: continue
            gain = 0
            for t in targets:
                if t % g == 0:
                    a = cost(t, term); b = cost(t, term | {g})
                    if a and b: gain += a[0] - b[0]
            if gain > cg[0] + 1:
                prog += chain_prog(cg[1], cg[2], nxt, reg) if cg[2] else []; reg[g] = nxt; term.add(g); nxt += 1
    # spoke 2: repeated gaps between sorted neighbours
    if use_gaps:
        gaps = Counter(b - a for a, b in zip(targets, targets[1:]) if b - a > D)
        for g, n in gaps.most_common(8):
            if n < 2 or nxt >= ACC: break
            cg = cost(g, term)
            if cg is None: continue
            if n*(cg[0]) > cg[0] + n:                       # each use saves (chain cost) and costs 1
                prog += chain_prog(cg[1], cg[2], nxt, reg) if cg[2] else []; reg[g] = nxt; term.add(g); nxt += 1
    prev = None
    for t in targets:
        best = None
        full = cost(t, term)
        if full: best = ('full', full[0], full)
        if prev is not None:
            d = t - prev
            if d in reg: best = ('dreg', 1, d) if best is None or best[1] > 1 else best
            elif d > 0:
                cd = cost(d, term)
                if cd and (best is None or cd[0] + 1 < best[1]): best = ('dchain', cd[0] + 1, cd)
        if best is None: return None
        if best[0] == 'full':
            c, b, st = best[2]
            if st: prog += chain_prog(b, st, ACC, reg)
            else: prog.append(['+', reg[b], reg[b], ACC]) if False else None
        elif best[0] == 'dreg': prog.append(['+', ACC, reg[best[2]], ACC])
        else:
            c, b, st = best[2]
            if st: prog += chain_prog(b, st, TMP, reg); prog.append(['+', ACC, TMP, ACC])
            else: prog.append(['+', ACC, reg[b], ACC])
        prog = [x for x in prog if x]; prev = t
    return prog
def solve(p, configs=((16, 28), (20, 24), (24, 20), (28, 16), (32, 12)), **kw):
    kw.setdefault('use_gaps', False); kw.setdefault('use_factors', False)
    best = None
    if p.get('family') == 'tiny' or max(p['targets']) <= 64:
        best = V2.solve(p)
    for D, H in configs:
        try: prog = solve_big(p, D, H, **kw)
        except Exception as e: prog = None
        if prog is None: continue
        ok, n, why = run(p, prog)
        if ok and (best is None or n < len(best)): best = prog
    if best is None: best = V2.solve(p)
    return best
if __name__ == '__main__':
    from multiprocessing import Pool
    P = load_puzzles(sys.argv[1]); out = sys.argv[2]; ids = list(P)
    with Pool(2) as pool: progs = pool.map(solve, [P[i] for i in ids], chunksize=5)
    tot = 0; bad = []
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for pid, prog in zip(ids, progs):
            ok, n, why = run(P[pid], prog or [])
            if not ok: bad.append((pid, why))
            tot += len(prog or []); w.writerow([pid, json.dumps(prog, separators=(',', ':'))])
    print('TOTAL', tot, 'invalid', len(bad), bad[:5])
