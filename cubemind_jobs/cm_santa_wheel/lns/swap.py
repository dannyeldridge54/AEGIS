"""In-place local search on finished programs: replace instruction k by another instruction that makes the SAME value from the
registers as they stand just before k, then remove dead code (polish.dce). Registers and order are untouched, so the edit is valid by
construction; every kept program is still re-verified by the scorer and must be strictly shorter."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from scorer import run
from polish import dce
def snapshots(p, prog):
    R = list(p['start']) + [None]*(p['regs'] - len(p['start'])); snaps = []
    for op, a, b, d in prog:
        snaps.append(list(R)); x, y = R[a], R[b]
        R[d] = x + y if op == '+' else x - y if op == '-' else x*y if op == '*' else x // y
    return snaps
def alternatives(R, v, L):
    pos = {}
    for r, x in enumerate(R):
        if x is not None: pos.setdefault(x, r)
    out = []
    for x, i in pos.items():
        for op, y in (('+', v - x), ('-', x - v), ('*', v // x if x > 1 and v % x == 0 else None), ('/', x // v if v > 0 and x % v == 0 else None), ('-r', v + x), ('/r', v * x if v * x <= L else None)):
            if y is None or y <= 0 or y not in pos: continue
            j = pos[y]
            if op == '-r': out.append(['-', j, i])          # v = y - x
            elif op == '/r': out.append(['/', j, i])        # v = y / x
            elif op == '/': out.append(['/', i, j])
            else: out.append([op, i, j])
    return out
def improve(p, prog, passes=4):
    best = list(prog); L = p['limit']
    for _ in range(passes):
        snaps = snapshots(p, best); gained = False
        for k in range(len(best) - 1, -1, -1):
            op, a, b, d = best[k]; R = snaps[k]
            x, y = R[a], R[b]; v = x + y if op == '+' else x - y if op == '-' else x*y if op == '*' else x // y
            for alt in alternatives(R, v, L):
                if alt[0] == op and alt[1:] in ([a, b], [b, a]): continue
                cand = best[:k] + [alt + [d]] + best[k + 1:]
                cand = dce(p, cand)
                if len(cand) < len(best):
                    ok, n, _ = run(p, cand)
                    if ok: best = cand; gained = True; break
            if gained: break
        if not gained: break
    return best
if __name__ == '__main__':
    import csv, time
    from scorer import load_puzzles
    csv.field_size_limit(10**9)
    P = load_puzzles(sys.argv[1]); rows = list(csv.DictReader(open(sys.argv[2]))); lim = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    tot0 = tot1 = 0; t0 = time.time(); won = 0
    with open(sys.argv[3], 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for n, r in enumerate(rows):
            prog = json.loads(r['program'])
            q = improve(P[r['id']], prog, passes=50) if n < lim else prog
            ok, m, _ = run(P[r['id']], q); assert ok
            won += len(q) < len(prog); tot0 += len(prog); tot1 += len(q); w.writerow([r['id'], json.dumps(q, separators=(',', ':'))])
    print('before %d after %d saved %d, puzzles improved %d (%.0fs)' % (tot0, tot1, tot0 - tot1, won, time.time() - t0))
def alternatives2(R, v, L, d):
    """two-instruction rebuilds of v: u = x op y written into d, then v = u op z (or z op u) written into d; z must not live in d."""
    pos = {}
    for r, x in enumerate(R):
        if x is not None: pos.setdefault(x, r)
    U = {}
    for x, i in pos.items():
        for y, j in pos.items():
            for op, u in (('+', x + y), ('-', x - y), ('*', x*y), ('/', x // y if y > 1 and x % y == 0 else 0)):
                if 0 < u <= L and u not in U and u not in pos: U[u] = [op, i, j]
    out = []
    for z, k in pos.items():
        if k == d: continue
        for need, op2, rev in ((v - z, '+', 0), (v + z, '-', 0), (z - v, '-', 1), (v // z if z > 1 and v % z == 0 else 0, '*', 0),
                               (v * z if v * z <= L else 0, '/', 0), (z // v if v > 1 and z % v == 0 else 0, '/', 1)):
            if need > 0 and need in U:
                first = U[need] + [d]
                second = [op2, k, d, d] if rev else [op2, d, k, d]
                out.append([first, second])
    return out
def improve2(p, prog, passes=50):
    best = list(prog); L = p['limit']
    for _ in range(passes):
        snaps = snapshots(p, best); gained = False
        for k in range(len(best) - 1, -1, -1):
            op, a, b, d = best[k]; R = snaps[k]
            x, y = R[a], R[b]; v = x + y if op == '+' else x - y if op == '-' else x*y if op == '*' else x // y
            for alt in alternatives(R, v, L):
                cand = dce(p, best[:k] + [alt + [d]] + best[k + 1:])
                if len(cand) < len(best) and run(p, cand)[0]: best = cand; gained = True; break
            if gained: break
            for f, s in alternatives2(R, v, L, d):
                cand = dce(p, best[:k] + [f, s] + best[k + 1:])
                if len(cand) < len(best) and run(p, cand)[0]: best = cand; gained = True; break
            if gained: break
        if not gained: break
    return best
