"""THE COMPOSER (Danny 2026-12-01 04:31: "name it the composer").
The wheel's fitting system as one instrument: every dial is breathed, its window becomes a container, the lungs breathe the containers ring by ring
from the Big Bang outward (beats, outer rings live), the fit-all sets every container at its centre and breathes the knobs of the walls that remain,
and the metronome swings in and out until the candidate settles. Then the controls and the teeth check the result.

    python composer.py [candidate ...] [--skip=breathe,containers,...] [--fast] [--keep-slow]      (also: python wheel.py compose ...)
    The slow track (auto.py --slow) is paused while the composer plays and resumed after (C244); --keep-slow leaves it running.

Movements, in order: breathe -> containers -> lungs -> fitall -> metronome -> controls -> teeth. Each one is timed; the score sheet is written to
cloud_runs/COMPOSER_<cand>.json (not-IN list, metronome amplitude, seconds per movement). --fast skips the metronome and controls (for loops)."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
MOVEMENTS = ['breathe', 'containers', 'lungs', 'fitall', 'metronome', 'controls', 'teeth']
def _py(args, log):
    t = time.time(); r = subprocess.run([sys.executable] + args, cwd=HERE, capture_output=True, text=True); s = time.time() - t
    log.write(r.stdout[-6000:]); log.flush()
    if r.returncode not in (0, None): log.write(r.stderr[-3000:])
    return s, r
def compose(cand, skip=(), log=sys.stdout):
    import machine_lock as ML
    if ML.holder() is None:   # C277: a direct composer run takes the machine (inside a pinch pass the pinch already holds it)
        with ML.hold('composer ' + cand): return _compose(cand, skip, log)
    return _compose(cand, skip, log)
def _compose(cand, skip=(), log=sys.stdout):
    sheet = dict(candidate=cand, started=time.strftime('%Y-%m-%d %H:%M'), seconds={}, ok={})
    for mv in MOVEMENTS:
        if mv in skip: continue
        log.write(f'\n== composer: {cand} :: {mv}\n'); log.flush()
        args = {'breathe': ['breathe_all.py', cand], 'containers': ['containers.py', cand], 'lungs': ['lungs.py', cand], 'fitall': ['fitall.py', cand],
                'metronome': ['metronome.py', cand], 'controls': ['controls.py'], 'teeth': ['teeth.py', cand]}[mv]
        s, r = _py(args, log); sheet['seconds'][mv] = round(s, 1); sheet['ok'][mv] = (r.returncode == 0)
        if mv == 'fitall':
            fn = os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json')
            if os.path.exists(fn):
                F = json.load(open(fn)); sheet['not_in'] = {k: v for k, v in F['final_not_in'].items() if not k.startswith('U65')}
                if any(k.startswith('CRASH') for k in sheet['not_in']): sheet['ok']['fitall'] = False; log.write('== composer: fit-all CRASHED - the score sheet is not valid; fix the crash and re-run\n')   # C238
        if mv == 'metronome':
            last = [l for l in r.stdout.splitlines() if 'amplitude' in l][-1:] ; sheet['metronome'] = last[0].strip() if last else ''
            sheet['settled'] = 'settled' in r.stdout or (bool(last) and 'amplitude 0.0000' in last[0])
    sheet['finished'] = time.strftime('%Y-%m-%d %H:%M'); json.dump(sheet, open(os.path.join(HERE, 'cloud_runs', f'COMPOSER_{cand}.json'), 'w'), indent=1)
    log.write(f"\n== composer: {cand} done - {len(sheet.get('not_in', {}))} not IN; {sum(sheet['seconds'].values()):.0f} s {sheet['seconds']}\n"); return sheet
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; skip = set()
    for x in sys.argv[1:]:
        if x.startswith('--skip='): skip |= set(x.split('=', 1)[1].split(','))
        if x == '--fast': skip |= {'metronome', 'controls'}
    import breathe_all as BA, signal
    slow = [int(p) for p in subprocess.run(['pgrep', '-f', 'auto.py --slow'], capture_output=True, text=True).stdout.split()] if '--keep-slow' not in sys.argv else []
    for p in slow:   # C244: the slow track pauses while the composer plays, so the composer gets both cores; it resumes afterwards, whatever happens
        try: os.kill(p, signal.SIGSTOP)
        except OSError: pass
    try:
        for c in (a or BA.live_cands()): compose(c, skip)
    finally:
        for p in slow:
            try: os.kill(p, signal.SIGCONT)
            except OSError: pass
