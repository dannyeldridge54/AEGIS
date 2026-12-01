"""C158 engine mode: breathe EVERY open dial of every live candidate, inside-out and outside-in, with no one watching.
For each dial: per-lens transitions walking out from the centre and in from both edges, the islands of best score, whether the centre sits on the best.
Then: scanner + gates + gap map refreshed, a summary written (cloud_runs/C158_BREATH_<cand>.md), files mirrored to the repo, committed and pushed.
python breathe_all.py [cand ...] [--push]"""
import json, os, sys, time, math, shutil, subprocess, traceback, glob
os.environ.setdefault('WHEEL_NORECORD', '1')   # C252: breath spins are exploratory (C168) - the pool workers must not write each spin to the memory database (set before wheel_memory is imported, so spawned workers inherit it)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import protonbreath as PB, wheel as WH
REPO = '/home/claude/dannyeldridge54/aegis'; W = os.path.join(REPO, 'cubemind_jobs', 'wheels')
def live_cands(): return [c for c, v in WH.CFG['candidates'].items() if 'field' in v and not v.get('superseded_by')]
def _init():
    os.environ['LB_TRACK'] = os.environ.get('LB_TRACK', '') + f'_w{os.getpid()}'
def _one(cand, name, D=None):
    D = PB.DIALS[name] if name in PB.DIALS else (D or PB.auto_dials(cand)[name])   # C163: the dial list is built once, not once per dial
    try: return name, PB.breathe(cand, name, D=D)
    except Exception as e: return name, dict(error=f'{type(e).__name__}: {e}', trace=traceback.format_exc()[-400:])
def run(cand):
    dials = PB.auto_dials(cand); t0 = time.time()
    # C165 only turn what moved: a dial whose upstream units and data are unchanged since its last breath reuses that breath
    import squeeze as Q, field as FD
    pf = os.path.join(HERE, 'cloud_runs', f'C158_breath_{cand}.json'); prev = json.load(open(pf)) if os.path.exists(pf) else {}
    ST = Q.load(); g = FD.wire(cand)[0]; reuse = {}; SIG = {}
    for name, D in dials.items():
        p = prev.get(name)
        if not p or 'error' in p: continue
        lz = sorted({t['lens'] for t in p.get('inside_out_up', []) + p.get('inside_out_down', [])}) or ['quiet']
        SIG[name] = Q.sig(g, [l for l in lz if ':' in l], name + repr(D.get('box')) + repr(D.get('centre')))
        if ST.get(f'breath|{cand}|{name}', {}).get('sig') == SIG[name]: reuse[name] = dict(p, reused=True)
    todo = {k: v for k, v in dials.items() if k not in reuse}
    import multiprocessing as _mp
    with _mp.get_context('spawn').Pool(max(1, os.cpu_count() or 1), initializer=_init) as P:   # C162: fresh workers, each with its own cache (forked sqlite handles corrupt the file)                     # every dial pulsed at once (independent)
        out = P.starmap(_one, [(cand, name, None if name in PB.DIALS else {k: v for k, v in D_.items() if k != 'force'}) for name, D_ in todo.items()]) if todo else []
    for f in glob.glob('/tmp/wheel_lb_*_w*.sqlite*'):   # worker caches are throw-away
        try: os.remove(f)
        except OSError: pass
    res = {**reuse, **dict(out)}
    for name in dict(out):   # remember what each fresh breath depended on
        r_ = res[name]
        if 'error' in r_: continue
        lz = sorted({t['lens'] for t in r_.get('inside_out_up', []) + r_.get('inside_out_down', [])})
        ST[f'breath|{cand}|{name}'] = dict(sig=Q.sig(g, [l for l in lz if ':' in l], name + repr(dials[name].get('box')) + repr(dials[name].get('centre'))))
    Q.save(ST); json.dump(res, open(os.path.join(HERE, 'cloud_runs', f'C158_breath_{cand}.json'), 'w'), indent=1, default=float)
    md = [f'# Breath of every open dial — `{cand}` ({time.strftime("%Y-%m-%d %H:%M")}, {len(dials)} dials, {len(reuse)} reused (nothing upstream moved), {time.time() - t0:.0f} s)', '',
          '| dial | role | centre | centre on best? | best islands | walls walking out (down / up) |', '|---|---|---|---|---|---|']
    for name, r in res.items():
        if 'error' in r: md.append(f'| {name} | | | | | ERROR {r["error"]} |'); continue
        f = lambda T: ', '.join(f"{t['at']:.3g} {t['lens'].split(':')[1]} {t['frm']}->{t['to']}" for t in T[:3]) or '—'
        md.append(f"| {name} | {dials[name]['label']}{' (quiet)' if r.get('quiet') else ''} | {r['centre']:.4g} | {'yes' if r['centre_on_best'] else '**no**'} | {'; '.join(f'{a:.3g}..{b:.3g}' for a, b in r['islands'])} | {f(r['inside_out_down'])} / {f(r['inside_out_up'])} |")
    off = [n for n, r in res.items() if 'error' not in r and not r['centre_on_best']]
    md += ['', f'Dials whose current value is NOT on the best island (the engine says move them): {off or "none"}',
           f'Dials with more than one best island (a second home): {[n for n, r in res.items() if len(r.get("islands", [])) > 1]}']
    open(os.path.join(HERE, 'cloud_runs', f'C158_BREATH_{cand}.md'), 'w').write('\n'.join(md)); return res, off
def refresh(cand):
    for cmd in (['python', 'scanner.py', cand], ['python', 'gates.py', cand], ['python', 'gapmap.py', cand]):
        subprocess.run(cmd, cwd=HERE, capture_output=True, timeout=3600)
def push(cands):
    for f in ('protonbreath.py', 'breathe_all.py', 'live_board.py', 'breath.py', 'wheel_config.json', 'scanner.py'): shutil.copy(os.path.join(HERE, f), W)
    for c in cands:
        for f in (f'gates_{c}.json', f'gapmap_{c}.json'):
            if os.path.exists(os.path.join(HERE, f)): shutil.copy(os.path.join(HERE, f), W)
        for f in (f'C158_breath_{c}.json', f'C158_BREATH_{c}.md', f'SCAN_{c}.json'):
            if os.path.exists(os.path.join(HERE, 'cloud_runs', f)): shutil.copy(os.path.join(HERE, 'cloud_runs', f), os.path.join(W, 'cloud_runs'))
    msg = 'C158 engine breath: every open dial breathed both ways on ' + ', '.join(cands) + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_014Gbsth7Kn7cRs6vXUNydr4'
    subprocess.run(['git', 'add', '-A', 'cubemind_jobs/wheels'], cwd=REPO); subprocess.run(['git', 'commit', '-qm', msg], cwd=REPO); subprocess.run(['git', 'push', '-q', 'origin', 'cloud-C58-C60'], cwd=REPO)
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; cands = args or live_cands()
    for c in cands:
        res, off = run(c); refresh(c); print(f'{c}: {len(res)} dials breathed; off-best: {off}', flush=True)
    if '--push' in sys.argv: push(cands)
    print('DONE', flush=True)
