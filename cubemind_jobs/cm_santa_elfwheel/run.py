"""cm_santa_elfwheel — CubeMind job: the compiled reverse-beam rebuilder (elf_pair, Apache-2.0, from Asterios Panoras /
Nilanjan_Saha123) driven as a Potter's Wheel with compass dials, catalogue and token memory. Resumes from out/best_elf.csv.
Workers = CPU count - 2 (config max_workers > 0 caps it). Never submits to Kaggle. Prints one JSON line."""
import os, sys, json, csv, subprocess, time, hashlib, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, 'src')); from scorer import load_puzzles, run
csv.field_size_limit(10**9)
CFG = dict(minutes=600, max_workers=0, timeout=300, dropbox=os.path.join(os.path.expanduser('~'), 'Desktop', 'AEGIS_dropbox'))
try: CFG.update(json.load(open(os.path.join(HERE, 'config.json'))))
except Exception: pass
P = load_puzzles(os.path.join(HERE, 'data', 'puzzles.csv'))
best = os.path.join(OUT, 'best_elf.csv'); start = best if os.path.exists(best) else os.path.join(HERE, 'public', 'start_125288.csv')
def total(path):
    t = bad = 0
    for r in csv.DictReader(open(path)):
        ok, n, _ = run(P[r['id']], json.loads(r['program'])); t += n if ok else 0; bad += (not ok)
    return t, bad
t0, _ = total(start)
nw = max(1, (os.cpu_count() or 4) - 2); nw = min(nw, CFG['max_workers']) if CFG['max_workers'] else nw
lines0 = sum(1 for _ in open(os.path.join(OUT, 'catalogue.jsonl'))) if os.path.exists(os.path.join(OUT, 'catalogue.jsonl')) else 0
subprocess.run([sys.executable, os.path.join(HERE, 'elf_wheel.py'), '--start', start, '--out', best, '--minutes', str(CFG['minutes']),
                '--workers', str(nw), '--timeout', str(CFG['timeout']), '--dropbox', CFG['dropbox'] if os.path.isdir(CFG['dropbox']) else ''],
               stdout=open(os.path.join(OUT, 'elf_wheel.log'), 'a'), stderr=subprocess.STDOUT)
t1, bad = total(best) if os.path.exists(best) else (t0, 0)
rows = (sum(1 for _ in open(os.path.join(OUT, 'catalogue.jsonl'))) if os.path.exists(os.path.join(OUT, 'catalogue.jsonl')) else 0) - lines0
s = dict(run=time.strftime('%Y%m%d-%H%M%S'), workers=nw, start_total=t0, end_total=t1, saved=t0 - t1, invalid=bad, catalogue_rows=rows)
open(os.path.join(OUT, 'history.jsonl'), 'a').write(json.dumps(s) + '\n')
res = dict(c1_ok=int(bad == 0), c2_ok=int(t1 <= t0), c3_ok=int(rows > 0), category='search/santa-elfwheel', **s)
res['hash'] = hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12]; print(json.dumps(res))
