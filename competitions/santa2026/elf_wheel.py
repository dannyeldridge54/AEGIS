"""Elf wheel: the public C++ reverse-beam rebuilder (elf_pair, Apache-2.0) driven as a Potter's Wheel.
Dials: width, attempts, step (cut spacing), pairs (joint target pairs), groups (helper-group rebuilds).
Compass: V1 widen beam, V2 dense cuts + pairs, V3 helper groups; direction chosen by UCB on gains-per-second.
Every result is re-verified with the exact scorer; the best file only changes on a valid, strictly shorter program.
Catalogue: catalogue.jsonl (puzzle, dials, before, after, seconds). Memory: tokens.json."""
import sys, os, json, csv, time, random, math, subprocess, argparse, shutil
from concurrent.futures import ProcessPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'src'))
from scorer import load_puzzles, run
csv.field_size_limit(10**9)
BIN = os.path.join(HERE, 'elf_pair.exe' if os.name == 'nt' else 'elf_pair')
COMPASS = {  # direction -> list of dial sets, ordered centre-out
  'V1': [dict(width=w, attempts=a, step=0, pairs=0, groups=0) for w, a in ((8, 8), (16, 12), (32, 16), (64, 24), (128, 32))],
  'V2': [dict(width=w, attempts=8, step=s, pairs=p, groups=0) for w, s, p in ((8, 3, 20), (16, 2, 40), (32, 1, 80), (64, 1, 160))],
  'V3': [dict(width=w, attempts=8, step=s, pairs=0, groups=g) for w, s, g in ((8, 3, 40), (16, 2, 80), (32, 2, 200), (64, 1, 400))],
}
def enc(p, prog):
    s = f"{len(p['start'])} {len(p['targets'])} {p['limit']} {len(prog)}\n" + ' '.join(map(str, p['start'])) + '\n' + ' '.join(map(str, p['targets'])) + '\n'
    return s + '\n'.join(f'{o} {i} {j} {d}' for o, i, j, d in prog) + '\n'
def one(args):
    pid, p, prog, dial, timeout = args; t0 = time.time()
    try:
        r = subprocess.run([BIN, str(dial['width']), str(dial['attempts']), str(dial['step']), str(dial['pairs']), str(dial['groups'])],
                           input=enc(p, prog), capture_output=True, text=True, timeout=timeout)
        tok = r.stdout.split(); n = int(tok[0]); new = [[tok[1+4*k], int(tok[2+4*k]), int(tok[3+4*k]), int(tok[4+4*k])] for k in range(n)]
    except Exception as e:
        return pid, None, time.time() - t0, str(e)[:80]
    ok, m, _ = run(p, new)
    return pid, (new if ok and m < len(prog) else None), time.time() - t0, 'ok' if ok else 'invalid'
def load_best(path):
    return {r['id']: json.loads(r['program']) for r in csv.DictReader(open(path))}
def save_best(path, P, best):
    tmp = path + '.tmp'
    with open(tmp, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for i in P: w.writerow([i, json.dumps(best[i], separators=(',', ':'))])
    os.replace(tmp, path)
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--puzzles', default=os.path.join(HERE, 'data', 'puzzles.csv'))
    ap.add_argument('--start', required=True); ap.add_argument('--out', default=os.path.join(HERE, 'out', 'best_elf.csv'))
    ap.add_argument('--minutes', type=float, default=60); ap.add_argument('--workers', type=int, default=max(1, (os.cpu_count() or 2) - 2))
    ap.add_argument('--timeout', type=float, default=120); ap.add_argument('--dropbox', default='')
    a = ap.parse_args(); os.makedirs(os.path.dirname(a.out), exist_ok=True)
    P = load_puzzles(a.puzzles); best = load_best(a.out if os.path.exists(a.out) else a.start)
    tot0 = sum(len(best[i]) for i in P); print('start total', tot0, 'workers', a.workers, flush=True)
    memp = os.path.join(os.path.dirname(a.out), 'tokens.json'); cat = open(os.path.join(os.path.dirname(a.out), 'catalogue.jsonl'), 'a')
    mem = json.load(open(memp)) if os.path.exists(memp) else {}
    level = {pid: {d: 0 for d in COMPASS} for pid in P}   # how far out each puzzle's dial has been turned per direction
    for pid, lv in mem.get('level', {}).items(): level[pid] = lv
    stats = mem.get('stats', {d: [0, 0.0, 0] for d in COMPASS})  # tries, seconds, gains
    def pick(pid):
        T = sum(s[0] for s in stats.values()) + 1
        open_d = [d for d in COMPASS if level[pid][d] < len(COMPASS[d])]
        if not open_d: return None
        return max(open_d, key=lambda d: (stats[d][2] + 1) / (stats[d][1] + 60) * 1000 + math.sqrt(2 * math.log(T) / (stats[d][0] + 1)))
    t_end = time.time() + 60 * a.minutes; order = list(P); random.shuffle(order); qi = 0
    with ProcessPoolExecutor(a.workers) as ex:
        fut = {}
        def submit():
            nonlocal qi
            for _ in range(len(P)):
                pid = order[qi % len(order)]; qi += 1; d = pick(pid)
                if d is None: continue
                dial = COMPASS[d][level[pid][d]]; f = ex.submit(one, (pid, P[pid], best[pid], dial, a.timeout)); fut[f] = (pid, d, dial); return True
            return False
        for _ in range(a.workers * 2): submit()
        while fut and time.time() < t_end:
            for f in as_completed(list(fut)):
                pid, d, dial = fut.pop(f); _, new, sec, why = f.result()
                before = len(best[pid]); gain = 0
                if new is not None and len(new) < len(best[pid]): gain = before - len(new); best[pid] = new; save_best(a.out, P, best)
                else: level[pid][d] += 1        # no gain: turn this direction's dial one notch outward
                stats[d][0] += 1; stats[d][1] += sec; stats[d][2] += gain
                cat.write(json.dumps(dict(pid=pid, dir=d, dial=dial, before=before, after=before - gain, sec=round(sec, 2), note=why)) + '\n'); cat.flush()
                if gain:
                    tot = sum(len(best[i]) for i in P); print(f'GAIN {pid} {d} {dial} -{gain} total {tot}', flush=True)
                    if a.dropbox: shutil.copy(a.out, os.path.join(a.dropbox, f'santa2026_elf_best_{tot}.csv'))
                if time.time() < t_end: submit()
                break
            json.dump(dict(level=level, stats=stats), open(memp, 'w'))
    tot = sum(len(best[i]) for i in P); print('end total', tot, 'saved', tot0 - tot, 'stats', stats, flush=True)
if __name__ == '__main__': main()
