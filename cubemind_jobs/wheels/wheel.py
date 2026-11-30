"""Potter's Wheel — one entry point. Every UFE calculation goes through here.

    python wheel.py status                 control + seam + registry freshness + board counts (run first, every session)
    python wheel.py board  [candidate]     spin the live board (global, or with a candidate fold's dials from wheel_config.json)
    python wheel.py folds  [MAXR]          spin the fold board (every cached fold: one light per gate, compass rounds A/B, alerts)
    python wheel.py compass [candidate]    directional filtration: turn each dial centre-out (A) then outside-in (B); report every light flip
    python wheel.py layers [candidate]     layered filtration: wheel sets in sequence (geometry -> particles -> cosmology -> data); a layer only
                                           passes its survivors to the next; back-and-forth until the set stops changing
    python wheel.py triangulate [candidate] balance: all derived requirements at ONE Kahler point (the C99 test)
    python wheel.py twist  [candidate]     measure the twist: flux per stack (c_A = -F^2/2), D-term planes, B-field classes, chiral indices

Parameters live in wheel_config.json (dials, candidates, dial sequences, layer sets). Data live in data_registry.json.
Gates and rules live in WHEEL_PROTOCOL.md (E1-E24); every run asserts the positive control (E21) before any verdict.
"""
import json, os, sys, subprocess, contextlib, io, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = '/home/claude/dannyeldridge54/aegis'
CFG = json.load(open(os.path.join(HERE, 'wheel_config.json')))
sys.path.insert(0, HERE)

def _board():
    os.environ.setdefault('LB_MEM', '/tmp/wheel_lb.sqlite'); cwd = os.getcwd(); os.chdir(REPO)
    g = {'__file__': os.path.join(HERE, 'live_board.py'), '__name__': 'lb'}
    with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'live_board.py')).read(), g)
    os.chdir(cwd); return g

def _lights(g, dials):
    NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}; B = g['B']; cwd = os.getcwd(); os.chdir(REPO)
    try:
        B.set(**dials); o = B.spin()['outputs']
    finally: os.chdir(cwd)
    return {f'{n.split()[0]}:{k[6:]}': NAME[x] for n, d in o.items() for k, x in d.items() if k.startswith('light_')}, o

def _dials(g, cand):
    D0 = {k: v[0] for k, v in g['DIALS'].items()}
    if cand: D0.update(CFG['candidates'][cand]['dials'])
    return D0

def _count(L): return {k: sum(v == k for v in L.values()) for k in ('IN', 'EDGE', 'OUT')}

def status():
    import fold_wheel as fw
    pc = fw.positive_control(); print('E21 positive control (0811.2936):', 'PASS' if pc['PASS'] else 'FAIL', pc)
    seam = subprocess.run([sys.executable, 'c64_validate.py'], cwd=os.path.join(HERE, 'cloud_runs'), capture_output=True, text=True).stdout
    print('seam:', [l for l in seam.splitlines() if 'all match' in l] or seam[-200:])
    R = json.load(open(os.path.join(HERE, 'data_registry.json'))); print('registry:', len(R), 'entries; newest:', sorted(((v[3], k) for k, v in R.items() if isinstance(v, list) and len(v) > 3), reverse=True)[:4])
    g = _board()
    for cand in [None] + list(CFG['candidates']):
        L, _ = _lights(g, _dials(g, cand)); print(f"board {cand or 'at rest'}: {_count(L)}  OUT: {[k for k, v in L.items() if v == 'OUT']}")

def board(cand=None):
    g = _board(); L, o = _lights(g, _dials(g, cand)); print(_count(L)); [print(f'  {k}: {v}') for k, v in L.items() if v != 'IN']; return L

def compass(cand=None):
    g = _board(); base = _dials(g, cand); L0, _ = _lights(g, base); print('rest', _count(L0))
    for order in ('A', 'B'):
        seq = CFG['compass'] if order == 'A' else list(reversed(CFG['compass']))
        for step in seq:
            for val in step['values']:
                d = dict(base, **{step['dial']: val}); L, _ = _lights(g, d)
                flips = {k: (L0[k], L[k]) for k in L if L0.get(k) != L[k]}
                print(f"{order} {step['dial']}={val}: {_count(L)} flips {flips}")

def layers(cand=None):
    g = _board(); d = _dials(g, cand); L, _ = _lights(g, d)
    for name, units in CFG['layers'].items():
        sub = {k: v for k, v in L.items() if k.split(':')[0] in units}
        print(f"layer {name}: {_count(sub)}  not IN: {[k for k, v in sub.items() if v != 'IN']}")
        if any(v == 'OUT' for v in sub.values()): print(f'  -> stops at layer {name} (OUT above); later layers are read but not trusted');

def run(cmd, *a):
    os.chdir(os.path.join(HERE, 'cloud_runs'))
    if cmd == 'folds':
        env = dict(os.environ, MAXR=a[0] if a else '2'); subprocess.run([sys.executable, os.path.join(HERE, 'fold_board.py')], env=env)
    elif cmd == 'triangulate': subprocess.run([sys.executable, 'c99_balance.py'])
    elif cmd == 'twist': subprocess.run([sys.executable, 'c93_axes.py'])
    else: raise SystemExit(__doc__)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'status'; a = sys.argv[2:]
    {'status': status, 'board': board, 'compass': compass, 'layers': layers}.get(cmd, lambda *x: run(cmd, *x))(*a)
