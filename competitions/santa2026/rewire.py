"""Local search on finished programs (value-DAG rewiring). Each instruction makes one value; targets must appear once.
Move: give a value a different one-instruction derivation from values the program already makes, so that intermediates only
the old derivation used drop out. Rebuild order + registers, verify with the scorer, keep only strictly shorter valid programs."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from scorer import run
def simulate(p, prog):
    R = list(p['start']) + [None]*(p['regs'] - len(p['start'])); vals = []
    for op, a, b, d in prog:
        x, y = R[a], R[b]; v = x + y if op == '+' else x - y if op == '-' else x*y if op == '*' else x // y
        R[d] = v; vals.append((v, op, x, y))
    return vals
def to_dag(p, prog):
    start = set(p['start']); der = {}; order = {}
    for n, (v, op, x, y) in enumerate(simulate(p, prog)):
        if v in start or v in der: continue
        der[v] = (op, x, y); order[v] = n
    return der, order
def needed(der, start, targets):
    need = set(); stack = [t for t in targets if t not in start]
    while stack:
        v = stack.pop()
        if v in need or v in start: continue
        need.add(v); op, x, y = der[v]; stack += [x, y]
    return need
def ancestors(der, start, v, memo):
    if v in memo: return memo[v]
    s = set(); stack = [v]
    while stack:
        u = stack.pop()
        if u in start or u in s: continue
        s.add(u); op, x, y = der[u]; stack += [x, y]
    memo[v] = s; return s
def emit(p, der, need, order):
    """topological order by original position; registers by liveness; None if over 48 registers."""
    start = list(p['start']); regs = p['regs']; L = p['limit']
    nodes = sorted(need, key=lambda v: order.get(v, 10**9))
    pos = {}; done = set(start); seq = []
    pending = list(nodes)
    while pending:
        moved = False
        for v in list(pending):
            op, x, y = der[v]
            if x in done and y in done: seq.append(v); done.add(v); pending.remove(v); moved = True; break
        if not moved: return None
    last_use = {}
    for i, v in enumerate(seq):
        op, x, y = der[v]; last_use[x] = i; last_use[y] = i
    reg_of = {}; R = [None]*regs
    for k, v in enumerate(start): R[k] = v; reg_of.setdefault(v, k)
    prog = []
    for i, v in enumerate(seq):
        op, x, y = der[v]; a, b = reg_of[x], reg_of[y]
        free = [r for r in range(regs) if R[r] is None or (last_use.get(R[r], -1) < i and reg_of.get(R[r]) == r and R[r] not in (x, y))]
        if not free: return None
        d = free[0]
        if R[d] is not None and reg_of.get(R[d]) == d: del reg_of[R[d]]
        R[d] = v; reg_of[v] = d; prog.append([op, a, b, d])
    return prog
def improve(p, prog, rounds=3):
    start = set(p['start']); T = p['targets']; L = p['limit']
    der, order = to_dag(p, prog); best = list(prog)
    for _ in range(rounds):
        need = needed(der, start, T); pool = sorted(need | start)
        alt = {}
        S = set(need)
        for i, x in enumerate(pool):
            for y in pool:
                for op, v in (('+', x + y), ('-', x - y), ('*', x*y), ('/', x // y if y > 1 and x % y == 0 else 0)):
                    if v in S and v <= L and (op != '+' or x <= y) and (op != '*' or x <= y): alt.setdefault(v, []).append((op, x, y))
        changed = False; memo = {}
        cur = len(need)
        for v in sorted(need, key=lambda v: -len(ancestors(der, start, v, memo))):
            if v not in der: continue
            for op, x, y in alt.get(v, []):
                if (op, x, y) == der[v]: continue
                memo2 = {}
                if v in ancestors(der, start, x, memo2) or v in ancestors(der, start, y, memo2): continue
                old = der[v]; der[v] = (op, x, y)
                n2 = len(needed(der, start, T))
                if n2 < cur:
                    prog2 = emit(p, der, needed(der, start, T), order)
                    if prog2 is not None:
                        ok, n, why = run(p, prog2)
                        if ok and n < len(best): best = prog2; cur = n2; changed = True; memo = {}; continue
                der[v] = old
        if not changed: break
    return best
if __name__ == '__main__':
    import csv, time
    from scorer import load_puzzles
    csv.field_size_limit(10**9)
    P = load_puzzles(sys.argv[1]); src = sys.argv[2]; out = sys.argv[3]; ids = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    rows = list(csv.DictReader(open(src))); tot0 = tot1 = 0; t0 = time.time()
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for r in rows:
            prog = json.loads(r['program'])
            if ids is None or r['id'] in ids:
                q = improve(P[r['id']], prog)
                ok, n, _ = run(P[r['id']], q); assert ok
            else: q = prog
            tot0 += len(prog); tot1 += len(q); w.writerow([r['id'], json.dumps(q, separators=(',', ':'))])
    print('before %d after %d saved %d (%.0fs)' % (tot0, tot1, tot0 - tot1, time.time() - t0))
