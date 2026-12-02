"""THE SIEVE - runner (SIEVE_DESIGN module 7). One event-driven loop replaces the two auto tracks, the composer chain and the pinch passes:
  watch   : a cheap signature (mtimes of the code, the registry, the config, the specs queue) every 60 s; nothing changed -> sleep (no CPU)
  cycle   : parity gate (new code) -> fit every candidate (all dials at once, never backward; an improvement becomes the state of record)
            -> report + SYSTEM_MAP + inventory -> bookkeeping (post: containers/scanner/gates/gapmap/write-up; needs; gaptable)
            -> controls (when code changed) -> teeth -> drift check (reported, never auto-blessed) -> copy to the repo, commit, push
  intake  : any JSON spec dropped in sieve/specs/queue/ is examined (sieve.intake) inside the next cycle and moved to sieve/specs/done/
Every cycle holds the machine lock and is time-boxed; a failed parity holds all verdicts (the old engine's outputs stay of record)."""
import os, sys, json, time, glob, shutil, subprocess, hashlib
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); os.chdir(HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', 'dannyeldridge54', 'aegis')); W = os.path.join(REPO, 'cubemind_jobs', 'wheels')
CANDS = ('quiver_onehost_lbu', 'quiver_onehost', 'quiver_onehost_bu', 'quiver_mirror')
Q = os.path.join(HERE, 'sieve', 'specs', 'queue'); DONE = os.path.join(HERE, 'sieve', 'specs', 'done')
ATTR = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_014Gbsth7Kn7cRs6vXUNydr4'

def signature():
    fs = sorted(glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(HERE, 'sieve', '*.py')) + glob.glob(os.path.join(Q, '*.json')) +
                [os.path.join(HERE, x) for x in ('data_registry.json', 'wheel_config.json', 'goalposts.json')])
    code = hashlib.sha1(''.join(f'{f}:{os.path.getmtime(f)}' for f in fs if '_pre_' not in f and os.path.exists(f)).encode()).hexdigest()[:12]
    return code

def sh(*a, t=1800):
    try: return subprocess.run(list(a), cwd=HERE, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired as e: return subprocess.CompletedProcess(a, 124, '', f'TIMEOUT {t}s')

def cycle(code_changed=True, log=print):
    """one full pass in a FRESH process (new code is imported cleanly); returns the event list"""
    T0 = time.time(); ev = []; tm = {}
    r = sh(sys.executable, '-m', 'sieve.cycle', '1' if code_changed else '0', t=3600)
    try: out = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: out = dict(events=[f'sieve.cycle FAILED rc {r.returncode}: {(r.stderr or r.stdout)[-400:]}'], timing={})
    ev += out['events']; tm.update(out.get('timing', {}))
    t1 = time.time()   # speed (Danny 11:06): bookkeeping only for candidates whose inputs changed, two at a time (both cores)
    todo = [c for c in CANDS if _post_key(c) != _POSTK.get(c)]
    for i in range(0, len(todo), 2):
        ps = [subprocess.Popen([sys.executable, 'post.py', c], cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for c in todo[i:i + 2]]
        for p_ in ps:
            try: p_.wait(timeout=1800)
            except subprocess.TimeoutExpired: p_.kill()
    for c in todo: _POSTK[c] = _post_key(c)
    if todo: sh(sys.executable, 'needs.py', *CANDS); sh(sys.executable, 'gaptable.py', *CANDS)
    tm['bookkeeping'] = round(time.time() - t1, 1); ev.append(f'bookkeeping for {len(todo)} of {len(CANDS)} candidates (the rest unchanged)')
    if code_changed:
        t1 = time.time(); r = sh(sys.executable, 'controls.py'); n_pass = r.stdout.count(' PASS'); fails = [l for l in r.stdout.splitlines() if 'FAIL' in l]
        ev.append(f'controls {n_pass} PASS' + (f'; FAIL {fails[:4]}' if fails else '')); tm['controls'] = round(time.time() - t1, 1)
    if code_changed:
        t1 = time.time(); r = sh(sys.executable, '-m', 'sieve.tests', t=1800); summ = [l for l in r.stdout.splitlines() if 'PASS' in l and '/' in l]
        ev.append('sieve tests ' + (summ[-1] if summ else 'FAILED to run: ' + (r.stderr or r.stdout)[-300:])); tm['sieve tests'] = round(time.time() - t1, 1)
    sync()   # mirror first, so the teeth's repo check sees this cycle's files
    t1 = time.time(); r = sh(sys.executable, 'teeth.py'); fails = [l for l in r.stdout.splitlines() if ' FAIL ' in l]
    ev.append('TEETH: all PASS' if not fails and r.returncode == 0 else 'TEETH FAIL (verdicts held until fixed): ' + ' | '.join(fails[:6])); tm['teeth'] = round(time.time() - t1, 1)
    _background(ev)   # C359: background jobs start AFTER the cycle's own controls, tests and teeth, so they never starve the checks
    r = sh(sys.executable, 'regress.py', 'check'); drift = [l for l in r.stdout.splitlines() if 'DRIFT' in l or 'FAIL' in l]
    ev.append('drift check: ' + ('none' if not drift else ' | '.join(drift[:4]) + ' (NOT blessed - needs a written reason)'))
    sync(); stamp = time.strftime('%Y-%m-%d %H:%M'); tm['total'] = round(time.time() - T0, 1)
    ev.append('timing ' + ' '.join(f'{k} {v}s' for k, v in tm.items()))
    open(os.path.join(HERE, 'cloud_runs', 'SIEVE_LOG.md'), 'a').write(f'\n## SIEVE cycle {stamp}\n' + '\n'.join('- ' + e for e in ev) + '\n')
    shutil.copy(os.path.join(HERE, 'cloud_runs', 'SIEVE_LOG.md'), os.path.join(W, 'cloud_runs'))
    msg = f'SIEVE cycle {stamp}: ' + '; '.join(e for e in ev if e.startswith(('quiver', 'PARITY', 'TEETH FAIL', 'intake', 'sieve.cycle FAILED')))[:900] + ATTR
    subprocess.run(['git', 'add', '-A', 'cubemind_jobs/wheels', 'theory', 'field_tests/rules'], cwd=REPO, capture_output=True)
    subprocess.run(['git', 'commit', '-qm', msg], cwd=REPO, capture_output=True); subprocess.run(['git', 'push', '-q', 'origin', 'cloud-C58-C60'], cwd=REPO, capture_output=True)
    log(f'SIEVE cycle {stamp}', *ev, sep='\n  ', flush=True); return ev

_POSTK = {}
def _post_key(c):   # what post.py's outputs depend on: the code, the config/registry/goalposts and this candidate's state of record
    fs = sorted(glob.glob(os.path.join(HERE, '*.py'))) + [os.path.join(HERE, x) for x in ('data_registry.json', 'wheel_config.json', 'goalposts.json')] + [os.path.join(HERE, 'cloud_runs', f'C191_fitall_{c}.json')]
    return hashlib.sha1(''.join(f'{f}:{os.path.getmtime(f)}' for f in fs if '_pre_' not in f and os.path.exists(f)).encode()).hexdigest()[:12]

def _background(ev):
    """slow, cacheable jobs leave the cycle: each runs detached only when its own input key changed (explorer export, CMB refit, MCMC error bars)"""
    import sieve.jobs as JB
    st = JB.kick(); S = JB._load()
    for n, r in (S.get('_validated') or {}).items(): ev.append(f'background {n} result check: {r}')
    for name, started in st.items(): ev.append(f'background {name}: ' + ('started (inputs changed)' if started else 'cached or queued'))

def sync():
    os.makedirs(os.path.join(W, 'sieve', 'specs'), exist_ok=True)
    out_scope = set(json.load(open(os.path.join(HERE, 'wheel_config.json'))).get('out_of_scope_files', []))
    for f in glob.glob(os.path.join(HERE, '*.py')) + [os.path.join(HERE, x) for x in ('wheel_config.json', 'data_registry.json', 'goalposts.json', 'regcache.py')] + glob.glob(os.path.join(HERE, 'gates_quiver_*.json')) + glob.glob(os.path.join(HERE, 'gapmap_quiver_*.json')) + glob.glob(os.path.join(HERE, '*.md')):
        if '_pre_' not in f and os.path.basename(f) not in out_scope: shutil.copy(f, W)
    for f in glob.glob(os.path.join(HERE, 'sieve', '*.py')): shutil.copy(f, os.path.join(W, 'sieve'))
    os.makedirs(os.path.join(W, 'sieve', 'packs'), exist_ok=True)
    for f in glob.glob(os.path.join(HERE, 'sieve', 'packs', '*.py')): shutil.copy(f, os.path.join(W, 'sieve', 'packs'))
    for d in ('specs', 'specs/done'):
        os.makedirs(os.path.join(W, 'sieve', d), exist_ok=True)
        for f in glob.glob(os.path.join(HERE, 'sieve', d, '*.json')): shutil.copy(f, os.path.join(W, 'sieve', d))
    # C344 balance: the derivation log and every C-numbered result (small JSON) mirror to the repo's run folder, so nothing is copied by hand
    os.makedirs(os.path.join(W, 'cloud_runs_C58_C60'), exist_ok=True)
    for f in glob.glob(os.path.join(HERE, 'cloud_runs', 'C[0-9]*.json')) + [os.path.join(HERE, 'cloud_runs', 'CLOUD_DERIVATION_LOG.md')]:
        if os.path.exists(f) and os.path.getsize(f) < 2_000_000 and '_pre_' not in f: shutil.copy(f, os.path.join(W, 'cloud_runs_C58_C60'))
    for pat in ('SIEVE_*.json', 'DISSECT_*.json', 'SYSTEM_MAP*.json', 'UFE_INVENTORY*.json', 'C191_fitall_*.json', 'CONTAINERS_*.json', 'GAPS_*.json', 'GAPS_*.md', 'TEETH.json', 'REGRESS_*.json'):
        for f in glob.glob(os.path.join(HERE, 'cloud_runs', pat)): shutil.copy(f, os.path.join(W, 'cloud_runs'))
    for f in glob.glob(os.path.join(HERE, 'UFE_DERIVATION_*.md')): shutil.copy(f, os.path.join(REPO, 'theory'))

def watch(every=60, max_hours=None, log=print):
    import machine_lock as ML
    last = None; code_last = None; T0 = time.time()
    while max_hours is None or time.time() - T0 < max_hours*3600:
        s = signature()
        if s != last:
            ML.wait()
            with ML.hold('sieve.run'):
                code_now = hashlib.sha1(''.join(open(f, 'rb').read().hex()[:0] + f'{os.path.getmtime(f)}' for f in sorted(glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(HERE, 'sieve', '*.py'))) if '_pre_' not in f).encode()).hexdigest()
                cycle(code_changed=(code_now != code_last), log=log); code_last = code_now
            last = signature()   # the cycle's own writes are not a change
        try:   # all at once (Danny 12:06): stale background jobs start on every tick, not only when a cycle runs
            import importlib, sieve.jobs as JB; importlib.reload(JB); JB.kick()
        except Exception as e: log(f'jobs kick failed: {e}')
        time.sleep(every)

if __name__ == '__main__':
    if '--once' in sys.argv:
        import machine_lock as ML; ML.wait()
        with ML.hold('sieve.run --once'): cycle(True)
    else: watch(every=int(sys.argv[sys.argv.index('--every') + 1]) if '--every' in sys.argv else 60, max_hours=float(sys.argv[sys.argv.index('--hours') + 1]) if '--hours' in sys.argv else None)
