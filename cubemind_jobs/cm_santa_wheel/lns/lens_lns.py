"""Lens-guided local search on finished programs + catalogue (like the UFE engine runs).
Moves at each instruction k that makes value v (registers as they stand before k; v rewritten into the same register d; dead code removed):
  M1 swap     v = x op y from the snapshot                                  (1 instruction)       lens vector: none (baseline)
  M2 rebuild  v = (x op y) op z                                              (2 instructions)      lens vector: none (baseline)
  M3 relation v = (a*p + e)/q, a any snapshot value, (p, q, e) from the continued fraction of v/a, p, q, |e| held in registers
                                                                             (1-3 instructions)    lens vector V2 (relation geometry)
  M4 smooth   v = s * r with s the 1000-smooth part of v or a divisor in the snapshot, r built by M1 (2 instructions)  lens vector V3 (factor)
Every attempt is catalogued in SQLite (attempts table) with the puzzle's compass markers; accepted programs must be valid and strictly shorter."""
import sys, os, json, sqlite3, time, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src')); sys.path.insert(0, os.path.dirname(__file__))
from scorer import run
from polish import dce
from swap import snapshots, alternatives, alternatives2
def val(R, op, a, b):
    x, y = R[a], R[b]; return x + y if op == '+' else x - y if op == '-' else x*y if op == '*' else x // y
def rels(v, a, qmax=4096):
    x, y = v, a; h0, h1, k0, k1 = 0, 1, 1, 0; out = []
    while y:
        c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
        if k1 > qmax: break
        out.append((h1, k1, v*k1 - a*h1))       # v*q = a*p + e
    return out
def m3(R, v, L, d):
    pos = {}
    for r, x in enumerate(R):
        if x is not None: pos.setdefault(x, r)
    out = []
    for a, ra in pos.items():
        if a < 16 or a == v: continue
        for p, q, e in rels(v, a):
            if p < 1 or a*p > L or a*p + e <= 0 or a*p + e > L: continue
            if (p != 1 and p not in pos) or (q != 1 and q not in pos) or (e != 0 and abs(e) not in pos): continue
            seq = []; cur = None
            if p != 1: seq.append(['*', ra, pos[p], d]); cur = d
            if e != 0:
                src = cur if cur is not None else ra
                seq.append(['+' if e > 0 else '-', src, pos[abs(e)], d]); cur = d
            if q != 1:
                src = cur if cur is not None else ra
                seq.append(['/', src, pos[q], d]); cur = d
            if not seq or (len(seq) > 1 and any(s[2] == d for s in seq[1:])): continue
            out.append(seq)
    return out
class Catalogue:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("""create table if not exists attempts(run text, puzzle text, ptype text, compass text, v1 text, v2 text, v3 text,
            move text, lens_vector text, k integer, value_bits real, n_before integer, n_after integer, accepted integer, ts real)""")
        self.db.execute("create index if not exists ix_move on attempts(move, accepted)"); self.db.execute("create index if not exists ix_p on attempts(puzzle)")
        self.buf = []
    def add(self, *row): self.buf.append(row + (time.time(),))
    def flush(self):
        if self.buf: self.db.executemany("insert into attempts values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", self.buf); self.db.commit(); self.buf = []
VEC = {'M1': '-', 'M2': '-', 'M3': 'V2', 'M4': 'V3'}
def improve(p, prog, cat, meta, run_id, passes=30, max_attempts=4000):
    best = list(prog); L = p['limit']; attempts = 0
    for _ in range(passes):
        snaps = snapshots(p, best); gained = False
        for k in range(len(best) - 1, -1, -1):
            op, a, b, d = best[k]; R = snaps[k]; v = val(R, op, a, b)
            moves = [('M3', s) for s in m3(R, v, L, d)] + [('M1', [x + [d]]) for x in alternatives(R, v, L) if not (x[0] == op and x[1:] in ([a, b], [b, a]))] \
                    + [('M2', list(fs)) for fs in alternatives2(R, v, L, d)]
            for name, seq in moves:
                attempts += 1
                cand = dce(p, best[:k] + seq + best[k + 1:])
                acc = len(cand) < len(best) and run(p, cand)[0]
                if acc or name == 'M3':
                    cat.add(run_id, meta['id'], meta['type'], meta['compass'], meta['v1'], meta['v2'], meta['v3'], name, VEC[name], k,
                            math.log2(max(v, 1)), len(best), len(cand), int(acc))
                if acc: best = cand; gained = True; break
                if attempts >= max_attempts: return best
            if gained: break
        if not gained: break
    return best
if __name__ == '__main__':
    import csv
    from scorer import load_puzzles
    csv.field_size_limit(10**9)
    P = load_puzzles(sys.argv[1]); src, out, dbp = sys.argv[2], sys.argv[3], sys.argv[4]
    lo, hi = (int(x) for x in sys.argv[5].split(':')) if len(sys.argv) > 5 else (0, 10**9)
    M = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(os.path.dirname(__file__), '..', 'map_scored.jsonl'))}
    G = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'compass_groups.json')))['groups']; grp = {i: g for g, ids in G.items() for i in ids}
    def v2(m): return 'shared' if m['hidden_x'] >= 3 or m['link_share'] >= 0.03 else 'mixed' if m['link_share'] >= 0.008 or m['hidden_x'] == 2 else 'independent'
    def v3(m): return 'multiplicative' if m['bits'] < 42 else 'shared' if (m['lpf_med'] or 1) < 0.57 else 'independent'
    cat = Catalogue(dbp); run_id = time.strftime('%Y%m%d-%H%M%S'); rows = list(csv.DictReader(open(src))); tot0 = tot1 = won = 0; t0 = time.time()
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for n, r in enumerate(rows):
            prog = json.loads(r['program']); m = M[r['id']]
            meta = dict(id=r['id'], type=m['type'], compass=grp.get(r['id'], 'tiny'), v1=m['type'], v2=v2(m), v3=v3(m))
            q = improve(P[r['id']], prog, cat, meta, run_id) if lo <= n < hi else prog
            assert run(P[r['id']], q)[0]
            won += len(q) < len(prog); tot0 += len(prog); tot1 += len(q); w.writerow([r['id'], json.dumps(q, separators=(',', ':'))])
            if n % 20 == 0: cat.flush(); print(n, 'saved so far', tot0 - tot1, 'improved', won, '%.0fs' % (time.time() - t0), flush=True)
    cat.flush(); print('before %d after %d saved %d improved %d (%.0fs)' % (tot0, tot1, tot0 - tot1, won, time.time() - t0))
