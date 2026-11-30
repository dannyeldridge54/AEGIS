"""v16 (from v15): exact tree search per target (mitm.py): t = X op Y with X, Y single-register trees of up to 3 instructions.\nv15 (from v14): option pairs2 — chains may also start from (a op b) op c (two instructions).\nv14 (from v13): register redesign step 1 — two-free-register instructions: chains may start from a op b of any two registers,\nand step remainders may be a op b built in a scratch register (beam5).\nv13 (from v11): option r_all — addends may be any register value, not only small digits.\nv11 (from v10): anchors: the last A targets stay in their own registers; links may start from any of them.\nv10 = v9 + extra highly composite multipliers.\nv9 (from v8): prime geometry spoke: t = (1000-smooth part s) x (rough part), built rough-first then one multiply.\nv8 (from v7): hidden shared values X (t = k*X + r for >= 3 targets) built once into a kept register.\nv7 (from v5): targets linked by exact relations b*q = a*p + e (continued fractions) and a greedy target order.\nv5 (from v4): keeps the seeds as free registers; wider (D, H) tuning; beam width option.
v4: register set fitted per puzzle = digits 1..D + highly composite multipliers + repeated gaps + hidden common factors; beam over (m in M, r in R)."""
import csv, json, sys, os, math
from sympy import factorint
from math import gcd
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__)); import beam4 as B; import beam5 as B5; import mitm as MT;
EXTRA_HC = [576, 672, 756, 792, 864, 880, 896, 924, 936, 952, 960, 968, 980, 900, 700]; import solver_v2 as V2
from scorer import load_puzzles, run
ACC, TMP, ONE = 46, 47, 47
PAIRS = {}; SCR = [None]
def chain_prog(base, steps, dst, reg):
    prog = []; first = True
    if isinstance(base, tuple):                      # start from a op b of two free registers, or (a op b) op c
        e = PAIRS[base[1]]
        if e[0] == '2':
            _, op2, pv, c, rev = e; op, a, b = PAIRS[pv]; prog.append([op, reg[a], reg[b], dst])
            prog.append([op2, reg[c], dst, dst] if rev else [op2, dst, reg[c], dst])
        else:
            op, a, b = e; prog.append([op, reg[a], reg[b], dst])
        first = False
    for m, r, sg in steps:
        prog.append(['*', reg[base] if first else dst, reg[m], dst]); first = False
        if isinstance(r, tuple):                     # remainder built from two free registers in the scratch register
            op, a, b = PAIRS[r[1]]; prog.append([op, reg[a], reg[b], SCR[0]]); prog.append([sg, dst, SCR[0], dst])
        elif r: prog.append([sg, dst, reg[r], dst])
    return prog
def solve_big(p, D, H, use_gaps=True, use_factors=True, w=16, use_hidden=True, use_smooth=True, use_xhc=True, anchors=3, r_all=True, use_pairs=True, pair_res=True, pairs2=True, trees=True):
    SLOTS = [ACC - k for k in range(anchors)]; LIM = SLOTS[-1]
    if use_pairs and pair_res: LIM -= 1; SCR[0] = LIM
    S, T, L = p['start'], p['targets'], p['limit']
    D = min(D, L); reg = {}; nxt = 0
    for k, v in enumerate(S):                       # spoke 4: seeds stay where they are (free values)
        if v not in reg: reg[v] = k
    nxt = len(S); prog = [['/', 0, 0, nxt]]; reg.setdefault(1, nxt); nxt += 1 if reg[1] == nxt else 0
    if reg[1] != len(S): prog = []
    for v in range(2, D + 1):                       # digits, reusing seeds that already are digits
        if v in reg: continue
        if nxt >= LIM: return None
        a = next(((x, v - x) for x in range(v - 1, 0, -1) if x in reg and v - x in reg), None)
        prog.append(['+', reg[a[0]], reg[a[1]], nxt]); reg[v] = nxt; nxt += 1
    for h in [h for h in (sorted(set(B.HC) | set(EXTRA_HC)) if use_xhc else B.HC) if h <= L][:H]:                    # highly composite multipliers, each one product of pool values
        f = next(((a, h // a) for a in sorted(reg) if a > 1 and h % a == 0 and h // a in reg), None)
        if f is None or nxt >= LIM: continue
        prog.append(['*', reg[f[0]], reg[f[1]], nxt]); reg[h] = nxt; nxt += 1
    M = [v for v in reg if v >= 2 and v <= 10**6]; R = [v for v in reg if v <= (L if r_all else max(D, 64))]
    PAIRS.clear()
    if use_pairs:
        vals = sorted(reg)
        for i, a in enumerate(vals):
            for b2 in vals[i:]:
                for op, x in (('*', a*b2), ('+', a + b2)):
                    if 1 < x <= L and x not in reg and x not in PAIRS: PAIRS[x] = (op, a, b2)
                if a != b2 and b2 - a not in reg and b2 - a not in PAIRS: PAIRS[b2 - a] = ('-', b2, a)
        if pairs2:                                     # level 2: (a op b) op c, two instructions
            lvl1 = list(PAIRS.items())
            for pv, _ in lvl1:
                for c in vals:
                    for op2, x, rev in (('*', pv*c, 0), ('+', pv + c, 0), ('-', pv - c, 0), ('-', c - pv, 1)):
                        if 1 < x <= L and x not in reg and x not in PAIRS: PAIRS[x] = ('2', op2, pv, c, rev)
    def cost(t, term, R_=R):
        r = B5.decompose(t, M, R_, term, L, w=w, pairs=PAIRS if use_pairs else None, pair_res=use_pairs and pair_res); return r
    term = set(reg)
    targets = [t for t in sorted(T) if t not in set(S) and t not in reg]
    # spoke 3: hidden common factors
    if use_factors:
        fc = Counter(g for i, a in enumerate(targets) for b in targets[i+1:] for g in [gcd(a, b)] if g > max(reg))
        for g, n in fc.most_common(6):
            if nxt >= LIM: break
            cg = cost(g, term)
            if cg is None: continue
            gain = 0
            for t in targets:
                if t % g == 0:
                    a = cost(t, term); b = cost(t, term | {g})
                    if a and b: gain += a[0] - b[0]
            if gain > cg[0] + 1:
                prog += chain_prog(cg[1], cg[2], nxt, reg) if (cg[2] or isinstance(cg[1], tuple)) else []; reg[g] = nxt; term.add(g); nxt += 1
    # spoke 2: repeated gaps between sorted neighbours
    if use_gaps:
        gaps = Counter(b - a for a, b in zip(targets, targets[1:]) if b - a > D)
        for g, n in gaps.most_common(8):
            if n < 2 or nxt >= LIM: break
            cg = cost(g, term)
            if cg is None: continue
            if n*(cg[0]) > cg[0] + n:                       # each use saves (chain cost) and costs 1
                prog += chain_prog(cg[1], cg[2], nxt, reg) if (cg[2] or isinstance(cg[1], tuple)) else []; reg[g] = nxt; term.add(g); nxt += 1
    def relations(a, b, qmax=4096):
        """b*q = a*p + e with small p, q (continued fraction of b/a); returns list of (p, q, e)."""
        x, y = b, a; h0, h1, k0, k1 = 0, 1, 1, 0; out = []
        while y:
            c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
            if k1 > qmax: break
            e = b*k1 - a*h1
            if abs(e) < max(a // max(h1, 1), 1) >> 8: out.append((h1, k1, e))
        return out
    cc = {}
    def C(x):
        if x in reg: return (0, x, [])
        if x not in cc: cc[x] = cost(x, term)
        return cc[x]
    def emit(x, dst):                   # put value x in a register; returns (register index, instructions)
        if x in reg: return reg[x], []
        c, b, st = C(x)
        if not st and not isinstance(b, tuple): return reg[b], []
        return dst, chain_prog(b, st, dst, reg)
    def edge(a, b):
        """cheapest way to turn ACC=a into ACC=b: (cost, plan)."""
        best = None
        d = b - a
        if d != 0:
            cd = C(abs(d))
            if cd: c = cd[0] + 1; best = (c, ('delta', d))
        for p, q, e in (relations(a, b) if b > a else []) + ([(p, q, e) for q, p, e in [(p, q, -e) for p, q, e in relations(b, a)]] if a > b else []):
            if a*p > L or a*p + e <= 0 or a*p + e > L: continue
            c = 0; ok = True
            for x in (p, q, abs(e)):
                if x in (0, 1): continue
                cx = C(x)
                if cx is None: ok = False; break
                c += cx[0] + 1
            if not ok: continue
            if best is None or c < best[0]: best = (c, ('rel', p, q, e))
        return best
    def apply(plan):
        out = []
        if plan[0] == 'tree':
            rec = plan[1]
            if rec[0] == 'in': return MT.build_prog(TL, rec[1], rec[2], reg, ACC)
            _, opc, (i, xv), (j, yv) = rec
            px = MT.build_prog(TL, i, xv, reg, ACC) if i > 0 else None
            py = MT.build_prog(TL, j, yv, reg, SCR[0]) if j > 0 else None
            xr = ACC if i > 0 else reg[xv]; yr = SCR[0] if j > 0 else reg[yv]
            out = (px or []) + (py or []) + [[opc, xr, yr, ACC]]
            return out
        if plan[0] == 'fac':
            s = plan[1]; c0, b, st = C(t_cur[0] // s)
            if st or isinstance(b, tuple): out += chain_prog(b, st, ACC, reg)
            else: out.append(['*', reg[b], reg[1], ACC])
            rs, i2 = emit(s, TMP); out += i2; out.append(['*', ACC, rs, ACC])
            return out
        if plan[0] == 'hx':
            _, X, k, r = plan
            if k == 1: out.append(['+', reg[X], reg[X], ACC] if False else ['*', reg[X], reg[1], ACC])
            else: rk, i2 = emit(k, TMP); out += i2; out.append(['*', reg[X], rk, ACC])
            if r: rr, i2 = emit(abs(r), TMP); out += i2; out.append(['+' if r > 0 else '-', ACC, rr, ACC])
            return out
        if plan[0] == 'delta':
            d = plan[1]; r, ins = emit(abs(d), TMP); out += ins; out.append(['+' if d > 0 else '-', ACC, r, ACC])
        else:
            _, p, q, e = plan
            if p != 1: r, ins = emit(p, TMP); out += ins; out.append(['*', ACC, r, ACC])
            if e: r, ins = emit(abs(e), TMP); out += ins; out.append(['+' if e > 0 else '-', ACC, r, ACC])
            if q != 1: r, ins = emit(q, TMP); out += ins; out.append(['/', ACC, r, ACC])
        return out
    # spoke 6 (v8): hidden shared values X with t = k*X + r for >= 3 targets; X built once into a kept register
    HX = {}                                  # target -> (X, k, r)
    if use_hidden:
        cands = {}
        for i, a in enumerate(targets):
            for b in targets[i+1:]:
                for p_, q_, e_ in relations(a, b):
                    if q_ >= 2:
                        X = round(a / q_)
                        if X >= 4096 and X not in reg: cands[X] = 1
        scored = []
        for X in cands:
            mem = {}
            for t in targets:
                k = round(t / X); r = t - k*X
                if 1 <= k <= 4096 and abs(r) < X >> 12 and k*X <= L: mem[t] = (k, r)
            if len(mem) >= 3: scored.append((len(mem), X, mem))
        scored.sort(key=lambda z: -z[0])
        for _, X, mem in scored[:6]:
            if nxt >= LIM: break
            if any(t in HX for t in mem): continue
            cX = C(X)
            if cX is None: continue
            def hxc(k, r):
                c = 0
                for x in (k, abs(r)):
                    if x in (0, 1): continue
                    cx = C(x)
                    if cx is None: return None
                    c += cx[0] + 1
                return c + (1 if k == 1 and r == 0 else 0)
            gain = 0
            for t, (k, r) in mem.items():
                h = hxc(k, r); f = C(t)
                if h is not None and f is not None: gain += max(0, f[0] - h)
            if gain > cX[0] + 1:
                prog += chain_prog(cX[1], cX[2], nxt, reg) if (cX[2] or isinstance(cX[1], tuple)) else []; reg[X] = nxt; nxt += 1
                for t, (k, r) in mem.items():
                    h = hxc(k, r)
                    if h is not None: HX[t] = (X, k, r, h)
    def remap(ins, src, dst):
        out = []; written = False
        for op, i, j, d in ins:
            i2 = (dst if written else src) if i == ACC else i
            j2 = (dst if written else src) if j == ACC else j
            d2 = dst if d == ACC else d
            if d == ACC: written = True
            out.append([op, i2, j2, d2])
        return out
    left = list(targets); SM = {}; t_cur = [None]; TC = {}
    TL = MT.build_levels(list(reg), L) if trees else None
    held = {}                      # slot register -> value; order = use recency
    order = []
    while left:
        cand = []
        for t in left:
            f = C(t)
            if f: cand.append((f[0], t, ('full',), None))
            if t in HX: cand.append((HX[t][3], t, ('hx',) + HX[t][:3], None))
            if TL is not None and SCR[0] is not None:
                if t not in TC:
                    f0 = C(t); r_ = MT.best_tree(TL, t, maxcost=min((f0[0] if f0 else 9) - 1, 7)); TC[t] = r_
                if TC[t]: cand.append((TC[t][0], t, ('tree', TC[t][1]), None))
            if use_smooth:
                if t not in SM:
                    f = factorint(t); s = math.prod(q**e for q, e in f.items() if q <= 1000); SM[t] = None
                    if 1 < s < t:
                        cr, cs = C(t // s), C(s)
                        if cr and cs: SM[t] = (cr[0] + (cs[0] if s not in reg else 0) + 1, s)
                if SM[t]: cand.append((SM[t][0], t, ('fac', SM[t][1]), None))
        for slot, cur in held.items():
            near = sorted(left, key=lambda t: abs(t - cur))[:4]
            for t in left:
                if t in near or any(True for _ in relations(min(cur, t), max(cur, t))):
                    e = edge(cur, t)
                    if e: cand.append((e[0], t, e[1], slot))
        if not cand: return None
        c, t, plan, src = min(cand, key=lambda z: (z[0], z[1]))
        free = [s for s in SLOTS if s not in held]
        dst = free[0] if free else order[0]
        if plan[0] == 'full':
            c0, b, st = C(t)
            ins = chain_prog(b, st, ACC, reg) if (st or isinstance(b, tuple)) else []
        else: t_cur[0] = t; ins = apply(plan)
        prog += remap([x for x in ins if x], src if src is not None else ACC, dst)
        held[dst] = t
        if dst in order: order.remove(dst)
        order.append(dst); left.remove(t)
    return prog
def solve(p, configs=((16, 28), (20, 24), (24, 20), (28, 16), (32, 12)), **kw):
    kw.setdefault('use_gaps', False); kw.setdefault('use_factors', False)
    best = None
    if p.get('family') == 'tiny' or max(p['targets']) <= 64:
        best = V2.solve(p)
    if max(p['targets']).bit_length() < 42:          # tick 3: small-number (multiplicative-like) puzzles also try lighter setups
        configs = tuple(configs) + ((12, 20), (16, 16), (20, 12), (12, 26), (16, 22), (20, 18), (24, 14))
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
