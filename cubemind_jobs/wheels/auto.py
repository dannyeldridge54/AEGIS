"""C158 AUTO: the wheel runs itself. Gates open and close when their conditions are met - nobody presses anything.
Loop: fingerprint every input (code, config, registry, locks, data). When anything changes:
  breathe every open dial (pulse first, both ways)  ->  scanner (cups)  ->  gates (7 checks per lens)  ->  gap map
  (closed gates close their items; closed goalposts open their prepared cups)  ->  equation write-up  ->  mirror to repo, commit, push.
Each turn's event list (gates that closed / opened, lights that flipped, dials off their best island) goes to cloud_runs/AUTO_LOG.md.
python auto.py [--once] [--every SECONDS]"""
import os, sys, json, time, hashlib, glob, subprocess, shutil
os.environ['LB_TRACK'] = '_slow' if '--slow' in sys.argv else ('_fast' if '--fast' in sys.argv else '_auto')
if '--fast' in sys.argv: os.environ['WHEEL_NORECORD'] = '1'   # C168: the fast track's spins are exploratory - kept in the fast layers, not the database   # C162: each track its own cache (children inherit)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = '/home/claude/dannyeldridge54/aegis'; W = os.path.join(REPO, 'cubemind_jobs', 'wheels')
WATCH = ['*.py', 'wheel_config.json', 'data_registry.json', 'goalposts.json']
def fingerprint():
    h = hashlib.sha256()
    for pat in WATCH:
        for f in sorted(glob.glob(os.path.join(HERE, pat))):
            if os.path.basename(f) in ('auto.py',): continue
            h.update(f.encode()); h.update(open(f, 'rb').read())
    for f in sorted(glob.glob(os.path.join(REPO, 'field_tests', 'rules', 'PREREG_C1[5-9]*.md'))): h.update(open(f, 'rb').read())
    return h.hexdigest()[:16]
def sh(*cmd, t=7200): return subprocess.run(list(cmd), cwd=HERE, capture_output=True, text=True, timeout=t)
def snapshot(c):
    g = json.load(open(os.path.join(HERE, f'gates_{c}.json'))) if os.path.exists(os.path.join(HERE, f'gates_{c}.json')) else {}
    return {k: (v['gate'], v['light']) for k, v in g.items()}
def subfp(files):
    h = hashlib.sha256()
    for f in files: h.update(open(os.path.join(HERE, f), 'rb').read()) if os.path.exists(os.path.join(HERE, f)) else None
    return h.hexdigest()[:16]
STATE = os.path.join(HERE, 'cloud_runs', 'AUTO_STATE.json')
def slow_stages(ev):
    """C158: the slow wheels run only when their own inputs changed: controls (every module), compass (master dials), song (cosmology fits on BOTH SN sets)"""
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    stages = {
      'controls': (['controls.py', 'boltz.py', 'song.py', 'breath.py', 'field.py', 'darkmirror.py', 'adgen.py', 'data_registry.json'], [['python', 'controls.py']]),
      'dupes': (['field.py', 'live_board.py', 'breath.py', 'particles.py', 'wheel_config.json', 'dupes.py'], [['python', 'dupes.py']]),   # C169: same physics twice?
      'metronome': (['metronome.py', 'lungs.py', 'breaks.py', 'wheel_config.json'], [['nice', '-n', '19', 'python', 'metronome.py', 'quiver_mirror'], ['nice', '-n', '19', 'python', 'metronome.py', 'quiver_onehost']]),   # C185: back-swings, one candidate after the other
      'song': (['song.py', 'thread.py', 'boltz.py', 'data_registry.json'], [['python', 'song.py', 'fits'], ['env', 'SONG_SN=desy5', 'python', 'song.py', 'fits']]),
    }
    for name, (files, cmds) in stages.items():
        fp = subfp(files)
        if st.get(name) == fp: continue
        ok = True
        for cmd in cmds:
            group = cmd if cmd and isinstance(cmd[0], list) else [cmd]   # C165: a list of commands runs side by side (one per processor)
            ps = [subprocess.Popen(c, cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for c in group]
            for c, p in zip(group, ps):
                _, err = p.communicate()
                if p.returncode: ok = False; ev.append(f'STAGE {name} FAILED: {" ".join(c)} :: {err[-300:]}')
        if name == 'metronome':
            for c_ in ('quiver_mirror', 'quiver_onehost'):
                try:
                    M_ = json.load(open(os.path.join(HERE, 'cloud_runs', f'C185_metronome_{c_}.json'))); sw = M_['swings']
                    ev.append(f"metronome {c_}: " + '; '.join(f"swing {x['swing']} {x['direction'].split()[0]} moved {len(x['moved'])} amp {x['amplitude']:.3f}" for x in sw) + (' -> settled' if sw and not sw[-1]['moved'] else ' -> still ticking'))
                except Exception as e: ev.append(f'metronome {c_}: not readable {e}')
        if name == 'dupes':
            try:
                for c_ in ('quiver_onehost', 'quiver_mirror'):
                    D_ = json.load(open(os.path.join(HERE, 'cloud_runs', f'DUPES_{c_}.json'))); new = [(x['superseded'], x['by']) for x in D_['found'] if (x['superseded'], x['by']) not in {('xi_D', 'knob_branch'), ('dark_mismatch', 'dark_proton')}]   # C181: dark_proton is the explorer for the same wall (already kept out of the rings)
                    ev.append(f"dupes {c_}: control {'PASS' if D_['control_PASS'] else 'FAIL'}; new duplicates {new or 'none'}")
            except Exception as e: ev.append(f'dupes unreadable: {e}')
        if name == 'controls':
            try:
                C = json.load(open(os.path.join(HERE, 'cloud_runs', 'C135_controls.json'))); bad = [k for k, v in C.items() if not v.get('PASS')]
                ev.append(f'controls: {len(C) - len(bad)}/{len(C)} PASS' + (f' - FAILING {bad}: no verdict from these modules until fixed' if bad else ''))
            except Exception as e: ev.append(f'controls unreadable: {e}')
        if name == 'song':
            try:   # C157 verdict, by the locked rule
                P = json.load(open(os.path.join(HERE, 'cloud_runs', 'C132_song.json'))); Dd = json.load(open(os.path.join(HERE, 'cloud_runs', 'C157_song_desy5.json')))
                z = lambda R: abs(R['fits']['w0waCDM']['best']['w0'] + 1)/R['fits']['w0waCDM']['err']['w0']
                dchi = lambda R: R['fits']['LCDM']['chi2'] - R['fits']['w0waCDM']['chi2']
                v = 'SN-ROBUST' if abs(z(P) - z(Dd)) < 1 else 'SN-DEPENDENT'
                ev.append(f"C157 SN swap: Pantheon+ w0 {P['fits']['w0waCDM']['best']['w0']:+.3f} ({z(P):.1f} sigma from -1, dchi2 {dchi(P):.1f}); DES-Dovekie w0 {Dd['fits']['w0waCDM']['best']['w0']:+.3f} ({z(Dd):.1f} sigma, dchi2 {dchi(Dd):.1f}) -> {v}")
            except Exception as e: ev.append(f'C157 verdict not readable: {e}')
        if ok: st[name] = fp
    json.dump(st, open(STATE, 'w'), indent=1)
POOL = None
_PAR_ERR = []
def _par(script, cands):   # C181: run one bookkeeping script for every candidate at once (C199: failures are reported, not swallowed)
    ps = [subprocess.Popen(['python', *script, c], cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
                           env=dict(os.environ, LB_TRACK=os.environ.get('LB_TRACK', '') + '_' + c)) for c in cands]   # own cache per candidate: no lock fights
    for c, p in zip(cands, ps):
        _, err = p.communicate()
        if p.returncode: _PAR_ERR.append(f"{' '.join(script)} {c} FAILED: {(err or '')[-200:]}")
def _reap():   # C188: collect finished child processes so none are left as zombies
    try:
        while os.waitpid(-1, os.WNOHANG)[0] > 0: pass
    except ChildProcessError: pass
def _reload():   # C181: close the worker pool before restarting, so no semaphores leak
    global POOL
    _reap()
    if POOL is not None:
        try: POOL.close(); POOL.terminate(); POOL.join(); POOL = None; import gc; gc.collect()   # C189: drop the pool fully so its semaphores unregister
        except Exception: pass
    os.execv(sys.executable, [sys.executable] + sys.argv)
def _winit():
    os.environ['LB_TRACK'] = os.environ.get('LB_TRACK', '') + '_pool'; os.environ['WHEEL_NORECORD'] = '1'
def _lungs(c):
    import importlib, lungs as LG; importlib.reload(LG); return LG.run(c)
def turn():
    import breathe_all as BA
    cands = BA.live_cands(); ev = []
    if '--fast' not in sys.argv: slow_stages(ev)
    _reap(); T0 = time.time(); tm = {}
    _par(['knots.py'], cands)   # C161 knots (C181: once per turn, both candidates side by side - the second sequential pass was a duplicate)
    tm['knots'] = time.time() - T0
    before = {c: snapshot(c) for c in cands}
    global POOL
    if POOL is None:   # C168: two workers that stay alive between turns (board loaded once each)
        import multiprocessing as _mp; POOL = _mp.get_context('spawn').Pool(2, initializer=_winit)
    t1 = time.time()
    reps = POOL.map(_lungs, cands, chunksize=1)
    tm['lungs'] = time.time() - t1; t1 = time.time()
    off = {}
    for c, r_ in zip(cands, reps):
        off[c] = [k for L_ in r_['layers'].values() for k, v in L_['containers'].items() if not v.get('solid', True)]
    ps = [subprocess.Popen(['python', 'post.py', c], cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for c in cands]   # C168: both candidates' bookkeeping side by side, one process each
    for c, p in zip(cands, ps):
        _, err = p.communicate()
        if p.returncode: ev.append(f'POST {c} FAILED: {err[-300:]}')
    tm['post'] = time.time() - t1
    for c in cands:
        after = snapshot(c)
        for k, (gate, light) in after.items():
            g0, l0 = before[c].get(k, (None, None))
            if g0 != gate: ev.append(f'{c} gate {k}: {g0} -> {gate}')
            if l0 and l0 != light: ev.append(f'{c} light {k}: {l0} -> {light}')
        closed = sum(1 for v in after.values() if v[0] == 'CLOSED'); ev.append(f'{c}: {closed}/{len(after)} gates closed; containers not solid both ways: {off.get(c) or "none"}')
    stamp = time.strftime('%Y-%m-%d %H:%M')
    if _PAR_ERR: ev.extend(_PAR_ERR); _PAR_ERR.clear()   # C204 (referee R5): failures reach the turn log and the commit message
    open(os.path.join(HERE, 'cloud_runs', 'AUTO_LOG.md'), 'a').write(f'\n## AUTO turn {stamp}\n' + '\n'.join('- ' + e for e in ev) + '\n')
    for f in glob.glob(os.path.join(HERE, '*.py')) + [os.path.join(HERE, x) for x in ('wheel_config.json', 'data_registry.json', 'goalposts.json')] + glob.glob(os.path.join(HERE, 'gates_quiver_*.json')) + glob.glob(os.path.join(HERE, 'gapmap_quiver_*.json')):
        if '_pre_' not in f and os.path.basename(f) not in set(json.load(open(os.path.join(HERE, 'wheel_config.json'))).get('out_of_scope_files', [])): shutil.copy(f, W)
    for f in glob.glob(os.path.join(HERE, 'cloud_runs', 'C158_*')) + glob.glob(os.path.join(HERE, 'cloud_runs', 'KNOTS_*.json')) + glob.glob(os.path.join(HERE, 'cloud_runs', 'CONTAINERS_*.json')) + glob.glob(os.path.join(HERE, 'cloud_runs', 'C166_lungs_*.json')) + glob.glob(os.path.join(HERE, 'cloud_runs', 'NEEDS_*.md')) + glob.glob(os.path.join(HERE, 'cloud_runs', 'GAPS_*')) + glob.glob(os.path.join(HERE, 'cloud_runs', 'SCAN_quiver_*.json')) + [os.path.join(HERE, 'cloud_runs', 'AUTO_LOG.md')]: shutil.copy(f, os.path.join(W, 'cloud_runs'))
    for f in glob.glob(os.path.join(HERE, 'UFE_DERIVATION_*.md')): shutil.copy(f, os.path.join(REPO, 'theory'))
    t1 = time.time(); _par(['needs.py'], cands); _par(['gaptable.py'], cands)   # C189: the full gap table every turn   # C170 needs, every turn (C181: side by side)
    r = sh('python', 'teeth.py', t=3600); tm['needs+teeth'] = time.time() - t1
    fails = [l for l in r.stdout.splitlines() if ' FAIL ' in l]
    ev.append('TEETH: all PASS' if not fails and r.returncode == 0 else 'TEETH FAIL (verdicts held until fixed): ' + ' | '.join(fails[:6]) + (r.stderr[-200:] if r.returncode else ''))
    open(os.path.join(HERE, 'cloud_runs', 'AUTO_LOG.md'), 'a').write('- ' + ev[-1] + '\n'); shutil.copy(os.path.join(HERE, 'cloud_runs', 'AUTO_LOG.md'), os.path.join(W, 'cloud_runs')); shutil.copy(os.path.join(HERE, 'cloud_runs', 'TEETH.json'), os.path.join(W, 'cloud_runs'))
    ev.append('timing ' + ' '.join(f'{k} {v:.0f}s' for k, v in tm.items()) + f' | total {time.time() - T0:.0f}s')
    msg = f'AUTO turn {stamp}: ' + '; '.join(e for e in ev if 'gates closed' in e or 'FAILED' in e) + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_014Gbsth7Kn7cRs6vXUNydr4'
    subprocess.run(['git', 'add', '-A', 'cubemind_jobs/wheels', 'theory', 'field_tests/rules'], cwd=REPO); subprocess.run(['git', 'commit', '-qm', msg], cwd=REPO)
    subprocess.run(['git', 'push', '-q', 'origin', 'cloud-C58-C60'], cwd=REPO)
    print(f'AUTO turn {stamp}', *ev, sep='\n  ', flush=True)
if __name__ == '__main__' and '--slow' in sys.argv:   # C161: the slow wheels (controls, compass, song) turn on their own track so fast turns are never held up
    every = int(sys.argv[sys.argv.index('--every') + 1]) if '--every' in sys.argv else 300
    CODE0 = {f: open(f).read() for f in glob.glob(os.path.join(HERE, '*.py')) + [g for t in ('rings', 'serapis_calc', 'janus_calc') for g in glob.glob(os.path.join('/home/claude/dannyeldridge54/aegis/tools', t, '*.py'))]}   # C262: the tool code the board runs is watched too
    while True:
        if any(open(f).read() != CODE0.get(f) for f in CODE0): print('SLOW code changed - reloading', flush=True); os.execv(sys.executable, [sys.executable] + sys.argv)
        __import__('machine_lock').wait()   # C277: a heavy run has the machine - wait, do not compete
        ev = []; slow_stages(ev)
        if ev:
            open(os.path.join(HERE, 'cloud_runs', 'AUTO_LOG.md'), 'a').write(f"\n## SLOW track {time.strftime('%Y-%m-%d %H:%M')}\n" + '\n'.join('- ' + e for e in ev) + '\n'); print('SLOW', *ev, sep='\n  ', flush=True)
        time.sleep(every)
if __name__ == '__main__':
    every = int(sys.argv[sys.argv.index('--every') + 1]) if '--every' in sys.argv else 120
    last = None; CODE0 = {f: open(f).read() for f in glob.glob(os.path.join(HERE, '*.py')) + [g for t in ('rings', 'serapis_calc', 'janus_calc') for g in glob.glob(os.path.join('/home/claude/dannyeldridge54/aegis/tools', t, '*.py'))]}   # C262: the tool code the board runs is watched too
    while True:
        fp = fingerprint()
        if last is not None and fp != last and any(open(f).read() != CODE0.get(f) for f in CODE0):
            print('AUTO code changed - reloading the engine', flush=True); _reload()   # C162: new code is picked up on its own
        __import__('machine_lock').wait()   # C277
        if fp != last:
            try: turn()
            except Exception as e:
                import traceback; print('AUTO turn failed:', type(e).__name__, e, '|', traceback.format_exc().strip().splitlines()[-3], flush=True)
            last = fingerprint()
        if '--once' in sys.argv: break
        time.sleep(every)
