"""cm_santa_wheel — CubeMind job: run the Santa 2026 wheel engine continuously on this PC, resume from its own best, keep everything.
Workers = CPU count - 2 (max 12), each a shard of the 1,000 puzzles, for `minutes` (config.json, default 600).
Start file = out/best_wheel.csv if it exists, else public/santa_public_triwalk_125293.csv (public frontier, 125,293).
After the workers finish: net all shard bests (best per puzzle, every program re-verified), write out/best_wheel.csv, merge token memory
into out/tokens_merged.json, summarise the catalogues into out/summary.json, copy the best file to Desktop\\AEGIS_dropbox if it improved.
Never submits anything to Kaggle. Prints one JSON line."""
import os, sys, json, glob, shutil, sqlite3, subprocess, time, hashlib, csv
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, 'src'))
from scorer import load_puzzles, run
csv.field_size_limit(10**9)
CFG = dict(minutes=600, steps=60, max_workers=12, dropbox=os.path.join(os.path.expanduser('~'), 'Desktop', 'AEGIS_dropbox'))
try: CFG.update(json.load(open(os.path.join(HERE, 'config.json'))))
except Exception: pass
P = load_puzzles(os.path.join(HERE, 'data', 'puzzles.csv'))
best_path = os.path.join(OUT, 'best_wheel.csv'); start = best_path if os.path.exists(best_path) else os.path.join(HERE, 'public', 'santa_public_triwalk_125293.csv')
def total(path):
    t = 0; bad = 0
    for r in csv.DictReader(open(path)):
        ok, n, _ = run(P[r['id']], json.loads(r['program'])); t += n if ok else 0; bad += (not ok)
    return t, bad
t_start, bad0 = total(start)
nw = max(1, min(CFG['max_workers'], (os.cpu_count() or 4) - 2)); stamp = time.strftime('%Y%m%d-%H%M%S'); procs = []
for i in range(nw):
    cmd = [sys.executable, os.path.join(HERE, 'lns', 'wheel_engine.py'), '--start', start, '--out', os.path.join(OUT, f'shard{i}_{stamp}.csv'),
           '--db', os.path.join(OUT, f'catalogue_shard{i}.sqlite'), '--memory', os.path.join(OUT, f'tokens_shard{i}.json'),
           '--minutes', str(CFG['minutes']), '--steps', str(CFG['steps']), '--shard', f'{i}/{nw}', '--seed', str(int(time.time()) % 100000 + i)]
    procs.append(subprocess.Popen(cmd, stdout=open(os.path.join(OUT, f'wheel_shard{i}.log'), 'a'), stderr=subprocess.STDOUT))
for p in procs: p.wait()
best = {r['id']: json.loads(r['program']) for r in csv.DictReader(open(start))}
for f in glob.glob(os.path.join(OUT, f'shard*_{stamp}.csv')):
    for r in csv.DictReader(open(f)):
        prog = json.loads(r['program']); ok, n, _ = run(P[r['id']], prog)
        if ok and n < len(best[r['id']]): best[r['id']] = prog
with open(best_path + '.tmp', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['id', 'program'])
    for i in P: w.writerow([i, json.dumps(best[i], separators=(',', ':'))])
os.replace(best_path + '.tmp', best_path)
t_end, bad = total(best_path)
merged = {}
for f in glob.glob(os.path.join(OUT, 'tokens_shard*.json')):
    for k, e in json.load(open(f)).items():
        m = merged.setdefault(k, dict(tries=0, better=0, sideways=0, worse_acc=0, gain=0))
        for x in m: m[x] += e.get(x, 0)
json.dump(merged, open(os.path.join(OUT, 'tokens_merged.json'), 'w'), indent=0)
by_dir = {}; new_bests = 0; rows = 0
for f in glob.glob(os.path.join(OUT, 'catalogue_shard*.sqlite')):
    db = sqlite3.connect(f)
    try:
        for d, n, acc, nb in db.execute('select direction, count(*), sum(accepted), sum(new_best) from wheel group by direction'):
            e = by_dir.setdefault(d, [0, 0, 0]); e[0] += n; e[1] += acc or 0; e[2] += nb or 0; rows += n; new_bests += nb or 0
    except sqlite3.OperationalError: pass
summary = dict(run=stamp, workers=nw, minutes=CFG['minutes'], start_total=t_start, end_total=t_end, saved=t_start - t_end, invalid=bad,
               catalogue_rows=rows, new_bests=new_bests, by_direction=by_dir)
json.dump(summary, open(os.path.join(OUT, 'summary.json'), 'w'), indent=1)
open(os.path.join(OUT, 'history.jsonl'), 'a').write(json.dumps(summary) + '\n')
if t_end < t_start and bad == 0 and os.path.isdir(CFG['dropbox']):
    shutil.copy(best_path, os.path.join(CFG['dropbox'], f'santa2026_wheel_best_{t_end}.csv'))
res = dict(c1_ok=int(bad == 0), c2_ok=int(t_end <= t_start), c3_ok=int(rows > 0), start_total=t_start, end_total=t_end, saved=t_start - t_end,
           workers=nw, catalogue_rows=rows, category='search/santa-wheel')
res['hash'] = hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12]
print(json.dumps(res))
