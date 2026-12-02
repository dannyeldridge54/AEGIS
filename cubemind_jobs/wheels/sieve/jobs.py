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
def _engine_code(): return _h(*_mt(*sorted(f for f in glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(HERE, 'sieve', '*.py')) if '_pre_' not in f and '/c2' not in f and '/c3' not in f)))
def _code(*names): return _mt(*[os.path.join(HERE, n) for n in names])

def _finite(x):
    import math
    if isinstance(x, dict): return all(_finite(v) for v in x.values())
    if isinstance(x, (list, tuple)): return all(_finite(v) for v in x)
    return not isinstance(x, float) or math.isfinite(x)
def _check_cmb(o): return all(k in o for k in ('key', 'dchi2', 'lcdm', 'ufe')) and _finite([o['dchi2'], o['lcdm']['chi2'], o['ufe']['chi2']]) and 500 < o['lcdm']['chi2'] < 800
def _check_mcmc(o): return o.get('samples', 0) > 100 and 0.05 < o.get('acceptance', 0) < 0.9 and _finite(o.get('marginals', {}))
def _check_explorer(o): return len(o.get('nodes', [])) > 500 and len(o.get('lights', {})) > 100

_CI = os.path.join(HERE, 'cloud_runs', 'jobs_cmb_inputs.json')
def _cmb_inputs_key():   # speed (Danny 12:47): the fast CMB check depends only on six numbers; recompute them once per record change (cached), and rerun CAMB only when they move
    sk = _state_key()
    try: c = json.load(open(_CI))
    except Exception: c = {}
    if c.get('state') != sk:
        os.environ.setdefault('WHEEL_NORECORD', '1'); sys.path.insert(0, HERE)
        from sieve import ufe_system as US
        v = US.UFESystem(LEAD).vals
        inp = dict(ns=round(v['infl_ns'], 5), r=float(f"{v.get('r_infl', 0.0):.3g}"), mnu=round(v['sum_mnu_eV'], 5),
                   nnu=round(3.044 + v.get('dN_axion', 0) + v.get('dNeff_coupled', 0) + v.get('dN_mod_all', 0), 4), w0=round(v['w0_thread'], 4), wa=round(v['wa_thread'], 4))
        c = dict(state=sk, key='|'.join(f'{k}={inp[k]}' for k in sorted(inp))); json.dump(c, open(_CI, 'w'))
    return c['key']

JOBS = {   # cmb_slow tests the locked UFE constants, not the record: it keys on its code only (a record change must not restart it)
    'explorer': dict(key=lambda: _h(_engine_code(), _state_key()),   # every engine file: a change anywhere (e.g. field.py) can move a light
                     cmd=[sys.executable, '-m', 'sieve.explorer'], out='cloud_runs/explorer/data.json', check=_check_explorer),
    'cmb': dict(key=lambda: _h(_code('c294_cmb.py'), _cmb_inputs_key()), cmd=[sys.executable, 'c294_cmb.py', '--fast'], out='cloud_runs/C294_cmb_fast.json', check=_check_cmb),
    # C344 balance: cmb_slow is keyed on the slow path's own code, so a fast-path edit does not restart a long run
    'cmb_slow': dict(key=lambda: _h(_src('c294_cmb.py', ('def spectra', 'def chi2(', 'def best(', 'def best2', "'--slow2'"))), cmd=[sys.executable, 'c294_cmb.py', '--slow2'], out='cloud_runs/C294_cmb_slow2.json', check=lambda o: _check_cmb(dict(o, key='k'))),
    # C346: the pole maps run on their own whenever the record or the engine changes (seconds each)
    'knobmap': dict(key=lambda: _h(_engine_code(), _state_key()), cmd=[sys.executable, '-m', 'sieve.knobmap'], out='cloud_runs/C341_knobmap.json', check=lambda o: len(o.get('knobs', {})) > 10),
    'axes': dict(key=lambda: _h(_engine_code(), _state_key()), cmd=[sys.executable, '-m', 'sieve.axes'], out='cloud_runs/C346_axes.json', check=lambda o: len(o.get('axes', [])) > 5),
    'cube': dict(key=lambda: _h(_engine_code(), _state_key()), cmd=[sys.executable, '-m', 'sieve.cube'], out='cloud_runs/C347_cube.json', check=lambda o: len(o.get('orientations', {})) > 5),
    'census': dict(key=lambda: _h(_engine_code(), _state_key()), cmd=[sys.executable, '-m', 'sieve.census'], out='cloud_runs/C348_census.json', check=lambda o: len(o) > 10),
    'onion': dict(key=lambda: _h(_engine_code(), _state_key()), cmd=[sys.executable, '-m', 'sieve.onion'], out='cloud_runs/C352_onion.json', check=lambda o: len(o.get('levels', [])) >= 6),
    'mcmc': dict(key=lambda: _h(_code('c296_mcmc.py'), _state_key()), cmd=[sys.executable, 'c296_mcmc.py', '300'], out='cloud_runs/C296_mcmc.json', check=_check_mcmc),
}

def _load():
    try: return json.load(open(ST))
    except Exception: return {}
def _alive(pid):   # a finished child the runner has not reaped is a zombie: it counts as done
    try:
        with open(f'/proc/{pid}/stat') as f: return f.read().split(')')[-1].split()[0] != 'Z'
    except Exception: return False

def validate(S):
    """teething for background results (Danny 11:29): a finished job's output must pass its own check before anything reads it; a failed check
    renames the output to *.failed (so the board shows the light as not yet computed) and is reported in the cycle"""
    rep = {}
    for n, j in JOBS.items():
        s = S.get(n, {}); out = os.path.join(HERE, j['out'])
        if not s.get('pid') or _alive(s['pid']) or s.get('checked') == s.get('key'): continue
        fresh = os.path.exists(out) and os.path.getmtime(out) >= s.get('t0', 0)
        if not fresh: s.update(pid=None, key=None); rep[n] = 'died without output (old result kept; it reruns)'; continue   # key cleared: a killed run on new inputs must rerun, not pass as current   # a killed or crashed run never touches the last good result
        try: ok = bool(j['check'](json.load(open(out))))
        except Exception: ok = False
        if not ok: os.replace(out, out + '.failed')
        s.update(checked=s.get('key'), ok=ok, pid=None); rep[n] = 'PASS' if ok else 'FAIL (output withheld)'
    return rep

def _src(fn, starts):
    """hash of only the named top-level blocks of a script (a block runs to the next top-level line)"""
    try: L = open(os.path.join(HERE, fn)).read().split('\n')
    except OSError: return 'missing'
    keep, on = [], False
    for x in L:
        if x and not x[0].isspace(): on = any(x.startswith(s_) or s_ in x for s_ in starts)
        if on: keep.append(x)
    return hashlib.sha1('\n'.join(keep).encode()).hexdigest()[:12]

PRIORITY = ('cmb', 'axes', 'knobmap', 'cube', 'census', 'onion', 'explorer', 'mcmc', 'cmb_slow')   # C344 balance: the record's own light first, the long robustness run last
def _busy(S): return sum(1 for n in JOBS if S.get(n, {}).get('pid') and _alive(S[n]['pid']))
def kick(names=None):
    S = _load(); started = {}; S['_validated'] = validate(S)
    cap = max(1, (os.cpu_count() or 2) - 0)   # C344 balance: never more heavy jobs than cores (2 here); the rest wait for the next tick
    for n in PRIORITY:
        j = JOBS[n]
        if names and n not in names: continue
        k = j['key'](); s = S.get(n, {})
        if s.get('pid') and _alive(s['pid']):
            if s.get('key') == k: started[n] = False; continue   # already running on the current inputs: never two copies
            try: os.killpg(s['pid'], 15)   # its inputs changed while it ran: stop it and restart on the new inputs
            except Exception: pass
        o_ = os.path.join(HERE, j['out'])
        if s.get('key') == k and os.path.exists(o_) and os.path.getmtime(o_) >= s.get('t0', 0) - 1: started[n] = False; continue   # current only if this key's run wrote the output (a killed run's old file is not current)
        if _busy(S) >= cap: started[n] = 'queued'; continue
        env = dict(os.environ, OMP_NUM_THREADS='1', WHEEL_NORECORD='1')
        logf = open(os.path.join(HERE, 'cloud_runs', f'job_{n}.log'), 'w')
        p = subprocess.Popen(['nice', '-n', '10'] + j['cmd'], cwd=HERE, stdout=logf, stderr=subprocess.STDOUT, env=env, start_new_session=True)
        S[n] = dict(key=k, pid=p.pid, t0=time.time(), started=time.strftime('%Y-%m-%d %H:%M')); started[n] = True   # all at once (Danny 12:06): every stale job starts together
    json.dump(S, open(ST, 'w'), indent=1); return started

if __name__ == '__main__':
    if '--status' in sys.argv:
        S = _load(); print({n: dict(s, running=bool(s.get('pid') and _alive(s['pid'])), key_now=JOBS[n]['key']()) for n, s in S.items() if n in JOBS})
    else: print(kick())
