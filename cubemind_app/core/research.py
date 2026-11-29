"""Research jobs: locked tests that CubeMind runs by itself on this PC and files with a verdict.

A job is a folder inside <data>/research/inbox/<name>/ holding:
  job.json   {"name", "script": "run.py", "lock": "PREREG.md", "lock_sha256": "...", "timeout_min": 120,
              "pass": [{"key": "miss_pct", "op": "abs<=", "value": 1.0}, ...]}        every rule must hold for PASS
  PREREG.md  the lock, written BEFORE the job was queued (its sha-256 must match job.json, or the job is refused)
  run.py     prints ONE line of JSON as its last line of output: the result
Rules (the effectiveness checklist, in code):
  - the lock is checked first; a changed lock means REFUSED, nothing runs
  - one run only; a job is never rerun unless a DEVIATIONS.md is added to its folder AND "rerun" in job.json is raised by one
  - the pass rule is fixed in job.json before the run; nothing in the result can change it
  - every outcome (PASS, FAIL, VOID for a crash or timeout, REFUSED) is filed in the store and stamped in the ledger
Only scripts inside the job's own folder run, with Python's isolated mode, at low priority."""
import hashlib, json, os, subprocess, sys, threading, time
from pathlib import Path

OPS = {'<=': lambda a, b: a <= b, '>=': lambda a, b: a >= b, '<': lambda a, b: a < b, '>': lambda a, b: a > b,
       '==': lambda a, b: a == b, 'abs<=': lambda a, b: abs(a) <= b, 'abs<': lambda a, b: abs(a) < b}

def _sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def _get(d, key):
    for part in key.split('.'): d = d[part]
    return d

def judge(result, rules):
    """Every rule must hold. A missing key or a non-number fails that rule (never skipped)."""
    out = []
    for r in rules:
        try: v = _get(result, r['key']); ok = bool(OPS[r['op']](float(v), float(r['value'])))
        except Exception: v, ok = None, False
        out.append({'key': r['key'], 'op': r['op'], 'value': r['value'], 'got': v, 'ok': ok})
    return ('PASS' if out and all(x['ok'] for x in out) else 'FAIL'), out

def run_job(folder, store, ledger=None, python=sys.executable):
    folder = Path(folder); job = json.loads((folder / 'job.json').read_text(encoding='utf-8'))
    name, attempt = job.get('name', folder.name), int(job.get('rerun', 0))
    done = store.research_attempts(name)
    if done > attempt: return None                                     # already run at this attempt: never rerun to chase a result
    if attempt > 0 and not (folder / 'DEVIATIONS.md').exists():
        return _file(store, ledger, name, attempt, 'REFUSED', 'a rerun needs DEVIATIONS.md written first', None, [], job)
    lock = folder / job.get('lock', 'PREREG.md')
    if not lock.exists() or _sha(lock) != job.get('lock_sha256'):
        return _file(store, ledger, name, attempt, 'REFUSED', 'lock missing or changed since the job was queued', None, [], job)
    script = (folder / job.get('script', 'run.py')).resolve()
    if folder.resolve() not in script.parents: return _file(store, ledger, name, attempt, 'REFUSED', 'script outside the job folder', None, [], job)
    flags = 0x00004000 if os.name == 'nt' else 0                        # BELOW_NORMAL_PRIORITY_CLASS on Windows
    try:
        p = subprocess.run([python, '-I', str(script)], cwd=str(folder), capture_output=True, text=True,
                           timeout=60 * float(job.get('timeout_min', 120)), creationflags=flags)
        (folder / f'output_{attempt}.log').write_text(p.stdout[-200000:] + '\n--- stderr ---\n' + p.stderr[-50000:], encoding='utf-8')
        if p.returncode != 0: return _file(store, ledger, name, attempt, 'VOID', f'script exit code {p.returncode}', None, [], job)
        result = json.loads([l for l in p.stdout.strip().splitlines() if l.strip()][-1])
    except subprocess.TimeoutExpired:
        return _file(store, ledger, name, attempt, 'VOID', 'time limit reached', None, [], job)
    except Exception as e:
        return _file(store, ledger, name, attempt, 'VOID', 'no JSON result line: ' + str(e)[:150], None, [], job)
    verdict, checks = judge(result, job.get('pass', []))
    return _file(store, ledger, name, attempt, verdict, '', result, checks, job)

def _file(store, ledger, name, attempt, verdict, why, result, checks, job):
    rid = store.add_research(name, attempt, verdict, why, result, checks)
    if ledger is not None:
        try: ledger.stamp('research', inputs={'job': job}, outputs={'verdict': verdict, 'why': why, 'result': result, 'checks': checks},
                          tags={'job': name, 'verdict': verdict, 'producer': 'research_runner'})
        except Exception: pass
    return rid

class Runner(threading.Thread):
    """Looks in the inbox once a minute and runs waiting jobs one at a time, oldest first."""
    def __init__(self, home, store, ledger=None, every=60):
        super().__init__(daemon=True, name='research'); self.inbox = Path(home) / 'research' / 'inbox'
        self.store, self.ledger, self.every = store, ledger, every; self.stop_flag = threading.Event(); self.current = None
        self.inbox.mkdir(parents=True, exist_ok=True)
    def step(self):
        for f in sorted((p for p in self.inbox.iterdir() if (p / 'job.json').exists()), key=lambda p: p.stat().st_mtime):
            self.current = f.name
            try: r = run_job(f, self.store, self.ledger)
            finally: self.current = None
            if r is not None: return True
        return False
    def run(self):
        while not self.stop_flag.is_set():
            try: self.step()
            except Exception: pass
            self.stop_flag.wait(self.every)
