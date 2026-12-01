"""THE SIEVE - background jobs (Danny 11:06: everything wired in, as fast as possible). A slow, cacheable computation never blocks the cycle:
each job has an input key; when the key changes and the job is not already running, it starts detached (nice, one thread) and writes its own
cached output, which the board reads instantly (e.g. U76 reads C294_cmb.json). python -m sieve.jobs [--status]"""
import os, sys, json, time, hashlib, subprocess, glob
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ST = os.path.join(HERE, 'cloud_runs', 'jobs_state.json')
LEAD = 'quiver_onehost_lbu'

def _h(*parts): return hashlib.sha1('|'.join(map(str, parts)).encode()).hexdigest()[:12]
def _mt(*fs): return [round(os.path.getmtime(f), 1) for f in fs if os.path.exists(f)]
def _state_key():   # the lead's state of record, by content (a rewrite with the same numbers is no change)
    try: return _h(json.dumps(json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{LEAD}.json')))['state'], sort_keys=True, default=str))
    except Exception: return 'none'
def _code(*names): return _mt(*[os.path.join(HERE, n) for n in names])

JOBS = {
    'explorer': dict(key=lambda: _h(_code('sieve/explorer.py', 'sieve/dissect.py', 'live_board.py'), _state_key()),
                     cmd=[sys.executable, '-m', 'sieve.explorer'], out='cloud_runs/explorer/data.json'),
    'cmb': dict(key=lambda: _h(_code('c294_cmb.py'), _state_key()), cmd=[sys.executable, 'c294_cmb.py', '--fast'], out='cloud_runs/C294_cmb_fast.json'),
    'mcmc': dict(key=lambda: _h(_code('c296_mcmc.py'), _state_key()), cmd=[sys.executable, 'c296_mcmc.py', '300'], out='cloud_runs/C296_mcmc.json'),
}

def _load():
    try: return json.load(open(ST))
    except Exception: return {}
def _alive(pid):
    try: os.kill(pid, 0); return True
    except Exception: return False

def kick(names=None):
    S = _load(); started = {}
    busy = any(s.get('pid') and _alive(s['pid']) for s in S.values())   # one background job at a time: the runner keeps one core, the job takes the other
    for n, j in JOBS.items():
        if names and n not in names: continue
        k = j['key'](); s = S.get(n, {})
        if s.get('pid') and _alive(s['pid']): started[n] = False; continue   # already running: never two copies
        if s.get('key') == k and os.path.exists(os.path.join(HERE, j['out'])): started[n] = False; continue
        if busy: started[n] = False; continue   # queued: starts on a later cycle when the core is free
        env = dict(os.environ, OMP_NUM_THREADS='1', WHEEL_NORECORD='1')
        logf = open(os.path.join(HERE, 'cloud_runs', f'job_{n}.log'), 'w')
        p = subprocess.Popen(['nice', '-n', '10'] + j['cmd'], cwd=HERE, stdout=logf, stderr=subprocess.STDOUT, env=env, start_new_session=True)
        S[n] = dict(key=k, pid=p.pid, started=time.strftime('%Y-%m-%d %H:%M')); started[n] = True; busy = True
    json.dump(S, open(ST, 'w'), indent=1); return started

if __name__ == '__main__':
    if '--status' in sys.argv:
        S = _load(); print({n: dict(s, running=bool(s.get('pid') and _alive(s['pid'])), key_now=JOBS[n]['key']()) for n, s in S.items()})
    else: print(kick())
