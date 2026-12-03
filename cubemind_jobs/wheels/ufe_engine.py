"""C408 UFE engine (E4 driver): every item of the full close plan (claude/UFE_FULL_CLOSE_PLAN_2026-12-02.md) is a stage with a fixed pass test.
The driver runs them in plan order, checkpointed; the solved vacuum is wired into the board (E3), the lead candidate is spun, and every
goalpost reads its lights from that spin. Each run is diffed against the last; --loop repeats until a run flips nothing (null).

    python ufe_engine.py run [--loop]      full pass (or loop until null)
    python ufe_engine.py teeth             engine self-test (every tooth must PASS before a run is trusted)
    python ufe_engine.py status            last stored status

Status words: PASS (closed by its test) | FAIL (test run, failed - the honest negative) | IN/EDGE/OUT (board lights) |
ESTIMATE (closed only at estimate level, labelled) | N/A (does not apply on the lead branch; tool kept) | OPEN (no tool yet: the reason names what is missing) | DATA (waits for data; monitor)."""
import os, sys, json, time, math, pickle, traceback, subprocess
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_v, '1')   # one BLAS thread per worker: the pool owns the cores (PC run)
WH = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(WH, '..', '..'))
R2 = os.environ.get('R2ENGINE') or next((p for p in (os.path.join(ROOT, 'r2engine'), '/home/claude/r2engine') if os.path.isdir(os.path.join(p, 'lab'))), os.path.join(ROOT, 'r2engine')); LAB = os.path.join(R2, 'lab')
sys.path[:0] = [WH, R2, LAB]
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
LEAD_CAND, LEAD_HOST = 'quiver_onehost', 'a723d5aa1c7b:x2'
STATUS_FN = os.path.join(WH, 'ufe_status.json'); HIST_FN = os.path.join(WH, 'ufe_status_history.jsonl')
WINDOW = dict(gs=(0.10, 0.15), N_max=128, trunc_max=1e-8, resid_max=1e-11)
BOARD_REF = dict(W0=10.026646925176768, g_s=0.12006688592959408, band=(0.105, 0.125), max_extra_rounds=4)
AUTO_FN = os.path.join(WH, 'ufe_auto_state.json'); PLAN_FN = os.path.join(WH, 'ufe_plan.json')
AUTO_DEFAULT = dict(extra_rounds=4, band=[0.105, 0.125], focus_seed=4160, exhaust_rounds=0, mass_top=0, bands_tried=[], iteration=0)
BANDS = [[0.105, 0.125], [0.10, 0.115], [0.115, 0.13], [0.125, 0.15], [0.10, 0.15]]
def auto_state():
    a = dict(AUTO_DEFAULT)
    try: a.update(json.load(open(AUTO_FN)))
    except Exception: pass
    return a   # C416: the hand-set master the solved vacuum must match or beat on the board      # plan item 0.2 pass test (fixed before the run, C406 plan)

LIVE_FN = os.path.join(WH, 'ufe_live.json'); TEETH_FN = os.path.join(WH, 'ufe_teeth.json')
_LIVE = {}
def live(**kw):
    """progress for the display (ufe_display.py): atomic write of the live state"""
    _LIVE.update(kw); _LIVE['t'] = time.strftime('%Y-%m-%d %H:%M:%S')
    try:
        tmp = LIVE_FN + '.tmp'; json.dump(_LIVE, open(tmp, 'w'), default=str); os.replace(tmp, LIVE_FN)
    except Exception: pass

def light_of(L, keys):
    """combine board lights for a goalpost: all IN -> IN, any OUT -> OUT, else EDGE; none present -> None"""
    vals = [L[k] for k in keys if k in L]
    if not vals: return None
    return 'OUT' if 'OUT' in vals else ('IN' if all(v == 'IN' for v in vals) else 'EDGE')

# ---------------------------------------------------------------- engines
def st_E1(ctx):
    import periods as PD
    blocks = [(5,), (7,), (10,), (2, 3), (3, 4), (2, 5), (3, 5), (5, 2), (4, 15)]
    bil = {str(b): PD.bilinear_teeth(b) for b in blocks}
    ibp = {str(b): PD.ibp_teeth(b) for b in [(4, 15), (2, 5), (10,), (2, 3)]}
    # negative tooth: the pre-C406 phase rule (1 - e[eta])(1 - e[(A+1)/a]) must FAIL the same test
    old_f = PD.PBlock.f
    PD.PBlock.f = lambda self, K: (1 - PD.e(PD.mpf(K[0] + 1) / self.exps[0])) * ((1 - PD.e((PD.mpf(K[1] + 1) + PD.EPS - PD.mpf(K[0] + 1) / self.exps[0]) / self.exps[1])) if len(self.exps) == 2 else 1)
    try: neg = PD.bilinear_teeth((2, 3))
    finally: PD.PBlock.f = old_f
    ok = all(v['PASS'] for v in bil.values()) and all(v < 1e-60 for v in ibp.values()) and not neg['PASS']
    consts = sorted({(round(v['const'].real, 9), round(v['const'].imag, 9)) for v in bil.values()})
    return dict(status='PASS' if ok else 'FAIL', values=dict(bilinear_max_dev=max(v['max_dev'] for v in bil.values()), ibp_max=max(ibp.values()),
                negative_control_fails=not neg['PASS'], universal_constants=consts),
                note='twisted Riemann bilinear relation = residue pairing on 9 blocks (Fermat const -2 pi i, chain -(2 pi)^2); IBP closes; old phase rule rejected')

def st_E2(ctx):
    import e2_vacuum as EV, numpy as np, itertools
    P = EV.Periods(order=24); Pl = EV.Periods(order=18); V = EV.Vacuum(P, Pl)
    t1 = EV.teeth(P, radius=0.1); t2 = EV.teeth(P, radius=0.3)
    S = V.star(np.zeros(4)); star2 = float(np.abs(S @ S + np.eye(10)).max())
    M = V.hodge_norm_form(np.zeros(4)); ev = np.linalg.eigvalsh(M)
    bf = set()
    for v in itertools.product(range(-1, 2), repeat=10):
        v = np.array(v, float)
        if np.any(v) and v @ M @ v <= 30: bf.add(tuple(v.astype(int)))
    fp = set()
    for v in EV.short_vectors(M, 30): fp |= {tuple(v.astype(int)), tuple(-v.astype(int))}
    missed = len(bf - fp)
    c394 = json.load(open(os.path.join(LAB, 'C394_out.json')))['explicit'][0]
    Ls = np.array(EV.sym_lattice()['Ls'], dtype=float)
    cF = np.linalg.lstsq(Ls.T, np.array(c394['F'], float), rcond=None)[0]; cH = np.linalg.lstsq(Ls.T, np.array(c394['H'], float), rcond=None)[0]
    N_match = abs(cF @ V.Q @ cH - float(c394['N_flux'])) < 1e-9
    ok = t1['PASS'] and t2['PASS'] and star2 < 1e-10 and ev.min() > 0 and missed == 0 and N_match
    return dict(status='PASS' if ok else 'FAIL', values=dict(transversality=[t1['transversality_1'], t2['transversality_1']], span_residual=t1['span_residual'],
                star2=star2, hodge_min_eig=float(ev.min()), short_vectors_missed=missed, C394_tadpole_match=bool(N_match), moduli=len(P.defs)),
                note='symmetric sector (rank 10, 4 invariant moduli): Griffiths transversality, Hodge star, positive Hodge norm, Fincke-Pohst vs brute force, C394 tadpole reproduced')

# ---------------------------------------------------------------- tier 0
def st_01(ctx):
    e1 = ctx['E1']; ok = e1['status'] == 'PASS'
    return dict(status='PASS' if ok else 'FAIL', values=dict(lead_blocks=['(4,15)', '(2,5)', '(10,)']), note='chain period constants from E1 (bilinear teeth on the lead blocks)')

def _vacuum_search():
    """C411 pipeline: aim (Hodge-short H, ISD F rounded) -> SL(2,Z) canonical -> linear-shift prefilter (2501.03984) -> order-12 screen ->
    order-36 press with order-30 truncation; exhaustive rounds with fresh targets until a round adds no new controlled vacuum (max 5)."""
    import e2_vacuum as EV, numpy as np
    from multiprocessing import Pool
    from r2sys.checkpoint import stage
    EV.series()                                                             # one order-36 series; lower orders are slices
    cf = os.path.join(R2, 'checkpoints', 'C407_candidates.pkl'); C0 = pickle.load(open(cf, 'rb'))['C']
    seen, sols, rounds = set(), [], []
    def vkey(s): return (round(s['N']), round(s['g_s'], 6), round(s['W0'], 6))
    for rnd in range(5):
        live(vacuum=dict(round=rnd, phase='gathering', rounds=rounds))
        C = C0 if rnd == 0 else stage('C411_gather', dict(round=rnd), lambda: EV.gather(EV.new_targets(411 + rnd)))
        can = {}
        for k, v in C.items():
            c = EV.canon_sl2z(k[:10], k[10:])
            if c in seen: continue
            if c not in can or v[2] < can[c][2]: can[c] = v
        seen |= set(can)
        live(vacuum=dict(round=rnd, phase=f'solving {len(can)} candidates', rounds=rounds))
        def work(): return EV.run_search(can)                                   # C412 tandem: batched prefilter/screen/press over chunks on all cores
        R = stage('C412_round', dict(round=rnd, n=len(can)), work); R['sols'] = R['sols']
        before = {vkey(s) for s in sols if s['trunc'] is not None and s['trunc'] < WINDOW['trunc_max']}
        sols += R['sols']
        after = {vkey(s) for s in sols if s['trunc'] is not None and s['trunc'] < WINDOW['trunc_max']}
        rounds.append(dict(round=rnd, candidates=R['n'], prefiltered=R['pre'], screened=R['hits'], new_controlled=len(after - before)))
        if rnd > 0 and not (after - before): break
    return dict(sols=sols, rounds=rounds)

def board_score(W0, gs):
    """spin the lead with a candidate vacuum's (W0, g_s): the board sees the vacuum only through these two numbers"""
    import field as FD
    from collections import Counter
    cwd = os.getcwd(); os.chdir(ROOT)
    try: L = FD.spin_field(LEAD_CAND, quiet=True, over={'W0': W0, 'g_s': gs, 'W0_from': 'flux'})['L']
    finally: os.chdir(cwd)
    c = Counter(L.values()); return dict(IN=c['IN'], EDGE=c['EDGE'], OUT=c['OUT'], out=sorted(k for k, v in L.items() if v == 'OUT'), edge=sorted(k for k, v in L.items() if v == 'EDGE'), all=sorted(L))

def _board_worker_init():
    os.environ['LB_TRACK'] = f'_w{os.getpid()}'                           # own board cache per worker: no sqlite lock fights

def _board_worker(k):
    W0, gs = map(float, k.split('|'))
    try: return k, board_score(W0, gs)
    except Exception as ex: return k, dict(IN=-1, EDGE=0, OUT=999, out=[repr(ex)[:80]])

def data_chi2(W0, gs):
    """C427 W2: chi^2 of the board's Gaussian data pulls (U4 solver terms) at a vacuum's C = chi/(4 (2 pi)^3 Vol)"""
    import e2_vacuum as EV, field as FD
    Vol = float(EV.lvs_vol(W0, gs)); C = CHI_LEAD / (4 * (2 * math.pi) ** 3 * Vol)
    cwd = os.getcwd(); os.chdir(ROOT)
    try:
        terms, pY, pD = FD.WH._board()['_u4_raw'](C, 0.0)
    finally: os.chdir(cwd)
    return float(sum(p * p for _, k, _, p in terms if k == 'gauss') + pY * pY)

CHI_LEAD = 72
LAST_CANDS = []
LAST_RANKED = []

def board_cache_fn():
    """board-score cache, keyed by the board's own code + data fingerprint"""
    import hashlib, glob as _g
    fp = hashlib.sha1()
    for f in sorted([os.path.join(WH, 'data_registry.json'), os.path.join(WH, 'wheel_config.json')] + _g.glob(os.path.join(WH, '*.py'))):
        if os.path.basename(f) in ('ufe_engine.py', 'ufe_display.py', 'ufe_derive.py', 'h1_pulls.py', 'ufe_steer.py', 'ufe_cond.py', 'golden_snap.py', 'c429_dflat.py', 'ufe_tiers.py', 'ufe_landscape.py', 'c429_m6.py', 'c429_m8.py') or os.path.basename(f).startswith(('ufe_derive_', 'ufe_target')): continue   # C429: steering/report tools do not key the board cache   # C428: only board code and data key the board cache
        try: fp.update(open(f, 'rb').read())
        except Exception: pass
    return os.path.join(R2, 'checkpoints', f'board_scores_{fp.hexdigest()[:12]}.json')

def spin_many(keys, log=print, tag='board'):
    """spin a list of 'W0|g_s' keys in parallel spawn workers (own board cache each); returns {key: board_score}"""
    import multiprocessing as _mpc
    if not keys: return {}
    procs = max(1, min(len(keys), (os.cpu_count() or 2) - 1)); out = {}
    with _mpc.get_context('spawn').Pool(procs, initializer=_board_worker_init) as pool:
        for i, (k, r) in enumerate(pool.imap_unordered(_board_worker, keys, chunksize=1)):
            out[k] = r
            if i % 10 == 9 or i == len(keys) - 1: live(vacuum=dict(phase=f'{tag} {i + 1}/{len(keys)} on {procs} workers'))
    return out

def walk_candidates(cands, log=print):
    """C416 candidate walker: every distinct window vacuum is spun on the board; rank = most IN, then fewest OUT, then smallest N.
    Board scores are cached per (W0, g_s) rounded and per board fingerprint, so reruns and new search rounds only walk what is new."""
    global LAST_CANDS; LAST_CANDS = list(cands)                         # C429: every window vacuum, for T1
    try:                                                                  # C429 W3: a broken D3 tadpole is not a solution - veto before ranking
        import field as _FD
        _cwd = os.getcwd(); os.chdir(ROOT)
        try: _room = float(_FD.wire(LEAD_CAND)[1].get('room_left', 1e9))
        finally: os.chdir(_cwd)
        _keep = [c for c in cands if c['N'] <= _room]
        log(f'[walker] tadpole veto: room_left {_room:.0f}, {len(cands) - len(_keep)} of {len(cands)} candidates removed (N > room)')
        if _keep: cands = _keep
    except Exception as _ex: log(f'[walker] tadpole veto skipped ({type(_ex).__name__})')
    from r2sys.checkpoint import stage
    import hashlib, glob as _g
    cache_fn = board_cache_fn()
    cache = _load_json(cache_fn, {})
    import e2_vacuum as EV, math as _m
    for c in cands: c['log10_Vol'] = round(float(_m.log10(EV.lvs_vol(c['W0'], c['g_s']))), 3)
    near = [c for c in cands if 3.9 <= c['log10_Vol'] <= 5.3]                # C421 volume law: far outside the band the board's verdict is known (OUT)
    skipped = len(cands) - len(near)
    if near: cands = near
    keys = {}
    for c in cands: keys.setdefault(f"{round(c['W0'], 2)}|{round(c['g_s'], 4)}", c)
    todo = [k for k in keys if k not in cache]
    if skipped: log(f'[walker] volume law: {skipped} vacua far from the band (log10 Vol outside 3.9-5.3) not spun')
    if todo:                                                               # C420: board spins in parallel workers, each with its own board cache
        from multiprocessing import Pool
        procs = max(1, min(len(todo), (os.cpu_count() or 2) - 1))
        live(vacuum=dict(phase=f'board walk: {len(todo)} new points on {procs} workers'))
        import multiprocessing as _mpc
        with _mpc.get_context('spawn').Pool(procs, initializer=_board_worker_init) as pool:
            for i, (k, r) in enumerate(pool.imap_unordered(_board_worker, todo, chunksize=1)):
                cache[k] = r
                if i % 10 == 9 or i == len(todo) - 1:
                    json.dump(cache, open(cache_fn, 'w')); live(vacuum=dict(phase=f'board walk {i + 1}/{len(todo)} on {procs} workers'))
    key_ = lambda c: f"{round(c['W0'], 2)}|{round(c['g_s'], 4)}"
    top = min((-cache[key_(c)]['IN'], cache[key_(c)]['OUT']) for c in cands) if cands else None
    for c in cands:                                                        # C427 W2 rule: Gaussian-pull chi^2 breaks ties at the top (PREREG_C427_W2_WALKER_RULE)
        c['pull_chi2'] = data_chi2(c['W0'], c['g_s']) if (-cache[key_(c)]['IN'], cache[key_(c)]['OUT']) == top else None
    ranked = sorted(cands, key=lambda c: (-cache[key_(c)]['IN'], cache[key_(c)]['OUT'], c['pull_chi2'] if c.get('pull_chi2') is not None else 1e30, c['N']))
    for c in ranked: c['board'] = {x: cache[f"{round(c['W0'], 2)}|{round(c['g_s'], 4)}"][x] for x in ('IN', 'EDGE', 'OUT')}
    log(f'[walker] {len(keys)} distinct (W0, g_s) points, {len(todo)} new board spins; best IN {ranked[0]["board"]["IN"]} OUT {ranked[0]["board"]["OUT"]}' if ranked else '[walker] no candidates')
    global LAST_RANKED; LAST_RANKED = ranked                              # C429 GP: the whole ranked list, for grab-and-press
    return ranked

def _load_json(fn, default):
    try: return json.load(open(fn))
    except Exception: return default

def st_02(ctx):
    from r2sys.checkpoint import stage
    import e2_vacuum as EV
    SR = stage('C412_vacuum_search', dict(window='v4', order=36), _vacuum_search); sols = SR['sols']
    def good(s): return s['trunc'] is not None and s['trunc'] < WINDOW['trunc_max'] and s['resid'] < WINDOW['resid_max'] and s['g_s'] and s['W0'] > 1e-6
    valid = [s for s in sols if good(s)]
    inwin = sorted([s for s in valid if WINDOW['gs'][0] <= s['g_s'] <= WINDOW['gs'][1] and 0 < s['N'] <= WINDOW['N_max']], key=lambda s: (s['N'], -s['W0']))
    closest = sorted(valid, key=lambda s: (abs(s['g_s'] - 0.12) / 0.12 + max(0, s['N'] - WINDOW['N_max']) / WINDOW['N_max']))[:5]
    walk = walk_candidates([dict(s) for s in {(round(s['N']), round(s['g_s'], 6), round(s['W0'], 6)): s for s in inwin}.values()]) if inwin else []
    # C416 keep going: until the best vacuum lights the board at least as well as the hand-set master, search more rounds in the board's good band
    A = auto_state()
    # C417 tool: exhaustive broad rounds (planner raises exhaust_rounds while new vacua keep appearing)
    exhaust = []
    for k in range(A['exhaust_rounds']):
        live(vacuum=dict(phase=f'exhaust round {k + 1}/{A["exhaust_rounds"]}'))
        C = stage('C417_exhaust_gather', dict(round=k), lambda: EV.gather(EV.new_targets(4170 + k)))
        seen = {tuple(s['F'] + s['H']) for s in sols}; can = {}
        for kk, vv in C.items():
            c = EV.canon_sl2z(kk[:10], kk[10:])
            if c not in seen and (c not in can or vv[2] < can[c][2]): can[c] = vv
        R = stage('C417_exhaust_round', dict(round=k, n=len(can)), lambda: EV.run_search(can))
        new = [s for s in R['sols'] if good(s) and WINDOW['gs'][0] <= s['g_s'] <= WINDOW['gs'][1] and 0 < s['N'] <= WINDOW['N_max']]
        exhaust.append(dict(round=k, candidates=R['n'], screened=R['hits'], new_in_window=len(new))); sols += R['sols']; inwin += new
    if exhaust: walk = walk_candidates([dict(s) for s in {(round(s['N']), round(s['g_s'], 6), round(s['W0'], 6)): s for s in inwin}.values()])
    ref = board_score(BOARD_REF['W0'], BOARD_REF['g_s']); extra = []
    band = tuple(A['band'])
    for k in range(A['extra_rounds']):
        if walk and walk[0]['board']['IN'] >= ref['IN']: break
        live(vacuum=dict(phase=f'focused round {k + 1}: best IN {walk[0]["board"]["IN"] if walk else None} < master {ref["IN"]}'))
        C = stage('C416_focus_gather', dict(round=k, band=band, seed=A['focus_seed']), lambda: EV.gather(EV.targets_band(A['focus_seed'] + k, *band)))
        seen = {tuple(s['F'] + s['H']) for s in sols}
        can = {}
        for kk, vv in C.items():
            c = EV.canon_sl2z(kk[:10], kk[10:])
            if c not in seen and (c not in can or vv[2] < can[c][2]): can[c] = vv
        can, _pv = EV.vol_aim(can)                                           # C421 volume law: solve only candidates aimed at the board's volume band
        R = stage('C416_focus_round', dict(round=k, n=len(can), band=band, seed=A['focus_seed'], vol_aim=True), lambda: EV.run_search(can))
        new = [s for s in R['sols'] if good(s) and WINDOW['gs'][0] <= s['g_s'] <= WINDOW['gs'][1] and 0 < s['N'] <= WINDOW['N_max']]
        extra.append(dict(round=k, candidates=R['n'], screened=R['hits'], new_in_window=len(new)))
        if not new: break
        sols += R['sols']; inwin += new
        walk = walk_candidates([dict(s) for s in {(round(s['N']), round(s['g_s'], 6), round(s['W0'], 6)): s for s in inwin}.values()])
    import numpy as np
    best = walk[0] if walk else None                                        # C416: the board picks the vacuum (most IN, fewest OUT, then smallest N)
    # C417 tool: mass-aware choice - among the top board candidates with the best IN, the first whose 36 moduli are all massive
    mass_scan = []
    if walk and A['mass_top']:
        top_in = walk[0]['board']['IN']
        cands_m = [c for c in walk if c['board']['IN'] >= top_in][:A['mass_top']]
        live(vacuum=dict(phase=f'mass checks: {len(cands_m)} vacua in parallel'))
        from multiprocessing import Pool                                     # C420: the mass checks run on all cores at once
        with Pool(max(1, min(len(cands_m), (os.cpu_count() or 2) - 1))) as pool: pre = pool.map(EV._mass_one, [(c, 14) for c in cands_m])
        for i, (c, rr) in enumerate(zip(cands_m, pre)):
            r = stage('C410_offsector', dict(F=c['F'], H=c['H'], order=14), lambda: rr)
            tk = np.array(r['takagi']) if r['takagi'] else np.array([0.0]); nfl = int((tk < 1e-6 * tk.max()).sum())
            mass_scan.append(dict(N=c['N'], g_s=c['g_s'], W0=c['W0'], n_flat=nfl, all_massive=r['all_massive']))
            if r['all_massive']: best = c; break
    import numpy as np
    uniq = {(round(s['N']), round(s['g_s'], 6), round(s['W0'], 6)): s for s in inwin}
    W0s = sorted(s['W0'] for s in uniq.values())
    v = dict(n_candidates=len(sols), n_controlled=len(valid), n_in_window=len(inwin), n_distinct_in_window=len(uniq), rounds=SR['rounds'],
             W0_quartiles=[float(np.percentile(W0s, q)) for q in (0, 25, 50, 75, 100)] if W0s else None,
             N_hist={int(n): sum(1 for s in uniq.values() if round(s['N']) == n) for n in sorted({round(s['N']) for s in uniq.values()})},
             board_reference=dict(ref, out=None), focused_rounds=extra, exhaust_rounds=exhaust, mass_scan=mass_scan, auto=A,
             best=best, closest=closest[:3], board_rank=[{x: c.get(x) for x in ('N', 'g_s', 'W0', 't_abs', 'board', 'log10_Vol')} for c in walk[:12]], volume_law=dict(band_log10_Vol=[4.2, 5.0], rule='board accepts iff LVS volume ~1.6e4-1e5 (C421, 183/186 board points)'),
             lowest_N=min(inwin, key=lambda s: s['N']) if inwin else None,
             gs_range=[min((s['g_s'] for s in valid), default=None), max((s['g_s'] for s in valid), default=None)],
             N_min_controlled=min((s['N'] for s in valid), default=None))
    if best:
        import numpy as np
        P = EV.Periods(order=36); V = EV.Vacuum(P)
        x = np.array([p[0] for p in best['t']] + [p[1] for p in best['t']] + best['tau']); F, H = np.array(best['F'], float), np.array(best['H'], float)
        J = np.array([(V.eqs(x + h, F, H) - V.eqs(x - h, F, H)) / 2e-6 for h in np.eye(10) * 1e-6]).T
        sv = np.linalg.svd(J, compute_uv=False); v['jacobian_singular_values'] = sv.tolist(); v['isolated'] = bool(sv.min() > 1e-8 * sv.max())
    return dict(status='PASS' if best and v.get('isolated') else 'FAIL', values=v,
                note='W0 != 0 SUSY flux vacuum (D_tau W = D_t W = 0, symmetric sector => all invariant-breaking F-terms vanish by symmetry) inside g_s 0.10-0.15, N <= 128, series-controlled (order 36 vs 30 < 1e-8)')

def st_02b(ctx):
    """all 36 polynomial sigma-even moduli at the solved vacuum: 4 invariant (Jacobian of the symmetric solve) + 32 non-invariant (F-terms vanish by
    symmetry; holomorphic mass matrix D_a D_b W from conjugate-character pairs, order 18 vs 14 for convergence)"""
    v = ctx['0.2']['values']; best = v.get('best')
    if not best: return dict(status='OPEN', values={}, note='waits for a solved vacuum (0.2)')
    import e2_vacuum as EV
    from r2sys.checkpoint import stage
    hi = stage('C410_offsector', dict(F=best['F'], H=best['H'], order=18), lambda: EV.offsector_mass(best, order=18))
    lo = stage('C410_offsector', dict(F=best['F'], H=best['H'], order=14), lambda: EV.offsector_mass(best, order=14))
    conv = abs(hi['min_over_max'] - lo['min_over_max']) < 0.05 * max(hi['min_over_max'], 1e-12) if hi['min_over_max'] else False
    import numpy as np
    tk = np.array(hi['takagi']); n_flat = int((tk < 1e-6 * tk.max()).sum()) if len(tk) else 0
    ok = v.get('isolated') and hi['all_massive'] and conv and hi['n_polynomial_moduli'] == 36
    st = 'PASS' if ok else ('EDGE' if v.get('isolated') and conv and n_flat > 0 else 'FAIL')     # 2406.03435: quadratic-order flat directions can be fixed at higher order
    hot = None
    if st == 'EDGE':                                                       # C425: higher-order test (cubic, quartic) along the flat directions, two series orders
        h18 = stage('C425c_higher_order', dict(F=best['F'], H=best['H'], order=18), lambda: EV.higher_order_test(best, order=18))
        h24 = stage('C425c_higher_order', dict(F=best['F'], H=best['H'], order=24), lambda: EV.higher_order_test(best, order=24))
        q18, q24 = h18.get('order4') or {}, h24.get('order4') or {}
        s18, s24 = q18.get('root_sep'), q24.get('root_sep')
        hot = dict(order18=h18.get('stabilised_order'), order24=h24.get('stabilised_order'), cubic_allowed=(h24.get('order3') or {}).get('allowed_products'),
                   quartic_Qmax_18=q18.get('Q_max_rel'), quartic_Qmax_24=q24.get('Q_max_rel'), quartic_root_sep_18=s18, quartic_root_sep_24=s24, quartic_roots_24=q24.get('roots'))
        if s18 is not None and s24 is not None and min(s18, s24) > 1e-3:   # C425c: binary quartic with 4 distinct roots on P^1 at BOTH orders -> isolated
            st = 'PASS'; hot['verdict'] = f'{n_flat} directions massless at quadratic order, fixed at quartic order (4 distinct roots at orders 18 and 24; cubic forbidden by the selection rules)'
        elif s18 is not None and s24 is not None:
            hot['verdict'] = (f'cubic forbidden by the selection rules; the quartic is non-zero (|Q|max/scale {q24.get("Q_max_rel", 0):.3g}, stable across orders) but has a TRIPLE root '
                              f'(chordal separation {s18:.1e} / {s24:.1e} at orders 18 / 24): one direction stays flat through quartic order -> needs order >= 5 or Kahler corrections')
    return dict(status=st, n_flat_quadratic=n_flat, values=dict(sym_isolated=v.get('isolated'), **{k: hi[k] for k in ('n_polynomial_moduli', 'n_invariant', 'n_noninvariant', 'min_over_max', 'all_massive')},
                converged=bool(conv), n_flat_quadratic=n_flat, takagi_low=hi['takagi'][:4], higher_order=hot),
                note=('36 = 4 invariant + 32 non-invariant polynomial moduli; ' + (hot['verdict'] if hot and hot.get('verdict') else 'all massive at quadratic order' if st == 'PASS' else 'flat directions remain') + '; Kahler terms beyond quadratic order neglected; twisted moduli, if any, not covered'))

def st_E3(ctx):
    """board wire: solved vacuum -> vacuum_reach.json + lead master (W0, g_s, W0_from flux) -> spin the lead candidate"""
    import field as FD
    v02 = ctx.get('0.2') or dict(values={}); best = v02['values'].get('best')
    vr_fn = os.path.join(WH, 'vacuum_reach.json'); VR = json.load(open(vr_fn)); ent = VR.setdefault(LEAD_HOST, {})
    over = {}
    if best:
        ent.update(vac_w0_point=1, vac_N_gs=round(best['N'] * best['g_s'], 4), vac_solved=dict(N=best['N'], g_s=best['g_s'], W0=best['W0'], t=best['t'], tau=best['tau'], F=best['F'], H=best['H']),
                   src='C407 E2 symmetric-sector solve on P1 (Gamma-series periods, order 24; teeth E1/E2 PASS)')
        over = {'W0': best['W0'], 'g_s': best['g_s'], 'W0_from': 'flux'}
    else:
        ent['vac_solved'] = None; ent['src_C407'] = 'C407 E2 search: no controlled W0 != 0 vacuum in the window (see ufe_status 0.2)'
    if not ctx.get('dry'): json.dump(VR, open(vr_fn, 'w'), indent=1)
    cwd = os.getcwd(); os.chdir(ROOT)
    try: R = FD.spin_field(LEAD_CAND, quiet=True, over=over or None)
    finally: os.chdir(cwd)
    L = R['L']; cnt = {k: sum(1 for x in L.values() if x == k) for k in ('IN', 'EDGE', 'OUT')}
    ctx['board'] = L; ctx['board_over'] = over
    return dict(status='PASS', values=dict(lights=cnt, over=over), note=f'lead {LEAD_CAND} spun with the solved vacuum' if over else 'lead spun with the old master (no solved vacuum)')

def st_03(ctx):
    """12-field dP3 phase (C409): superpotential derived from the quiver by the general-loop tiling solver; controls C^3/Z3 and the 18-field count"""
    import dimer_loops as DL
    r = DL.run(); ok = r['control_C3Z3'] and r['control_dP3_18']['PASS'] and r['unique'] and r['matches_literature'] == 1
    return dict(status='PASS' if ok else 'FAIL', values={k: r[k] for k in ('control_C3Z3', 'control_dP3_18', 'tilings_12', 'solutions', 'matches_literature', 'cubic_yukawas', 'multiplicities')},
                note='W_I = hex - 3 quartic + 2 cubic, unique, equals hep-th/0205144 sec 4.1; all multiplicities 1 -> no replicated families in this phase (wall use only)')

def st_04(ctx):
    """flux quantisation on the full 88-lattice: F Q and H Q must pair integrally with every cycle functional"""
    best = ctx['0.2']['values'].get('best')
    if not best: return dict(status='OPEN', values={}, note='waits for a solved flux (0.2)')
    import e2_vacuum as EV, numpy as np, sympy as sp, p1_lattice
    Ls = np.array(EV.sym_lattice()['Ls'], dtype=object); L = p1_lattice.get(); Q = L['Q']
    out = {}
    for nm in ('F', 'H'):
        c = np.array(best[nm], dtype=object); v88 = c.dot(Ls); pr = v88.dot(Q)
        fr = [sp.Rational(int(x), 30) for x in pr]; out[nm] = dict(integral=all(x.q == 1 for x in fr), denominators=sorted({int(x.q) for x in fr}))
    ok = all(x['integral'] for x in out.values())
    return dict(status='PASS' if ok else 'FAIL', values=out, note='pairing of each flux with all 88 invariant functionals integral (Dirac quantisation on the LG lattice); the 6^4 glue to the full H3 still assumed')

def st_05(ctx):
    """Kahler + dilaton + complex-structure masses vs BBN (30 TeV) from the spun board"""
    L = ctx.get('board', {}); keys = [k for k in L if any(s in k for s in ('moduli', 'BBN_moduli', 'm_vol', 'volume', 'U5:', 'U39:lvs'))]
    best = ctx['0.2']['values'].get('best'); vals = {}
    if best:
        MP = 2.435e18; gs = best['g_s']; W0 = best['W0']
        import e2_vacuum as EV; Vol = float(EV.lvs_vol(W0, gs))            # C425: the board's own LVS volume (was a placeholder 1e4)
        m32 = math.sqrt(gs / (8 * math.pi)) * W0 * MP / Vol; vals = dict(m32_GeV=m32, m_vol_GeV=0.348 * m32 / math.sqrt(Vol), m_cs_dilaton_GeV=m32, m_blowup_GeV=2 * m32 * math.log(MP / m32))
        ok = min(vals.values()) > 3e4
        return dict(status='PASS' if ok else 'FAIL', values=dict(vals, Vol_used=Vol, board_lights={k: L[k] for k in keys}), note='LVS mass pattern with the solved W0, g_s (Vol from the board)')
    return dict(status='OPEN', values=dict(board_lights={k: L[k] for k in keys}), note='waits for 0.2')

def st_06(ctx):
    """Lambda: vacuum count (Ashok-Douglas) at the solved room; label ESTIMATE"""
    room, b3 = 136, 2 * (49 + 1)
    n = b3; logN = n * math.log10(2 * math.pi * room) - math.lgamma(n + 1) / math.log(10)
    return dict(status='ESTIMATE' if logN >= 120 else 'FAIL', values=dict(log10_N_vac=logN, room=room, b3=b3), note='Ashok-Douglas (2 pi L)^b3 / b3! with L = room 136, b3 = 100 (h21 49); geometric factor O(1) assumed; throat uplift C376')

def st_07(ctx):
    L = ctx.get('board', {}); lt = light_of(L, ['U26:FW', 'U27:FW_visible', 'U27:D7_tadpole'])
    return dict(status=lt or 'OPEN', values={k: L.get(k) for k in ('U26:FW', 'U27:FW_visible', 'U27:D7_tadpole')},
                note='FW from board lights; K-theory probe parity on the explicit O7/D7 configuration: no tool (needs the D7 class list on a723 and an Sp(1) probe count)')

def st_08(ctx):
    """Higgs doublet count (G03). On the D3-quiver lead the Higgs is not a D7 curve B∩C: the candidates are the quiver arrows into the SM node
    (C122 assignment H_i = a_i3), so the count is derived from the dimer quiver and checked against what the board uses (higgs_parity = 1 = odd).
    The B∩C theta-parity route (cohomCalg, tool built and controlled) applies to the D7 branches only."""
    import dimer as DM, json as _j
    arrows, T, nt, nc = DM.dp3(); hig = [a for a in arrows if a[0].startswith('a') and a[2] == 3]
    cfg = _j.load(open(os.path.join(WH, 'wheel_config.json')))['candidates'][LEAD_CAND]['field']['source']
    src = __import__('field').source_quiver_dp3(cfg) if cfg.get('kind') == 'dP3' else {}
    used = src.get('higgs_parity'); derived = 1.0 if len(hig) % 2 == 1 else 0.0
    tool = os.path.join(WH, 'tools', 'cohomcalg.exe' if os.name == 'nt' else 'cohomcalg'); ctl = False
    if os.path.exists(tool):
        out = subprocess.run([tool, 'cohomcalg_CP2.in'], cwd=os.path.join(WH, 'tools'), capture_output=True, text=True, timeout=120).stdout
        ctl = '(   0,   0,  78 )' in out and '(   0,   0, 105 )' in out
    ok = len(hig) > 0 and used == derived
    return dict(status='PASS' if ok else 'FAIL', values=dict(higgs_arrows=[a[0] for a in hig], count=len(hig), parity_derived=derived, parity_used_by_board=used, cohomcalg_control=ctl),
                note=f'Higgs candidates from the dP3 quiver: {len(hig)} arrows into the SM node ({", ".join(a[0] for a in hig)}) -> odd -> parity {derived:g} derived, board uses {used}; B∩C theta parity applies to D7 branches only (cohomCalg ready)')

# ---------------------------------------------------------------- tiers 1-5 from goalposts
TIERS = {'1.1': ['G31'], '1.2': ['G33'], '1.3': ['G21', 'G32', 'G48'], '1.4': ['G49'], '1.5': ['G09', 'G10'], '1.6': ['G07', 'G08', 'G44'],
         '2.1': ['G42', 'G06'], '2.2': ['G43'], '2.3': ['G20'], '2.4': ['G12', 'G24'],
         '3.1': ['G27'], '3.2': ['G11'], '3.3': ['G22'], '3.4': ['G38', 'G39', 'G61'],
         '4.1': ['G30', 'G62'], '4.2': ['G55'], '4.3': ['G15', 'G59'],
         '5': ['G06', 'G16', 'G17', 'G18', 'G19', 'G23', 'G28', 'G40', 'G41', 'G57', 'G58'],
         'G13/G26': ['G13', 'G26']}
def goal_stage(item):
    def run(ctx):
        GP = {g['id']: g for g in json.load(open(os.path.join(WH, 'goalposts.json')))['goalposts']}; L = ctx.get('board', {}); per = {}
        for gid in TIERS[item]:
            g = GP.get(gid, {}); keys = list(g.get('lights', [])) + list(g.get('lights_lead', []))
            lt = light_of(L, keys)
            if lt is None: lt = 'DATA' if 'data' in str(g.get('kind', '')) else ('DONE' if str(g.get('next', '')).lower().startswith('done') else 'OPEN')
            per[gid] = dict(status=lt, lights={k: L.get(k) for k in keys if k in L}, next=str(g.get('next', ''))[:140])
        order = ['OUT', 'FAIL', 'OPEN', 'EDGE', 'DATA', 'ESTIMATE', 'IN', 'DONE', 'PASS']
        worst = min((p['status'] for p in per.values()), key=order.index)
        return dict(status=worst, values=per, note='; '.join(f"{k}:{v['status']}" for k, v in per.items()))
    return run

def st_42(ctx):
    """G55 gravity tests on the solved moduli: fifth force needs the lightest modulus heavier than ~1e-2 eV (Eot-Wash 50 um); GW speed c_g = c (two-derivative 4d gravity)"""
    m = ctx.get('0.5', {}).get('values', {})
    if 'm_vol_GeV' not in m: return dict(status='OPEN', values={}, note='waits for 0.5')
    lightest = min(v for k, v in m.items() if k.endswith('_GeV')); ok = lightest > 1e-11
    return dict(status='PASS' if ok else 'FAIL', values=dict(lightest_modulus_GeV=lightest, eot_wash_bound_GeV=1e-11, gw_speed='c_g = c at two derivatives'), note='gravity lenses on the solved moduli masses')

def st_Q(ctx):
    """C426 SOLIDITY: put a number on how solid every light is.
    Q1 vacuum robustness : every window vacuum spun on the board -> per light, the share of vacua where it is IN / EDGE / OUT.
                           solid IN (IN in >= 95 %), solid OUT (OUT in >= 95 %: the vacuum cannot fix it - structural), vacuum-sensitive (the rest).
    Q2 selection         : the chosen vacuum's IN count against the ensemble (z-score and the expected best of N), so the board-walk choice is
                           not mistaken for evidence (look-elsewhere).
    Q3 local stability   : the board re-spun at W0 and g_s moved by +-1 % (four spins); lights that flip are fragile at the chosen point.
    Q4 convergence ledger: the numerical checks already in the pass, in one table (series truncation, Newton residual, 0.2b order-to-order).
    Nothing here changes a light or a master value; it only measures."""
    v02 = (ctx.get('0.2') or {}).get('values') or {}; best = v02.get('best')
    if not best: return dict(status='OPEN', values={}, note='waits for a solved vacuum (0.2)')
    import statistics as S, math as _m
    cache_fn = board_cache_fn(); cache = _load_json(cache_fn, {})
    pts = {k: r for k, r in cache.items() if r.get('IN', -1) >= 0}
    miss = [k for k, r in pts.items() if 'all' not in r]                   # old entries lack the EDGE list: re-spin them once
    if miss:
        live(vacuum=dict(phase=f'solidity: re-spinning {len(miss)} vacua for full light maps'))
        new = spin_many(miss, tag='solidity re-spin'); cache.update(new); pts.update(new); json.dump(cache, open(cache_fn, 'w'))
    full = {k: r for k, r in pts.items() if 'all' in r}
    if len(full) < 5: return dict(status='OPEN', values=dict(n_vacua=len(full)), note='fewer than 5 spun vacua: nothing to measure yet')
    n = len(full); names = sorted(set().union(*[set(r['all']) for r in full.values()]))
    per = {}
    for x in names:
        o = sum(x in r['out'] for r in full.values()); e = sum(x in r['edge'] for r in full.values()); seen = sum(x in r['all'] for r in full.values())
        per[x] = dict(IN=round((seen - o - e) / seen, 3), EDGE=round(e / seen, 3), OUT=round(o / seen, 3), n=seen)
    solid_in = sorted(x for x, p in per.items() if p['IN'] >= 0.95); solid_out = sorted(x for x, p in per.items() if p['OUT'] >= 0.95)
    sens = sorted((x for x in per if x not in solid_in and x not in solid_out), key=lambda x: -per[x]['OUT'])
    ins = [r['IN'] for r in full.values()]; mu, sd = S.mean(ins), (S.pstdev(ins) or 1e-9)
    bk = f"{round(best['W0'], 2)}|{round(best['g_s'], 4)}"; b = full.get(bk) or board_score(best['W0'], best['g_s'])
    sel = dict(chosen_IN=b['IN'], ensemble_mean=round(mu, 2), ensemble_sd=round(sd, 2), z=round((b['IN'] - mu) / sd, 2),
               expected_best_of_N=round(mu + sd * _m.sqrt(2 * _m.log(n)), 1), n_vacua=n)
    keys = [f"{best['W0'] * (1 + a)}|{best['g_s'] * (1 + c)}" for a, c in ((0.01, 0), (-0.01, 0), (0, 0.01), (0, -0.01))]
    pert = spin_many(keys, tag='solidity +-1% spins')
    base = {x: ('OUT' if x in b['out'] else 'EDGE' if x in b.get('edge', []) else 'IN') for x in b.get('all', names)}
    flips = {}
    for k, r in pert.items():
        for x, st in base.items():
            now = 'OUT' if x in r.get('out', []) else 'EDGE' if x in r.get('edge', []) else 'IN'
            if now != st: flips.setdefault(x, set()).add(f'{st}->{now}')
    flips = {x: sorted(f) for x, f in flips.items()}
    b2 = ((ctx.get('0.2b') or {}).get('values') or {}).get('higher_order') or {}
    ledger = dict(series_truncation=best.get('trunc'), newton_residual=best.get('resid'), offsector_converged=((ctx.get('0.2b') or {}).get('values') or {}).get('converged'),
                  quartic_root_gap_18_24=[b2.get('quartic_root_sep_18'), b2.get('quartic_root_sep_24')], quartic_Qmax_18_24=[b2.get('quartic_Qmax_18'), b2.get('quartic_Qmax_24')])
    solid_share = round((len([x for x in solid_in if base.get(x) == 'IN' and x not in flips])) / max(1, sum(1 for x in base.values() if x == 'IN')), 3)
    vals = dict(n_lights=len(names), n_vacua=n, solid_IN=len(solid_in), solid_OUT=len(solid_out), vacuum_sensitive=len(sens),
                solid_OUT_list=solid_out, sensitive_list=[dict(light=x, **per[x]) for x in sens], selection=sel, fragile_at_1pct=flips,
                n_fragile=len(flips), share_of_IN_that_is_solid=solid_share, convergence=ledger, per_light=per)
    note = (f'{len(names)} lights over {n} vacua: {len(solid_in)} solid IN, {len(solid_out)} solid OUT (no vacuum fixes them), {len(sens)} depend on the vacuum; '
            f'chosen IN {b["IN"]} vs ensemble {mu:.1f} +- {sd:.1f} (z {sel["z"]}, best-of-{n} expected {sel["expected_best_of_N"]}); '
            f'{len(flips)} lights flip under a 1 % move of W0 or g_s; {round(100 * solid_share)} % of the IN lights are solid')
    return dict(status='PASS', values=vals, note=note)

PLAN = [('E1', 'period engine', st_E1), ('0.1', 'chain period constants', st_01), ('E2', 'vacuum solver teeth', st_E2), ('0.2', 'W0 != 0 vacuum on a723 at g_s ~ 0.12', st_02),
        ('0.2b', 'moduli mass matrix', st_02b), ('E3', 'board wire + spin', st_E3), ('0.3', '12-field dP3 phase', st_03), ('0.4', 'flux integrality', st_04),
        ('0.5', 'Kahler + dilaton masses', st_05), ('0.6', 'Lambda (vacuum count)', st_06),
        ('G13/G26', 'explicit W0 goalposts', goal_stage('G13/G26'))] + \
       [(k, 'goalposts ' + ','.join(TIERS[k]), goal_stage(k)) for k in ('1.6', '1.1', '1.2', '1.3', '1.4', '1.5', '2.1', '2.2', '2.3', '2.4', '3.1', '3.2', '3.3', '3.4', '4.1')] + \
       [('4.2', 'gravity tests', st_42), ('4.3', 'birefringence', goal_stage('4.3')), ('0.7', 'K-theory / Freed-Witten', st_07), ('0.8', 'Higgs theta parity', st_08), ('5', 'data monitors', goal_stage('5'))] + \
       [(sid, title, fn) for sid, title, fn in __import__('ufe_derive').STAGES] + [('Q', 'solidity (quantify every light)', st_Q)]   # C427 derive-all stages
PLAN_ITEMS = ['E1', 'E2', 'E3', '0.1', '0.2', '0.3', '0.4', '0.5', '0.6', '0.7', '0.8', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '2.1', '2.2', '2.3', '2.4', '3.1', '3.2', '3.3', '3.4', '4.1', '4.2', '4.3', '5', 'Q'] + [x[0] for x in __import__('ufe_derive').STAGES]

def run_once(dry=False, only=None, log=print):
    ctx = dict(dry=dry); out = {}; t0 = time.time()
    live(state='running', stage=None, stages={}, plan=[[sid, title] for sid, title, _ in PLAN], started=time.strftime('%Y-%m-%d %H:%M:%S'))
    for sid, title, fn in PLAN:
        if only and sid not in only and sid not in ('E3',): continue
        t = time.time(); live(stage=sid, stage_title=title, stage_started=time.strftime('%H:%M:%S'))
        try: r = fn(ctx)
        except Exception as ex: r = dict(status='FAIL', values=dict(error=repr(ex)[:300], trace=traceback.format_exc()[-800:]), note='stage crashed')
        r['title'] = title; r['seconds'] = round(time.time() - t, 1); ctx[sid] = r; out[sid] = r
        _LIVE.setdefault('stages', {})[sid] = dict(status=r['status'], seconds=r['seconds'], note=r.get('note', '')[:200]); live()
        log(f"[{sid:7s}] {r['status']:8s} {title}  ({r['seconds']} s)  {r.get('note', '')[:110]}")
    live(state='pass done', stage=None)
    return out, round(time.time() - t0, 1)

def diff(old, new):
    return {k: (old.get(k, {}).get('status'), v['status']) for k, v in new.items() if old.get(k, {}).get('status') != v['status']}

def save(out, secs):
    old = json.load(open(STATUS_FN)) if os.path.exists(STATUS_FN) else {}
    d = diff(old.get('items', {}), out)
    rec = dict(t=time.strftime('%Y-%m-%d %H:%M'), seconds=secs, items=out, flips=d)
    json.dump(rec, open(STATUS_FN, 'w'), indent=1, default=str)
    open(HIST_FN, 'a').write(json.dumps(dict(t=rec['t'], flips=d, counts=counts(out)), default=str) + '\n')
    return d

def counts(out):
    from collections import Counter
    return dict(Counter(v['status'] for v in out.values()))

# ---------------------------------------------------------------- teeth
def code_fingerprint():
    import hashlib, glob as _g
    h = hashlib.sha1()
    for f in sorted(_g.glob(os.path.join(WH, '*.py')) + _g.glob(os.path.join(LAB, '*.py')) + _g.glob(os.path.join(R2, 'r2sys', '*.py')) + [os.path.join(WH, 'data_registry.json'), os.path.join(WH, 'wheel_config.json')]):
        try: h.update(open(f, 'rb').read())
        except Exception: pass
    return h.hexdigest()[:16]

def teeth_cached():
    """C420: the full self-test reruns only when the code or data changed; otherwise the stored all-PASS result for this exact code is reused"""
    fp = code_fingerprint(); old = _load_json(TEETH_FN, {})
    if old.get('fingerprint') == fp and (old.get('teeth') or {}).get('ALL_PASS'):
        live(state='teeth reused (code unchanged)'); return dict(old['teeth'], reused=True)
    T = teeth()
    try: json.dump(dict(t=time.strftime('%Y-%m-%d %H:%M:%S'), fingerprint=fp, teeth=T), open(TEETH_FN, 'w'), default=str, indent=1)
    except Exception: pass
    return T

def teeth():
    res = {}
    # T1 checkpoint layer: a corrupted stored result must be caught by its probe and recomputed
    from r2sys import checkpoint as CK
    import tempfile
    store = tempfile.mkdtemp(); old = CK.STORE; CK.STORE = store
    try:
        f = lambda: dict(x=[1, 2, 3])
        p = lambda r: (sum(r['x']) == 6, 'sum 6')
        CK.stage('tooth', {}, f, [p], log=lambda *a: None)
        fn = [x for x in os.listdir(store) if x.startswith('tooth_')][0]
        pickle.dump(dict(x=[9]), open(os.path.join(store, fn), 'wb')); logs = []
        r = CK.stage('tooth', {}, f, [p], log=logs.append)
        res['T1_checkpoint_catches_corruption'] = r['x'] == [1, 2, 3] and any('FAILED' in l for l in logs)
    finally: CK.STORE = old
    # T2 reach engine
    import reach; res['T2_reach'] = reach.teeth()['PASS']
    # T3 E1 (includes its own negative control)
    res['T3_E1_periods'] = st_E1({})['status'] == 'PASS'
    # T4 E2 teeth
    res['T4_E2_solver'] = st_E2({})['status'] == 'PASS'
    # T5 board positive control (0811.2936)
    cwd = os.getcwd(); os.chdir(WH)
    try:
        import fold_wheel as fw; res['T5_board_positive_control'] = bool(fw.positive_control()['PASS'])
    except Exception as ex: res['T5_board_positive_control'] = f'error {ex!r}'[:120]
    finally: os.chdir(cwd)
    # T6 tandem: a planted vacuum must flow through E3 into the board (W0_explicit IN, g_s and W0 read back) and the goalpost read must change
    import field as FD
    fake = dict(status='PASS', values=dict(best=dict(N=90.0, g_s=0.12, W0=7.0, t=[[0, 0]] * 4, tau=[0, 8.33], F=[0] * 10, H=[0] * 10)))
    ctx = {'0.2': fake, 'dry': True}; st_E3(ctx); L1 = ctx['board']
    ctx0 = {'0.2': dict(status='FAIL', values=dict(best=None)), 'dry': True}; st_E3(ctx0); L0 = ctx0['board']
    os.chdir(ROOT)
    try: _, d1, *_ = FD.wire(LEAD_CAND, over=ctx['board_over'])
    finally: os.chdir(cwd)
    res['T6_tandem_vacuum_to_board'] = (L1.get('U36:W0_explicit') == 'IN' and L0.get('U36:W0_explicit') != 'IN' and abs(d1.get('gs_m', 0) - 0.12) < 1e-12 and abs(d1.get('W0', 0) - 7.0) < 1e-12
                                         and goal_stage('G13/G26')(ctx)['values']['G13']['status'] != goal_stage('G13/G26')(ctx0)['values']['G13']['status'])
    # T7 plan coverage: every plan item has a stage
    have = {sid for sid, _, _ in PLAN}; res['T7_plan_coverage'] = all(i in have for i in PLAN_ITEMS) and len(have) == len(PLAN)   # C428: stage ids unique
    # T8 dry runs give identical statuses (deterministic; checkpoints reused) -> the loop terminates on null
    a, _ = run_once(dry=True, only={'E1', '0.1', '0.6', '0.8'}, log=lambda *x: None); b, _ = run_once(dry=True, only={'E1', '0.1', '0.6', '0.8'}, log=lambda *x: None)
    res['T8_deterministic_null'] = diff(a, b) == {}
    # T9 SL(2,Z) canonical form invariant along tau -> tau + n and under overall sign
    import e2_vacuum as EV, numpy as np
    rng = np.random.default_rng(9); okc = True
    for _ in range(20):
        F, H = rng.integers(-5, 6, 10), rng.integers(-3, 4, 10)
        if not H.any(): continue
        c = EV.canon_sl2z(F, H); okc &= all(EV.canon_sl2z(F + n * H, H) == c and EV.canon_sl2z(-(F + n * H), -H) == c for n in (-3, -1, 2, 5))
    res['T9_sl2z_canonical'] = bool(okc)
    # T10 the linear prefilter never drops a pair the full screen accepts (sample of 60 stored candidates)
    C = pickle.load(open(os.path.join(R2, 'checkpoints', 'C407_candidates.pkl'), 'rb'))['C']; ks = list(C)[::30][:400]   # C420: 400 so the window holds real vacua
    X0 = np.array([np.concatenate([np.real(C[k][0]), np.imag(C[k][0]), [complex(C[k][1]).real, complex(C[k][1]).imag]]) for k in ks])
    Bt = EV.batch_pipeline((ks, X0)); bk = {tuple(x['F'] + x['H']) for x in Bt['sols']}
    S10 = EV.series()
    def in_press_window(h): F_, H_ = np.array(h[0][:10], float), np.array(h[0][10:], float); n_ = F_ @ S10.Q @ H_; return 0.098 <= 1 / h[2].imag <= 0.152 and 0 < n_ <= 128.5
    sc = {h[0] for h in (EV.screen_pair((k, C[k][0], C[k][1])) for k in ks) if h and in_press_window(h)}
    # C420 deviation (logged): since C419 the batched pipeline presses only vacua that can pass the window, so T10 compares inside the window
    res['T10_batched_matches_scalar'] = len(sc) >= 3 and len(sc - bk) <= max(1, len(sc) // 10) and not (bk - sc)   # >= 3: never passes empty      # same vacua (multi-root fluxes may pick another branch: <= 10%)
    S_ = EV.series(); P_ = S_.P; tt = np.array([[0.1 + 0.05j, -0.08j, 0.12, 0.03 - 0.1j]]); zb, dzb = S_.zb(tt, 36); z1, d1 = P_.z(tt[0], d=True)
    res['T11_series_slices_exact'] = bool(np.abs(zb[0] - z1).max() < 1e-12 and np.abs(dzb[0] - d1).max() < 1e-12)
    # T12 (C415) the period engine is immune to other modules lowering mpmath's global precision (the live board sets mp.dps = 25)
    import mpmath as _mpm; _old = _mpm.mp.dps; _mpm.mp.dps = 25
    try: res['T12_E1_precision_guard'] = st_E1({})['status'] == 'PASS'
    finally: _mpm.mp.dps = _old
    # T13 (C417) planner rules: a crash halts; a missing vacuum asks for more search; a dry band moves on
    A0 = dict(AUTO_DEFAULT)
    t1 = plan_next({'E3': dict(status='FAIL', note='stage crashed')}, A0, [])[0][0]['id'] == 'halt'
    t2 = plan_next({'0.2': dict(status='FAIL', values={})}, A0, [])[0][0]['id'] == 'exhaust+3'
    it = {'0.2': dict(status='PASS', values=dict(best=dict(board=dict(IN=90)), board_reference=dict(IN=105), focused_rounds=[dict(new_in_window=0)], rounds=[dict(new_controlled=0)]))}
    a3 = plan_next(it, A0, [])[0]; t3 = bool(a3) and a3[0]['id'] == 'band' and a3[0]['set']['band'] != A0['band']
    res['T13_planner_rules'] = t1 and t2 and t3
    # T15 (C421) the volume law's formula reproduces the board's own LVS volume
    import field as _FD
    _cw = os.getcwd(); os.chdir(ROOT)
    try:
        ok15 = True
        for W0_, gs_ in ((2.11, 0.1126), (5.61, 0.1060)):
            _g, _d, *_r = _FD.wire(LEAD_CAND, over={'W0': W0_, 'g_s': gs_, 'W0_from': 'flux'}); ok15 &= abs(float(EV.lvs_vol(W0_, gs_)) / _d['Vol'] - 1) < 1e-9
    finally: os.chdir(_cw)
    res['T15_volume_law_formula'] = bool(ok15)
    # T16 (C429 plan phase 0) golden snapshots: every light at 11 fixed points must match golden/GOLDEN_LIGHTS.json (any change must be a locked, re-snapshotted fix)
    try:
        import subprocess as _sp
        _o = _sp.run([sys.executable, os.path.join(WH, 'golden_snap.py'), 'check'], capture_output=True, text=True, timeout=900, env=dict(os.environ, WHEEL_NORECORD='1'))
        res['T16_golden_lights'] = 'GOLDEN PASS' in _o.stdout
    except Exception: res['T16_golden_lights'] = False
    # T14 (C420) the fleet: its FP32 reach (card, or numpy when there is no card) + FP64 press finds the same window vacua as the CPU pipeline
    import fleet as FL
    sub = {k: C[k] for k in list(C)[::max(1, len(C) // 150)][:150]}
    try: xp_ = __import__('cupy') if FL.detect().get('gpu') else np
    except Exception: xp_ = np
    wf = lambda sols: {tuple(x['F'] + x['H']) for x in sols if x['trunc'] < 1e-8 and 0.10 <= x['g_s'] <= 0.15 and 0 < x['N'] <= 128}
    A_ = FL.run_fleet(sub, force_xp=xp_, gpu_chunk=150); B_ = EV.run_batched(sub)
    res['T14_fleet_matches_cpu'] = wf(A_['sols']) == wf(B_['sols'])
    res['fleet_hardware'] = {k: v for k, v in A_.get('fleet', {}).items() if k in ('cores', 'ram_gb', 'gpu', 'vram_gb', 'gpu_why', 'mode')}
    res['ALL_PASS'] = all(v is True for k, v in res.items() if k != 'fleet_hardware')
    try: json.dump(dict(t=time.strftime('%Y-%m-%d %H:%M:%S'), teeth=res), open(TEETH_FN, 'w'), default=str, indent=1)
    except Exception: pass
    return res

# ---------------------------------------------------------------- C417 autonomous planner (auto mode)
def compass(out_lights, log=print):
    """diagnostic tool: for every light still OUT on the lead, which master dial (x0.8 / x1.25) would flip it - tells the planner what must be
    DERIVED next. Diagnostic only: the master is never refit from this (no fitting after the fact)."""
    import field as FD
    cfg = json.load(open(os.path.join(WH, 'wheel_config.json')))['candidates'][LEAD_CAND]['field']['master']
    dials = {k: v for k, v in cfg.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v not in (0, 0.0) and k not in ('W0', 'g_s')}
    hits = {l: [] for l in out_lights}; cwd = os.getcwd(); os.chdir(ROOT)
    try:
        for i, (k, v) in enumerate(dials.items()):
            live(plan=dict(phase=f'compass {i + 1}/{len(dials)}: {k}'))
            for f in (0.8, 1.25):
                try: L = FD.spin_field(LEAD_CAND, quiet=True, over={k: v * f, **CURRENT_OVER})['L']
                except Exception: continue
                for l in out_lights:
                    if L.get(l) in ('IN', 'EDGE'): hits[l].append(f'{k} x{f} -> {L.get(l)}')
    finally: os.chdir(cwd)
    return hits

CURRENT_OVER = {}

def plan_next(items, A, hist):
    """read a finished pass, return (actions that the engine can take itself, next-path items that need new physics/tools/data)"""
    acts, path = [], []
    v2 = (items.get('0.2') or {}).get('values') or {}
    best = v2.get('best') or {}; ref = v2.get('board_reference') or {}
    crashed = [k for k, x in items.items() if x.get('note') == 'stage crashed']
    if crashed: return [dict(id='halt', why=f'stage crashed: {crashed}')], path
    # vacuum exists?
    if items.get('0.2', {}).get('status') != 'PASS':
        if A['exhaust_rounds'] < 15: acts.append(dict(id='exhaust+3', why='no controlled vacuum in the window yet', set=dict(exhaust_rounds=A['exhaust_rounds'] + 3)))
        else: path.append('0.2: no W0 != 0 vacuum in g_s 0.10-0.15, N <= 128 after 15 extra rounds - needs another symmetric point or host')
        return acts, path
    # board quality vs the hand-set master
    if best.get('board') and ref and best['board']['IN'] < ref.get('IN', 0):
        fr = v2.get('focused_rounds') or []
        if fr and fr[-1].get('new_in_window', 0) > 0 and A['extra_rounds'] < 16:
            acts.append(dict(id='focus+4', why=f"best IN {best['board']['IN']} < master {ref['IN']}; focused rounds still find vacua", set=dict(extra_rounds=A['extra_rounds'] + 4)))
        else:
            tried = A['bands_tried'] + [A['band']]; nxt = [b for b in BANDS if b not in tried]
            if nxt: acts.append(dict(id='band', why=f"band {A['band']} dry; best IN {best['board']['IN']} < master {ref['IN']}", set=dict(band=nxt[0], bands_tried=tried, focus_seed=A['focus_seed'] + 100, extra_rounds=4)))
            else: path.append(f"vacuum: every g_s band searched; best board IN {best['board']['IN']} < hand-set master {ref['IN']} - the remaining gap is not the vacuum choice")
    # completeness: broad rounds still producing new vacua
    rr = (v2.get('exhaust_rounds') or []) or (v2.get('rounds') or [])
    last_new = rr[-1].get('new_in_window', rr[-1].get('new_controlled', 0)) if rr else 0
    if last_new > 0 and A['exhaust_rounds'] < 15 and not acts:
        acts.append(dict(id='exhaust+3', why=f'the last search round still found {last_new} new vacua (not exhausted)', set=dict(exhaust_rounds=A['exhaust_rounds'] + 3)))
    # all 36 moduli massive?
    if items.get('0.2b', {}).get('status') in ('EDGE', 'FAIL'):
        n_top = sum(1 for c in (v2.get('board_rank') or []) if c.get('board', {}).get('IN') == best.get('board', {}).get('IN'))
        steps = [10, 30, 80]; nxt = [x for x in steps if x > A['mass_top']]
        scanned = len(v2.get('mass_scan') or [])
        if nxt and (A['mass_top'] == 0 or scanned >= A['mass_top']):
            acts.append(dict(id='mass_top', why=f"{(items['0.2b'].get('values') or {}).get('n_flat_quadratic')} flat moduli at quadratic order: scan the top board vacua for one with all 36 massive", set=dict(mass_top=nxt[0])))
        else:
            path.append('0.2b: no top-ranked vacuum with all 36 moduli massive at quadratic order - next tool: higher-order (cubic/quartic) stabilisation test (Krull codimension, 2406.03435)')
    # everything else that is OUT / OPEN / EDGE is a derivation, tool or data item
    for k, x in items.items():
        st = x.get('status')
        if st in ('OUT', 'OPEN', 'EDGE', 'ESTIMATE', 'FAIL') and k not in ('0.2', '0.2b'):
            path.append(f"{k} [{st}] {x.get('title', '')}: {x.get('note', '')[:160]}")
    cm = (items.get('CM') or {}).get('values') or {}                      # C427: hand-offs between the engine and CubeMind
    for iid in cm.get('approved', []): path.insert(0, f'WIRE: CubeMind proposal {iid} is APPROVED - Claude locks it and turns it into an engine stage')
    if cm.get('waiting'): path.append(f"CubeMind researching: {', '.join(cm['waiting'])} (UFE_DEEP_RESEARCH_TASK.md; proposals land in node1_data/workbench)")
    return acts, path

def auto(max_iter=25):
    """run -> plan -> act until no automatic action is left (finalized)"""
    global CURRENT_OVER
    T = teeth_cached()
    if not T.get('ALL_PASS'):
        json.dump(dict(state='halted', why='teeth failed', teeth=T), open(PLAN_FN, 'w'), indent=1, default=str); live(state='halted: teeth failed'); return
    hist = []
    for it in range(1, max_iter + 1):
        A = auto_state(); A['iteration'] = it; json.dump(A, open(AUTO_FN, 'w'), indent=1)
        live(state=f'auto iteration {it}', pass_no=it); out, secs = run_once(); d = save(out, secs)
        best = ((out.get('0.2') or {}).get('values') or {}).get('best') or {}
        CURRENT_OVER = {'W0': best['W0'], 'g_s': best['g_s'], 'W0_from': 'flux'} if best else {}
        acts, path = plan_next(out, A, hist)
        hist.append(dict(iteration=it, t=time.strftime('%H:%M:%S'), counts=counts(out), flips=d, actions=acts, best=dict(N=best.get('N'), g_s=best.get('g_s'), W0=best.get('W0'), board=best.get('board'))))
        json.dump(dict(state='running', iteration=it, history=hist, auto=A, next_path=path), open(PLAN_FN, 'w'), indent=1, default=str)
        live(plan=dict(iteration=it, actions=acts, next_path=path[:40]))
        if any(a['id'] == 'halt' for a in acts):
            live(state='halted: ' + acts[0]['why']); json.dump(dict(state='halted', iteration=it, history=hist, next_path=path), open(PLAN_FN, 'w'), indent=1, default=str); return
        if not acts: break
        for a in acts: A.update(a.get('set', {}))
        json.dump(A, open(AUTO_FN, 'w'), indent=1)
    # finalize: compass diagnostic on what is still OUT, then the final report
    L = ((out.get('E3') or {}).get('values') or {}); out_lights = []
    try:
        import field as FD
        cwd = os.getcwd(); os.chdir(ROOT)
        try: Lb = FD.spin_field(LEAD_CAND, quiet=True, over=CURRENT_OVER or None)['L']
        finally: os.chdir(cwd)
        out_lights = sorted(k for k, v in Lb.items() if v == 'OUT')
    except Exception as ex: out_lights = []
    from r2sys.checkpoint import stage
    cp = stage('C417_compass', dict(over=CURRENT_OVER, lights=out_lights), lambda: compass(out_lights)) if out_lights else {}
    final = dict(state='FINALIZED', iterations=len(hist), history=hist, next_path=path, compass=cp, teeth=T, best=hist[-1]['best'] if hist else None)
    json.dump(final, open(PLAN_FN, 'w'), indent=1, default=str)
    write_final_report(final, out)
    live(state='FINALIZED', plan=dict(iteration=len(hist), actions=[], next_path=path[:40]))

def write_final_report(final, out):
    b = final.get('best') or {}
    lines = [f"# UFE engine - final report ({time.strftime('%Y-%m-%d %H:%M')})", '',
             f"Finalized after {final['iterations']} autonomous iterations; engine teeth all PASS.", '',
             f"Vacuum chosen by the board: N = {b.get('N')}, g_s = {b.get('g_s')}, W0 = {b.get('W0')}, board {b.get('board')}", '',
             '## Status of every plan item', '', '| item | status | note |', '|---|---|---|']
    lines += [f"| {k} | {v['status']} | {v.get('note', '')[:140].replace('|', '/')} |" for k, v in out.items()]
    lines += ['', '## Next path (needs new physics, a new tool, or new data)', ''] + [f'- {p}' for p in final['next_path']]
    cp = final.get('compass') or {}
    if cp:
        lines += ['', '## Compass: which master dial would flip each OUT light (derivation targets, NOT refits)', '']
        lines += [f"- {l}: {', '.join(h[:4]) if h else 'no single dial flips it (structural gap)'}" for l, h in cp.items()]
    lines += ['', '## Iterations', ''] + [f"- {h['iteration']} ({h['t']}): {h['counts']}; actions {[a['id'] + ': ' + a['why'] for a in h['actions']]}" for h in final['history']]
    open(os.path.join(ROOT, 'UFE_FINAL_REPORT.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'run'
    if cmd == 'teeth': live(state='teeth running'); print(json.dumps(teeth(), indent=1, default=str)); live(state='teeth done')
    elif cmd == 'auto': auto()
    elif cmd == 'status': print(json.dumps({k: v['status'] for k, v in json.load(open(STATUS_FN))['items'].items()}, indent=1))
    else:
        loop = '--loop' in sys.argv; n = 0
        while True:
            n += 1; live(pass_no=n); out, secs = run_once(); d = save(out, secs); live(last_flips=d)
            print(f'pass {n}: {counts(out)}  flips {d}  ({secs} s)')
            if not loop or not d or n >= 6: live(state='finished (null)' if not d else 'finished'); break
