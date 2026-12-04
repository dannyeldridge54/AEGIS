"""Potter's Wheel — one entry point. Every UFE calculation goes through here.

    python wheel.py status                 control + seam + registry freshness + board counts (run first, every session)
    python wheel.py board  [candidate]     spin the live board (global, or with a candidate fold's dials from wheel_config.json)
    python wheel.py folds  [MAXR]          spin the fold board (every cached fold: one light per gate, compass rounds A/B, alerts)
    python wheel.py compass [candidate]    directional filtration: turn each dial centre-out (A) then outside-in (B); report every light flip
    python wheel.py layers [candidate]     layered filtration: wheel sets in sequence (geometry -> particles -> cosmology -> data); a layer only
                                           passes its survivors to the next; back-and-forth until the set stops changing
    python wheel.py triangulate [candidate] balance: all derived requirements at ONE Kahler point (the C99 test)
    python wheel.py cycle  [candidate]     nested wheels: outer layer spins first -> centre turns and flips -> the flip drives the layers back out
    python wheel.py breathe [candidate]    whole field at once, breathing in and out: coherence radius + per-dial resonance radii
    python wheel.py gps                    multi-anchor triangulation: every rung from several strands at once, ONE Kahler point, leave-one-out names the culprit anchor
    python wheel.py helix                  three strands (particles / geometry / cosmology) measuring the same rungs, centre flip of the lead strand
    python wheel.py seeds  [candidate]     wheels started at every corner, every axis end and the centre; local descent from each; distinct basins
    python wheel.py goalposts [candidate]  every goalpost with its live lights, kind of work and next action (open ones first)
    python wheel.py field <candidate>      the field mirror: geometry sources -> master choices -> strings -> every lens at once -> collection + ledger
    python wheel.py twist  [candidate]     measure the twist: flux per stack (c_A = -F^2/2), D-term planes, B-field classes, chiral indices

Parameters live in wheel_config.json (dials, candidates, dial sequences, layer sets). Data live in data_registry.json.
Gates and rules live in WHEEL_PROTOCOL.md (E1-E24); every run asserts the positive control (E21) before any verdict.
"""
import json, os, sys, subprocess, contextlib, io, math, time
HERE = os.path.dirname(os.path.abspath(__file__))
# portable: AEGIS_REPO env, else the repo that contains this folder (cubemind_jobs/wheels), else the cloud path
_up = os.path.abspath(os.path.join(HERE, '..', '..'))
REPO = os.environ.get('AEGIS_REPO') or (_up if os.path.isdir(os.path.join(_up, 'tools', 'rings')) else '/home/claude/dannyeldridge54/aegis')
CFG = json.load(open(os.path.join(HERE, 'wheel_config.json')))
sys.path.insert(0, HERE)

if __name__ == '__main__': sys.modules.setdefault('wheel', sys.modules[__name__])   # C141: field.py's 'import wheel' must reuse this instance
_BOARD = {}
def _board():
    if 'g' in _BOARD: return _BOARD['g']      # C141: one board per process (a second instance locked the memory database)
    # C138: memory keyed to a fingerprint of every data file and lens module the board reads, so a data or code change can never replay a stale result
    import hashlib, glob as _g
    fp = hashlib.sha1()
    for f in sorted([os.path.join(HERE, 'data_registry.json'), os.path.join(HERE, 'wheel_config.json')] + _g.glob(os.path.join(HERE, '*.py')) + [os.path.join(HERE, 'cloud_runs', f) for f in ('C114_fermion.json', 'C119_breath.json', 'C123_slits.json', 'C125_observer.json', 'C130_bounce.json', 'C131_de_pingpong.json', 'C128_sound_quiver_mirror.json', 'C129_interlace.json')]):   # C168: only result files a unit READS as input (results written each pass no longer reset the cache)
        if '_pre_' in f: continue
        try: fp.update(open(f, 'rb').read())
        except Exception: pass
    if not os.environ.get('LB_MEM_FIXED'): os.environ['LB_MEM'] = os.path.join(__import__('tempfile').gettempdir(), f'wheel_lb_{fp.hexdigest()[:16]}{os.environ.get("LB_TRACK", "")}_py{sys.version_info[0]}{sys.version_info[1]}.sqlite')   # C422: one cache per Python version   # C162: one cache per track (no lock fights)
    cwd = os.getcwd(); os.chdir(REPO)
    g = {'__file__': os.path.join(HERE, 'live_board.py'), '__name__': 'lb'}
    with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'live_board.py'), encoding='utf-8').read(), g)   # C423: UTF-8 always (Python 3.12 on Windows reads cp1252 otherwise)
    os.chdir(cwd); _BOARD['g'] = g; return g

def _lights(g, dials):
    NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}; B = g['B']; cwd = os.getcwd(); os.chdir(REPO)
    try:
        if not hasattr(B, '_values0'): B._values0 = dict(B.values)   # C161 teething: the board's own starting values
        B.values = dict(B._values0); B.set(**dials); o = B.spin()['outputs']   # no dial leaks from one candidate (or pulse) into the next
    finally: os.chdir(cwd)
    return {f'{n.split()[0]}:{k[6:]}': NAME[x] for n, d in o.items() for k, x in d.items() if k.startswith('light_')}, o

def _dials(g, cand):
    D0 = {k: v[0] for k, v in g['DIALS'].items()}
    if cand: D0.update(CFG['candidates'][cand]['dials'])
    return D0

def _count(L):   # C161: knob units are turned, not counted
    ku = tuple(u + ':' for u in CFG.get('knob_units', [])); return {k: sum(v == k for kk, v in L.items() if not kk.startswith(ku)) for k in ('IN', 'EDGE', 'OUT')}

def status():
    import fold_wheel as fw
    pc = fw.positive_control(); print('E21 positive control (0811.2936):', 'PASS' if pc['PASS'] else 'FAIL', pc)
    seam = subprocess.run([sys.executable, 'c64_validate.py'], cwd=os.path.join(HERE, 'cloud_runs'), capture_output=True, text=True).stdout
    print('seam:', [l for l in seam.splitlines() if 'all match' in l] or seam[-200:])
    R = json.load(open(os.path.join(HERE, 'data_registry.json'))); print('registry:', len(R), 'entries; newest:', sorted(((v[3], k) for k, v in R.items() if isinstance(v, list) and len(v) > 3), reverse=True)[:4])
    g = _board()
    for cand in [None] + list(CFG['candidates']):
        C_ = CFG['candidates'].get(cand, {}) if cand else {}
        if C_.get('superseded_by'): continue
        if C_.get('field'):      # C141: field candidates spin through the field mirror (sources -> strings), not hand-set dials
            import field as FD_; L = FD_.spin_field(cand, quiet=True)['L']; print(f"field {cand}: {_count(L)}  OUT: {[k for k, v in L.items() if v == 'OUT']}"); continue
        if cand and 'dials' not in C_: continue
        L, _ = _lights(g, _dials(g, cand)); print(f"board {cand or 'at rest'}: {_count(L)}  OUT: {[k for k, v in L.items() if v == 'OUT']}")

def board(cand=None):
    g = _board(); L, o = _lights(g, _dials(g, cand)); print(_count(L)); [print(f'  {k}: {v}') for k, v in L.items() if v != 'IN']; return L

def _fast_lights(g, d, last):
    import wheel_engine as WE
    NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}; B = g['B']; cwd = os.getcwd(); os.chdir(REPO)
    try:
        B.set(**d); done, last, fired = WE.spin_changed(B, last)
    finally: os.chdir(cwd)
    L = {f'{n.split()[0]}:{k[6:]}': NAME[x] for n, dd in done.items() for k, x in dd.items() if k.startswith('light_') and x in NAME}
    return L, last, fired

def _score(L, units=None):
    sel = {k: v for k, v in L.items() if units is None or k.split(':')[0] in units}
    return 4*sum(v == 'OUT' for v in sel.values()) + sum(v == 'EDGE' for v in sel.values())

def cycle(cand=None):
    """Nested wheels (Danny, 30 Nov): the OUTER wheel spins first and passes inward to the CENTRE; the centre turns and FLIPS (wall crossing / flop /
    candidate phase); the flip then drives the wheels back outward. Each layer turns only its own dials (config cycle.layer_dials) to lower its own
    OUT/EDGE score; spin_changed re-fires only the wheels a move reaches. Repeats until a full in-out cycle changes nothing."""
    C = CFG['cycle']; g = _board(); d = _dials(g, cand); last = {}; L, last, _ = _fast_lights(g, d, last)
    print('start', _count(L)); order = C['layers_out_in']; hist = []
    for it in range(C.get('max_cycles', 4)):
        changed = False
        for phase, seq in (('in', order[:-1]), ('centre', [order[-1]]), ('out', list(reversed(order[:-1])))):
            for layer in seq:
                units = CFG['layers'][layer]; moves = C['layer_dials'].get(layer, {})
                if phase == 'centre': opts = [dict(f) for f in C['flips']]
                else: opts = [{k: v} for k, vals in moves.items() for v in vals]
                base_score = _score(L, units); best = (base_score, None, L)
                for o in opts:
                    try: Lt, last, fired = _fast_lights(g, dict(d, **o), last)
                    except (ValueError, ZeroDivisionError, OverflowError) as ex:
                        print(f'  {layer} option {o}: the engine breaks ({type(ex).__name__}) -> OUT'); continue
                    sc = _score(Lt, units) + 0.25*_score(Lt)            # own layer first, whole board as tie-break
                    if sc < best[0] - 1e-9: best = (sc, o, Lt)
                if best[1] is not None:
                    d.update(best[1]); L = best[2]; changed = True
                    print(f'cycle {it} {phase:6s} {layer:10s} -> {best[1]}  board {_count(L)}')
        hist.append(_count(L))
        if not changed: print('leveled after', it + 1, 'cycles'); break
    print('final', _count(L), 'OUT:', [k for k, v in L.items() if v == 'OUT']); return d, L

def breathe(cand=None, dials=None):
    """Breathing scan (Danny, 30 Nov): the WHOLE board at once, resonating in and out around the candidate's rest point.
    1) cohesive breath: every continuous dial scaled together by (1 - a) (inhale) and (1 + a) (exhale), a = 2%, 5%, 10%, 20%, 50%, 100%;
       reports how far the whole field can breathe before any light flips (the board's coherence radius).
    2) per-dial breath: each dial alone, in and out, until its first light flip -> the 'resonance radius' of every dial (small = the field is tuned there,
       large = slack). Ranks where the field is stiff and where it is loose. Runs on spin_changed (only touched wheels re-fire)."""
    g = _board(); base = _dials(g, cand); last = {}; L0, last, _ = _fast_lights(g, base, last)
    amps = [0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
    cont = [k for k, v in base.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 and k in (dials or CFG.get('breathe_dials', base.keys()))]
    def flips(L): return {k: (L0[k], L[k]) for k in L0 if k in L and L0[k] != L[k]}
    print('rest', _count(L0), '| breathing', len(cont), 'dials')
    coh = None
    for a in amps:
        for sgn, nm in ((-1, 'in'), (1, 'out')):
            d = {k: (base[k]*(1 + sgn*a) if k in cont else base[k]) for k in base}
            try: L, last, _ = _fast_lights(g, d, last)
            except Exception as ex: print(f'  cohesive {nm} {a:.0%}: engine breaks ({type(ex).__name__})'); coh = coh or a; continue
            f = flips(L)
            if f and coh is None: coh = a
            print(f'  cohesive {nm:3s} {a:5.0%}: {_count(L)}  flips {len(f)} {list(f)[:4]}')
    print('coherence radius (first flip of the whole field):', coh)
    res = {}
    for k in cont:
        r = None
        for a in amps:
            for sgn in (-1, 1):
                try: L, last, _ = _fast_lights(g, dict(base, **{k: base[k]*(1 + sgn*a)}), last)
                except Exception: r = r or (a, 'engine'); continue
                f = flips(L)
                if f and r is None: r = (a, ('in' if sgn < 0 else 'out'), list(f)[:3])
            if r: break
        res[k] = r
    stiff = sorted([(v[0], k, v[1:]) for k, v in res.items() if v], key=lambda t: t[0])
    print('resonance radii (stiffest first):'); [print(f'  {k:22s} {a:5.0%} {rest}') for a, k, rest in stiff[:15]]
    print('slack dials (no flip up to 100%):', [k for k, v in res.items() if not v][:30])
    return coh, res

def seeds(cand=None):
    """Start wheels at all the ends and the centre (Danny, 30 Nov): for every seed axis (config seed_axes: [lo, hi, 'log'|'lin']) seeds sit at each
    corner of the box, at both ends of every axis (others centred), and at the centre; from each seed a local descent turns one axis at a time
    (x/÷ step, halving) to lower the board score (4 OUT + EDGE); distinct end points = the basins. Derived couplings are re-derived at every point
    (cfg derive: m32 from the fibre branch)."""
    import itertools, math as _m
    g = _board(); base = _dials(g, cand); ax = CFG['seed_axes']; names = list(ax); last = {}
    def val(k, u):
        lo, hi, sc = ax[k]; return lo*(hi/lo)**u if sc == 'log' else lo + u*(hi - lo)
    def derived(d):
        d = dict(d)
        if CFG['candidates'].get(cand, {}).get('derive') == 'fibre_m32':
            N = d.get('N_e_fibre', 58); ns = 0.970 + ((1 - 2/N - 9/N**2) - (1 - 2/58 - 9/58**2)); eps = 6*(ns - 1)**2/16
            V0 = 24*_m.pi**2*eps*__import__('regcache').load()['A_s'][0]; W0 = _m.sqrt(V0*d['Vol']**(10/3)/d.get('C_loop', 1.0))
            d['m32'] = _m.sqrt(0.38/(8*_m.pi))*W0*2.435e18/d['Vol']
            d['chi'] = 24.0*d['Vol']/2.055e4
        return d
    def score(u):
        nonlocal last
        d = derived(dict(base, **{k: val(k, u[k]) for k in names}))
        try: L, last, _ = _fast_lights(g, d, last)
        except Exception: return 1e9, None
        return _score(L), L
    S = [dict(zip(names, c)) for c in itertools.product((0.0, 1.0), repeat=len(names))]
    S += [dict({k: 0.5 for k in names}, **{a: e}) for a in names for e in (0.0, 1.0)] + [{k: 0.5 for k in names}]
    ends = []
    for s0 in S:
        u = dict(s0); f, L = score(u); step = 0.25
        while step > 0.02:
            moved = False
            for k in names:
                for dlt in (step, -step):
                    v = dict(u); v[k] = min(1.0, max(0.0, u[k] + dlt)); fv, Lv = score(v)
                    if fv < f - 1e-9: u, f, L, moved = v, fv, Lv, True
            if not moved: step /= 2
        ends.append((f, tuple(round(u[k], 2) for k in names), _count(L) if L else None, [x for x, y in (L or {}).items() if y == 'OUT']))
    ends.sort(key=lambda t: t[0]); seen = set()
    print('seeds', len(S), 'axes', names)
    for f, u, c, outs in ends:
        if u in seen: continue
        seen.add(u); print(f'  basin score {f:6.1f}  at ' + ', '.join(f'{k}={val(k, x):.3g}' for k, x in zip(names, u)) + f'  {c}  OUT {outs}')
    return ends

def goalposts(cand=None):
    """Every goalpost with its live lights for a candidate, the kind of work that closes it, and the next action (open ones first)."""
    G = json.load(open(os.path.join(HERE, 'goalposts.json')))['goalposts']; g = _board(); d = _dials(g, cand)
    if CFG['candidates'].get(cand, {}).get('derive') == 'fibre_m32':
        import math as _m
        N = d.get('N_e_fibre', 58); ns = 0.970 + ((1 - 2/N - 9/N**2) - (1 - 2/58 - 9/58**2)); eps = 6*(ns - 1)**2/16; V0 = 24*_m.pi**2*eps*__import__('regcache').load()['A_s'][0]
        W0 = _m.sqrt(V0*d['Vol']**(10/3)/d.get('C_loop', 1.0)); d['m32'] = _m.sqrt(0.38/(8*_m.pi))*W0*2.435e18/d['Vol']; d['chi'] = 24.0*d['Vol']/2.055e4
    L, _ = _lights(g, d); rank = {'OUT': 0, 'EDGE': 1, 'IN': 2}
    rows = []
    for gp in G:
        ls = {x: L.get(x, '-') for x in gp['lights']}; worst = min((rank.get(v, 3) for v in ls.values()), default=3)
        rows.append((worst, gp['id'], gp['name'], gp['kind'], ls, gp['next']))
    rows.sort(key=lambda t: (t[0], t[1])); st = {0: 'OUT', 1: 'EDGE', 2: 'IN', 3: '-'}
    print(f'board {_count(L)}  ({cand or "rest"})')
    for w, i, n, k, ls, nx in rows: print(f'  {st[w]:4s} {i} {n:38s} [{k:6s}] {nx}')
    return rows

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
    elif cmd == 'compose': subprocess.run([sys.executable, os.path.join(HERE, 'composer.py')] + list(a))   # the composer (C229)
    elif cmd == 'triangulate': subprocess.run([sys.executable, 'c99_balance.py'])
    elif cmd == 'twist': subprocess.run([sys.executable, 'c93_axes.py'])
    elif cmd == 'gps': subprocess.run([sys.executable, os.path.join(HERE, 'gps.py')], env=dict(os.environ, JOINT='1'))
    elif cmd == 'field': subprocess.run([sys.executable, os.path.join(HERE, 'field.py')] + list(a))
    elif cmd == 'eft': subprocess.run([sys.executable, os.path.join(HERE, 'eft_stage.py')] + list(a))   # C436: quantify the unsolved the standard way (EFT Lambda, tensions, series)
    elif cmd == 'prize': subprocess.run([sys.executable, os.path.join(HERE, 'prize_fold.py')] + list(a))   # C435: Millennium stress test of the fold
    elif cmd == 'fold': subprocess.run([sys.executable, os.path.join(HERE, 'fold_in.py')] + list(a))   # C434: margin laws, quadratization, theory fold-in ('fold theory "lhs = rhs"')
    elif cmd == 'foldloop': subprocess.run([sys.executable, os.path.join(HERE, 'foldloop.py')] + list(a))   # C437: fold in -> lens -> fit -> derive ticket -> perturb -> fold back, every failing light (or the named ones)
    elif cmd == 'foldconflict': subprocess.run([sys.executable, os.path.join(HERE, 'conflictfold.py')] + list(a))   # C438: every conflict compiled (target + broken set) and folded; run after foldloop
    elif cmd == 'simplifold': subprocess.run([sys.executable, os.path.join(HERE, 'simplifold.py')] + list(a))   # C442: residue -> hubs + ingredients; moves -> sectors (last fold stage)
    elif cmd == 'pairpress': subprocess.run([sys.executable, os.path.join(HERE, 'pairpress.py')] + list(a))   # C440: two-input presses alternated with single presses to null
    elif cmd == 'foldpatch': subprocess.run([sys.executable, os.path.join(HERE, 'patchfold.py')] + list(a))   # C443: fold a candidate term (patch module) into its unit, score on the board, vacua, perturbations
    elif cmd == 'cubefold': subprocess.run([sys.executable, os.path.join(HERE, 'cubefold.py')] + list(a))   # C445: 9-cell cube (epoch x sector), split, fold each cell, fold back
    elif cmd == 'web': subprocess.run([sys.executable, os.path.join(HERE, 'nodeweb.py')] + list(a))   # C446: every node with rings 1-9, two-way messages, polar tension, fold at every failing node
    elif cmd == 'domain': subprocess.run([sys.executable, os.path.join(HERE, 'domainrun.py')] + list(a))   # C447: any domain pack through the fold stages (packs/: chem_arrhenius, med_pk, cs_queue)
    elif cmd == 'nodeslot': subprocess.run([sys.executable, os.path.join(HERE, 'nodeslot.py')] + list(a))   # C449: each node folds its missing term into itself (node-local factor slots)
    elif cmd == 'nodedials': subprocess.run([sys.executable, os.path.join(HERE, 'node_dials.py')] + list(a))   # C436: each failing node's own inputs
    elif cmd == 'nodes':   # C432-C434 in one pass: stations (+ twist rings) -> centre solver -> fold-in
        for m in ('node_station.py', 'centre_solver.py', 'fold_in.py', 'eft_stage.py'): subprocess.run([sys.executable, os.path.join(HERE, m)])   # C436: EFT stage last
        subprocess.run([sys.executable, os.path.join(HERE, 'prize_fold.py'), 'quick'])   # C439: teeth + Beal + Collatz (full Millennium run: wheel.py prize)
    elif cmd == 'centre': subprocess.run([sys.executable, os.path.join(HERE, 'centre_solver.py')] + list(a))   # C433: centre-out solver + fourth-dial spec
    elif cmd == 'stations': subprocess.run([sys.executable, os.path.join(HERE, 'node_station.py')] + list(a))   # C432: every node a filtration station + twist ring
    elif cmd == 'run': subprocess.run([sys.executable, os.path.join(HERE, 'run_all.py')] + list(a))
    elif cmd in ('joint', 'live', 'fermion', 'scanner', 'particles', 'breath', 'chronometer', 'dpquiver', 'dpsuper', 'sound', 'interlace', 'breath', 'song', 'gaps', 'calc', 'controls', 'compass_field', 'thread', 'dimer', 'equation', 'gates', 'boltz'): subprocess.run([sys.executable, os.path.join(HERE, cmd + '.py')] + list(a))
    elif cmd == 'helix': subprocess.run([sys.executable, os.path.join(HERE, 'helix.py')])
    else: raise SystemExit(__doc__)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'status'; a = sys.argv[2:]
    {'status': status, 'board': board, 'compass': compass, 'layers': layers, 'cycle': cycle, 'breathe': breathe, 'seeds': seeds, 'goalposts': goalposts}.get(cmd, lambda *x: run(cmd, *x))(*a)
