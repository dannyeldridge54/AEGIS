"""Wheel engine for Santa 2026: continuous pulsing local search with compass steering, catalogue and token memory.
- Wheel: turns over the puzzles forever (or until --minutes); each visit = one pulse of `steps` moves.
- Pulse: phases alternate COOL (accept shorter or equal) and WARM (also accept +1 with prob exp(-1/T)) — turning back and forth.
- Compass: three move directions V1 (plain rebuild M1/M2), V2 (relation lens M3: v = (a*p + e)/q), V3 (factor lens M4: v = s*r);
  choice by UCB on per-(puzzle type, direction) stats loaded from the token memory, so it leans to what pays but keeps exploring.
- Tokens: each tried move gets a shape token (move:ops, e.g. M3:*+/); stats per (ptype, token) persist in tokens.json (memory).
- Catalogue: every attempt row in SQLite (attempts) — puzzle, compass markers, phase, direction, token, k, length change, accepted.
- Patterns: every `report_every` turns, PATTERNS.md is rewritten from the catalogue.
- Safety: best program per puzzle kept separately; replaced only by a valid, strictly shorter program; best.csv checkpointed."""
import sys, os, json, csv, math, random, sqlite3, time, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'src')); sys.path.insert(0, HERE)
from scorer import run, load_puzzles
from polish import dce
from swap import snapshots, alternatives, alternatives2
from lens_lns import m3, val
csv.field_size_limit(10**9)
def m4(R, v, L, d):
    """factor lens: v = s * r with s a divisor of v held in a register and r made in one instruction from the snapshot."""
    pos = {}
    for r, x in enumerate(R):
        if x is not None: pos.setdefault(x, r)
    out = []
    for s, rs in pos.items():
        if s < 2 or v % s: continue
        r = v // s
        if r in pos: continue
        for alt in alternatives(R, r, L):
            if rs != d: out.append([alt + [d], ['*', d, rs, d]])
    return out
def shape(seq): return ''.join(s[0] for s in seq)
class Memory:
    def __init__(self, path):
        self.path = path
        try: self.t = json.load(open(path))
        except Exception: self.t = {}
    def key(self, ptype, tok): return ptype + '|' + tok
    def add(self, ptype, tok, delta, acc):
        e = self.t.setdefault(self.key(ptype, tok), dict(tries=0, better=0, sideways=0, worse_acc=0, gain=0))
        e['tries'] += 1
        if acc and delta < 0: e['better'] += 1; e['gain'] += -delta
        elif acc and delta == 0: e['sideways'] += 1
        elif acc: e['worse_acc'] += 1
    def dir_score(self, ptype, direction, total):
        tr = be = si = 0
        for k, e in self.t.items():
            p, tok = k.split('|', 1)
            if p == ptype and tok.startswith(direction + ':'): tr += e['tries']; be += e['better']; si += e['sideways']
        if tr == 0: return 1e9
        return (be + 0.02*si) / tr + math.sqrt(2*math.log(max(total, 2)) / tr)
    def save(self): json.dump(self.t, open(self.path + '.tmp', 'w')); os.replace(self.path + '.tmp', self.path)
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--puzzles', default=os.path.join(HERE, '..', 'data/puzzles.csv'))
    ap.add_argument('--start', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--db', default=os.path.join(HERE, 'catalogue.sqlite')); ap.add_argument('--memory', default=os.path.join(HERE, 'tokens.json'))
    ap.add_argument('--minutes', type=float, default=60); ap.add_argument('--steps', type=int, default=60)
    ap.add_argument('--shard', default='0/1'); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--report_every', type=int, default=200)
    a = ap.parse_args(); random.seed(a.seed)
    P = load_puzzles(a.puzzles); rows = list(csv.DictReader(open(a.start)))
    si, sn = (int(x) for x in a.shard.split('/'))
    M = {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(HERE, '..', 'map_scored.jsonl'))}
    G = json.load(open(os.path.join(HERE, '..', 'compass_groups.json')))['groups']; grp = {i: g for g, ids in G.items() for i in ids}
    best = {r['id']: json.loads(r['program']) for r in rows}; cur = {k: list(v) for k, v in best.items()}
    mine = [r['id'] for n, r in enumerate(rows) if n % sn == si and len(best[r['id']]) > 3]
    db = sqlite3.connect(a.db)
    db.execute("""create table if not exists wheel(run text, shard text, turn integer, puzzle text, ptype text, compass text, phase text, direction text,
        token text, k integer, value_bits real, n_cur integer, delta integer, accepted integer, new_best integer, ts real)""")
    db.execute("create index if not exists ix_w1 on wheel(direction, accepted)"); db.execute("create index if not exists ix_w2 on wheel(puzzle)")
    mem = Memory(a.memory); run_id = time.strftime('%Y%m%d-%H%M%S'); buf = []; t_end = time.time() + 60*a.minutes; turn = 0; total = 0
    start_total = sum(len(best[i]) for i in best)
    while time.time() < t_end:
        for pid in mine:
            if time.time() >= t_end: break
            turn += 1; p = P[pid]; L = p['limit']; ptype = M[pid]['type']; comp = grp.get(pid, 'tiny')
            phase = 'COOL' if turn % 2 else 'WARM'; T = 0.0 if phase == 'COOL' else 0.6
            prog = cur[pid]
            for _ in range(a.steps):
                total += 1
                d_name = max(('V1', 'V2', 'V3'), key=lambda dn: mem.dir_score(ptype, dn, total) + random.random()*1e-3)
                snaps = snapshots(p, prog); k = random.randrange(len(prog)); op, ra, rb, rd = prog[k]; R = snaps[k]; v = val(R, op, ra, rb)
                if d_name == 'V1':
                    c1 = [('M1', [x + [rd]]) for x in alternatives(R, v, L) if not (x[0] == op and x[1:] in ([ra, rb], [rb, ra]))]
                    c2 = [('M2', list(fs)) for fs in alternatives2(R, v, L, rd)] if random.random() < 0.5 else []
                    cands = c1 + c2
                elif d_name == 'V2': cands = [('M3', s) for s in m3(R, v, L, rd) if not (len(s) == 1 and s[0][0] == op and s[0][1:3] in ([ra, rb], [rb, ra]))]
                else: cands = [('M4', s) for s in m4(R, v, L, rd)]
                if not cands:
                    mem.add(ptype, d_name + ':none', 0, False); continue
                mv, seq = random.choice(cands); tok = d_name + ':' + mv + ':' + shape(seq)
                cand = dce(p, prog[:k] + seq + prog[k + 1:]); delta = len(cand) - len(prog)
                acc = False
                if delta <= 0 or (T > 0 and delta == 1 and random.random() < math.exp(-1/T)):
                    acc = run(p, cand)[0]
                newb = 0
                if acc:
                    prog = cand
                    if len(prog) < len(best[pid]): best[pid] = list(prog); newb = 1
                mem.add(ptype, tok, delta, acc)
                buf.append((run_id, a.shard, turn, pid, ptype, comp, phase, d_name, tok, k, math.log2(max(v, 1)), len(prog), delta, int(acc), newb, time.time()))
            if len(prog) > len(best[pid]) + 3: prog = list(best[pid])      # do not drift too far uphill
            cur[pid] = prog
            if turn % 20 == 0:
                db.executemany("insert into wheel values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", buf); db.commit(); buf = []; mem.save()
                with open(a.out + '.tmp', 'w', newline='') as f:
                    w = csv.writer(f); w.writerow(['id', 'program'])
                    for r in rows: w.writerow([r['id'], json.dumps(best[r['id']], separators=(',', ':'))])
                os.replace(a.out + '.tmp', a.out)
                now = sum(len(best[i]) for i in best); print('turn', turn, 'total', now, 'saved', start_total - now, flush=True)
            if turn % a.report_every == 0: report(db, a)
    db.executemany("insert into wheel values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", buf); db.commit(); mem.save()
    with open(a.out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for r in rows: w.writerow([r['id'], json.dumps(best[r['id']], separators=(',', ':'))])
    report(db, a); now = sum(len(best[i]) for i in best); print('FINAL total', now, 'saved', start_total - now)
def report(db, a):
    q = lambda s: db.execute(s).fetchall()
    L = ['# Wheel patterns (auto-written)', '', 'better = accepted move that shortened the CURRENT program (can be recovery after a warm step); new bests = below the best ever.', '', '## By direction', '| direction | tries | accepted | sideways | better | worse kept |', '|---|---|---|---|---|---|']
    for r in q("select direction, count(*), sum(accepted), sum(accepted and delta=0), sum(delta<0 and accepted), sum(delta>0 and accepted) from wheel group by direction"): L.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    L += ['', '## By puzzle type x direction (better / tries)', '| type | direction | tries | better | sideways |', '|---|---|---|---|---|']
    for r in q("select ptype, direction, count(*), sum(delta<0 and accepted), sum(accepted and delta=0) from wheel group by ptype, direction order by ptype"): L.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    L += ['', '## Top tokens by gains', '| token | tries | better | sideways |', '|---|---|---|---|']
    for r in q("select token, count(*), sum(delta<0 and accepted), sum(accepted and delta=0) from wheel group by token order by 3 desc, 4 desc limit 15"): L.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    L += ['', '## New bests by compass state', '| compass | new bests |', '|---|---|']
    for r in q("select compass, sum(new_best) from wheel group by compass"): L.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    open(os.path.join(HERE, 'PATTERNS.md'), 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__': main()
