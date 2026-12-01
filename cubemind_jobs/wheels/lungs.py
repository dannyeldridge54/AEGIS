"""C166 LUNGS (Danny, 30 Nov): the whole field breathes from the centre out, mirrored, with every container's walls moving on the same beat.
LAYERS (centre -> out; each ring carries its dark twin, since the two sides are mirrored):
  L1 first split (quantum side)   quark and lepton splits, mixing, neutrino partners | dark: the one number that breaks the copy (dark_mismatch)
  L2 what they make               proton (mp_scale), neutron (dark n branch), electroweak (hypercharge cycle, EWSB) | dark: dark proton
  L3 nuclei and atoms, the early fire   Li7, dark share at reheating, CP of the asymmetry, thermal leptogenesis | dark: xi_D, Higgs and neutrino laces
  L4 the sky                      dark energy (w0, wa, Omega_L), lensing S8, birefringence, hidden scale | strings: W0, g_s, p, thread
BEATS: on each beat every wall of every container in the layer takes ONE step at the same time (Jacobi: each holds its neighbours where they were on the last beat).
  INHALE   each step halves the gap inside <-> outside (one FRACTURE level); the measurement at every level is kept (band +- half gap), so any beat is a usable answer.
  EXHALE   from full lungs every wall steps outward, growing, until caught again: the walls seen from outside.
  BOTH WAYS  in-walls vs out-walls: agree -> solid; disagree -> hysteresis (a second island, or a wall that leans on a neighbour).
  INTERACTION  a wall that moves only because a neighbour moved on the same beat is logged as a lean (who pushes whom).
Then the next layer breathes with the inner layers held at their centres.  python lungs.py [cand ...] -> cloud_runs/C166_lungs_<cand>.json"""
import json, os, sys, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wheel as WH, scanner as S, knobs_session as KS
LAYERS = [
 ('L1 first split', ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd',
                     'knob_pmns12', 'knob_pmns13', 'knob_pmns23', 'knob_MN3', 'knob_MN2', 'knob_nuCP'], ['dark_mismatch']),
 ('L2 what they make', ['mp_scale', 'knob_n_dark', 'knob_tauY', 'knob_EWSB'], ['dark_proton']),
 ('L3 nuclei, atoms, the early fire', ['knob_Li7', 'knob_branch', 'knob_cpAD', 'knob_M1', 'knob_zGM', 'knob_zD'], ['xi_D', 'lamHD', 'theta2_D', 'knob_mgD']),
 ('L4 the sky', ['knob_w0', 'knob_wa', 'knob_OmegaL', 'knob_S8', 'knob_beta', 'knob_hid', 'knob_B', 'W0', 'g_s', 'p', 'thread_amp'], []),
]
TOL = 0.01
PAIRS = [('knob_w0', 'knob_wa')]   # C170: slide together along one line - squeezed as a box
_GB = {}
def _G(cand):
    if cand not in _GB: _GB[cand] = __import__('field').wire(cand)[0]
    return _GB[cand]
def frozen(cand):   # C272 pinch: knobs the pinch engine found dead (move no light anywhere in their box) leave the fit for this candidate
    try: P = json.load(open(os.path.join(HERE, 'cloud_runs', 'PINCH_STATE.json')))
    except Exception: return {}
    out = dict(P.get('frozen', {}).get(cand, {}))
    if P.get('solid_sig') == _solid_sig(): out.update({k: v['value'] for k, v in P.get('solid', {}).get(cand, {}).items()})   # C274: solid dials stay locked while their physics and data are unchanged
    return out
def _solid_sig():   # C274: what a solid dial's lock depends on - the physics code, the field and the data
    import hashlib; h = hashlib.sha256()
    h.update(json.dumps({c: {k: m.get(k) for k in ('W0', 'g_s', 'p')} for c, v in WH.CFG['candidates'].items() for m in [v.get('field', {}).get('master', {})]}, sort_keys=True, default=str).encode())   # C276: the string centre too - moving the chord reopens every lock
    for f in ('live_board.py', 'field.py', 'data_registry.json', 'scales.py'):
        try: h.update(open(os.path.join(HERE, f), 'rb').read())
        except Exception: pass
    return h.hexdigest()[:16]
def boxes(cand):
    import compass_field as CF; B = dict(WH.CFG['knob_boxes']); B.update({k: v for k, v in CF.BOX.items()}); B['mp_scale'] = (0.1, 10.0); B['dark_proton'] = (1e-3, 1e9)
    return B   # C278: frozen knobs keep their box (other modules index it); the fitters skip them via frozen(cand)
def is_lin(k, box): return box[0] <= 0 or box[1]/box[0] < 20
def mid(lin, a, b): return (a + b)/2 if lin else math.sqrt(a*b)
def setting(state):
    """turn a state of container values into one spin: knobs and master dials via over; the dark proton carries its own amount"""
    over = {k: v for k, v in state.items() if k not in ('dark_proton', 'mp_scale')}; force = {}
    if 'mp_scale' in state: force['mp_scale'] = state['mp_scale']
    if 'dark_proton' in state:
        R = json.load(open(os.path.join(HERE, 'data_registry.json'))); force.update(dD_p=state['dark_proton'], kappa_D=(R['omega_m'][0]/R['omega_b'][0] - 1)/state['dark_proton'])
    return over, force
def score(cand, state):
    over, force = setting(state)
    try:
        g, d, der, src, where, F = __import__('field').wire(cand, over=over)
        if force: d.update(force)
        L, o = WH._lights(g, d); na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
        REF = {'U65'}; L = S.dedupe({k: v for k, v in L.items() if k not in na and k.split(':')[0] not in REF}); return S.score(L), L   # C228: reference lenses (U65) are not fitted; U55 knob lenses stay (they set the flavour knob windows)
    except Exception as e: return 10**6, {'CRASH:' + type(e).__name__: 'OUT'}
def centre_of(cand, k, prev):
    ks = WH.CFG.get('knob_start', {})
    if k in ks and prev.get(k) and prev[k].get('window') and (list(prev[k]['window']) == list(boxes(cand)[k]) or not (prev[k]['window'][0] <= ks[k] <= prev[k]['window'][1])): return ks[k]   # C198: also when the old window misses the locked point   # C191: a whole-box history is no fit - restart at the locked fit point
    if prev.get(k): w = prev[k]['window']; B = boxes(cand)[k]; return mid(is_lin(k, B), w[0], w[1]) if not (not is_lin(k, B) and w[0] <= 0) else w[1]
    C = KS.centres(cand)
    if k in C: return C[k]
    if k == 'mp_scale': return 1.0
    if k == 'dark_proton':
        import field as FD; return FD.wire(cand)[1].get('dD_p', 1e4)
    v = WH.CFG['candidates'][cand]['field']['master'].get(k)
    if v is None and k in WH.CFG.get('knob_start', {}): return WH.CFG['knob_start'][k]   # C189: a new knob starts where its locked test says it fits
    if v is None and k.startswith('knob_') and k in boxes(cand):   # C189: a new knob with no history starts at the middle of its box (else it never breathes)
        B = boxes(cand)[k]; return mid(is_lin(k, B), B[0], B[1])
    return v
def breathe_layer(cand, name, members, held, prev, max_beats=14):
    B = boxes(cand); log = []; walls = {}
    members = [k for k in members if centre_of(cand, k, prev) is not None and k in B]
    import squeeze as Q
    quiet = {}
    try:   # C191: a knob that holds a wall which is still not IN may not stay quiet (a whole-box window on an OUT plateau is not a fit)
        import gaptable as GT_; _s, _L = score(cand, held); needed = {kn for w, x in _L.items() if x != 'IN' for kn in GT_.kind_of(w)[1]}
    except Exception: needed = set(members)   # C199 (referee R8): if the check fails, nothing goes quiet (never silently bring the plateau bug back)
    for k in members:   # C168: a container that touched nothing last time (whole box, both walls at the box edge) stays quiet until its upstream changes
        if k in needed: continue
        p = prev.get(k, {}); w = p.get('window'); wl = p.get('walls', {})
        if w and wl.get('lo') == ['box edge'] and wl.get('hi') == ['box edge'] and abs(w[0] - B[k][0]) <= 1e-9*max(abs(B[k][0]), 1e-12) and abs(w[1] - B[k][1]) <= 1e-9*max(abs(B[k][1]), 1e-12):
            ST = Q.load(); sg = Q.sig(_G(cand), [], 'quiet|' + k)
            if ST.get(f'quiet|{cand}|{k}') == sg: quiet[k] = dict(p, quiet=True)
            else: ST[f'quiet|{cand}|{k}'] = sg; Q.save(ST)
    members = [k for k in members if k not in quiet]
    centre = {k: centre_of(cand, k, prev) for k in members}
    for k in members:   # each wall: inside = centre, outside = remembered wall just past it (or unknown -> expand)
        lin = is_lin(k, B[k]); w = prev.get(k, {}).get('window')
        for side, sgn in (('lo', -1), ('hi', +1)):
            walls[(k, side)] = dict(k=k, side=side, sgn=sgn, lin=lin, inside=centre[k], outside=None, step=((B[k][1] - B[k][0])*0.05 if lin else 1.25),
                                    guess=(w[0] if side == 'lo' else w[1]) if w else None, done=False, levels=[])
    s_ref, L_ref = score(cand, {**held, **centre}); beat = 0
    def trial(wl):
        k, lo, hi = wl['k'], *B[wl['k']]
        if wl['outside'] is None:
            if wl['guess'] is not None and wl['guess'] != wl['inside']: x = wl['guess']; wl['guess'] = None
            else: x = wl['inside'] + wl['sgn']*wl['step'] if wl['lin'] else (wl['inside']*wl['step'] if wl['sgn'] > 0 else wl['inside']/wl['step'])
            return min(max(x, lo), hi)
        return mid(wl['lin'], wl['inside'], wl['outside'])
    # ---- INHALE: all walls step on the same beat; neighbours held where they were on the last beat
    while beat < max_beats and not all(w['done'] for w in walls.values()):
        beat += 1; snap = dict(centre); moves = []
        for key, wl in walls.items():
            if wl['done']: continue
            x = trial(wl); s, L = score(cand, {**held, **snap, wl['k']: x}); good = s <= s_ref
            if wl['outside'] is None:
                if good:
                    wl['inside'] = x
                    if x in B[wl['k']]: wl['done'] = True; wl['wall'] = ['box edge']
                    wl['step'] = wl['step']*4 if wl['lin'] else wl['step']**4
                else:
                    wl['outside'] = x; wl['wall_L'] = L
                    while True:   # C167: a compass at the catch - squeeze this wall to full depth now, against the whole field out to the sky
                        gap_ = abs(wl['outside'] - wl['inside']) if wl['lin'] else max(wl['outside'], wl['inside'])/min(wl['outside'], wl['inside']) - 1
                        wl['levels'].append(dict(beat=beat, inside=wl['inside'], outside=wl['outside'], half_gap=gap_/2))
                        if (gap_ <= TOL*(B[wl['k']][1] - B[wl['k']][0])) if wl['lin'] else (gap_ <= TOL): wl['done'] = True; break
                        m_ = mid(wl['lin'], wl['inside'], wl['outside']); s_, L_ = score(cand, {**held, **snap, wl['k']: m_})
                        if s_ <= s_ref: wl['inside'] = m_
                        else: wl['outside'] = m_; wl['wall_L'] = L_
                    continue
            else:
                if good: wl['inside'] = x
                else: wl['outside'] = x; wl['wall_L'] = L
            if wl['outside'] is not None:
                gap = abs(wl['outside'] - wl['inside']) if wl['lin'] else max(wl['outside'], wl['inside'])/min(wl['outside'], wl['inside']) - 1
                wl['levels'].append(dict(beat=beat, inside=wl['inside'], outside=wl['outside'], half_gap=gap/2))   # the measurement at this fracture level
                if (gap <= TOL*(B[wl['k']][1] - B[wl['k']][0])) if wl['lin'] else (gap <= TOL): wl['done'] = True
        for k in members:   # recentre each container between its walls for the next beat (Jacobi: everyone moves together)
            lo_, hi_ = walls[(k, 'lo')]['inside'], walls[(k, 'hi')]['inside']; centre[k] = mid(walls[(k, 'lo')]['lin'], lo_, hi_)
        s_ref, L_ref = score(cand, {**held, **centre}); log.append(dict(beat=beat, phase='inhale', score=s_ref, open_walls=sum(not w['done'] for w in walls.values())))
    inhale = {k: (walls[(k, 'lo')]['inside'], walls[(k, 'hi')]['inside']) for k in members}
    # ---- EXHALE: from full lungs every wall steps out together until caught again (outside-in view)
    exhale = {}
    for k in members:
        lo, hi = inhale[k]; lin = walls[(k, 'lo')]['lin']; res = []
        pw, pe = prev.get(k, {}).get('window'), prev.get(k, {}).get('exhale_reach')
        if pw and pe and all(abs(a - b) <= 0.02*max(abs(a), abs(b), 1e-12) for a, b in zip((lo, hi), pw)): exhale[k] = tuple(pe); continue   # C167: wall did not move -> its outside view is known
        for side, x0, sgn in (('lo', lo, -1), ('hi', hi, +1)):
            x = x0; step = TOL*(B[k][1] - B[k][0]) if lin else 1 + TOL; last_good = x0
            for _ in range(12):
                x = (x + sgn*step) if lin else (x*step if sgn > 0 else x/step); x = min(max(x, B[k][0]), B[k][1])
                s, _ = score(cand, {**held, **centre, k: x})
                if s <= s_ref: last_good = x
                if x in B[k] or s > s_ref + 16: break
                step = step*2 if lin else step**2
            res.append(last_good)
        exhale[k] = tuple(res)
    # C170 PAIRS: containers that slide together along one line (w0, wa) - their allowed region is a diagonal band, not a box, so it is MAPPED as a region
    # (25 x 25 grid over the pair, everything else held at its centre): the allowed cells, their outline (projections) and centroid. A grid cannot drift between breaths.
    REG2 = {}
    for a_, b_ in PAIRS:
        if a_ in inhale and b_ in inhale:
            xa = [B[a_][0] + (B[a_][1] - B[a_][0])*j/24 for j in range(25)]; xb = [B[b_][0] + (B[b_][1] - B[b_][0])*j/24 for j in range(25)]
            S2 = {(x, y): score(cand, {**held, **centre, a_: x, b_: y})[0] for x in xa for y in xb}; best = min(S2.values()); cells = [c for c, s in S2.items() if s == best]
            inhale[a_] = exhale[a_] = (min(c[0] for c in cells), max(c[0] for c in cells)); inhale[b_] = exhale[b_] = (min(c[1] for c in cells), max(c[1] for c in cells))
            centre[a_] = sum(c[0] for c in cells)/len(cells); centre[b_] = sum(c[1] for c in cells)/len(cells)
            REG2[(a_, b_)] = dict(cells=cells, n_cells=len(cells), of=len(S2), best_score=best, centroid=(centre[a_], centre[b_]))
    out = {}
    for k in members:
        i, e = inhale[k], exhale[k]; solid = all(abs(a - b) <= 0.05*max(abs(a), abs(b), 1e-12) for a, b in zip(i, e))
        isl = None
        if not solid:   # C170: map the homes - a grid across the box, runs of the best score are the islands (not merged into one band)
            lin = is_lin(k, B[k]); lo_b, hi_b = B[k]; xs = [lo_b + (hi_b - lo_b)*j/40 if lin else lo_b*(hi_b/lo_b)**(j/40) for j in range(41)]
            sc_ = [score(cand, {**held, **centre, k: x})[0] for x in xs]; isl = []; run_ = None
            for x, s in zip(xs, sc_):
                if s <= s_ref: run_ = [x, x] if run_ is None else [run_[0], x]
                elif run_: isl.append(run_); run_ = None
            if run_: isl.append(run_)
        pr = next((dict(partner=(b_ if k == a_ else a_), **{kk: vv for kk, vv in r2.items() if kk != 'cells'}, cells=r2['cells']) for (a_, b_), r2 in REG2.items() if k in (a_, b_)), None)
        out[k] = dict(window=i, exhale_reach=e, solid=solid, islands=isl, region=pr, walls=dict(lo=_wall(walls[(k, 'lo')], L_ref), hi=_wall(walls[(k, 'hi')], L_ref)),
                      levels=dict(lo=walls[(k, 'lo')]['levels'], hi=walls[(k, 'hi')]['levels']), centre=centre[k])
    out.update(quiet); centre.update({k: v.get('centre', centre_of(cand, k, prev)) for k, v in quiet.items()})
    return out, log, centre
def _wall(wl, Lref):
    L = wl.get('wall_L'); return wl.get('wall') or ([x for x in (L or {}) if S.SC[L[x]] > S.SC[Lref.get(x, 'IN')]][:3] if L else ['box edge'])
CENTRE = ('W0', 'g_s', 'p')   # C273: the string chord - pinched by chord_joint and HELD while the rings around it breathe
_CR = {}
def centre_rings(cand, prev):
    """C273 centre-out filtration (Danny 07:56): rings by dependency on the string centre, read off the board's own wiring.
    A knob's centrality = the share of the units it feeds that also read a scale the centre sets (Vol, m32, M_s, H, T_rh, ...).
    inner (>= 0.5) -> middle (> 0) -> outer (0: its lights read only knobs). The centre dials do not breathe here (held at the chord point).
    Same output form as epoch_rings: [(name, visible, dark_twin)]."""
    if cand in _CR: return _CR[cand]
    import field as F_
    g, d, der, *_ = F_.wire(cand); B = g['B']; io = {n.split()[0]: B._io(n) for n in B.order}
    centre_scales = set(der) | {'Vol', 'm32', 'M_s_in', 'M_PS', 'H_INF', 'T_rh', 'r_infl', 'gs_m', 'W0_m', 'seq_power', 'visible_p', 'm_vol', 'M_S', 'M_X_run'}
    dark = {k for _, _, dd in LAYERS for k in dd}; allc = [k for _, v, dd in LAYERS for k in v + dd if k not in CENTRE and k not in ('xi_D', 'dark_proton')]
    rings = {'inner (reads the centre)': ([], []), 'middle': ([], []), 'outer (knob-fed only)': ([], [])}
    for k in allc:
        us = [u for u, (ins, _) in io.items() if k in ins]
        c = (sum(1 for u in us if set(io[u][0]) & centre_scales)/len(us)) if us else 0.0
        name = 'inner (reads the centre)' if c >= 0.5 else ('middle' if c > 0 else 'outer (knob-fed only)')
        rings[name][1 if k in dark else 0].append(k)
    _CR[cand] = [(n, v, dd) for n, (v, dd) in rings.items() if v or dd]; return _CR[cand]
def epoch_rings(cand, prev):
    """C167: rings ordered from the Big Bang outward - each container sits in the ring of the hottest (earliest) lens its walls touch; the dark twin goes with it."""
    T = dict(WH.CFG.get('epoch_T_GeV', {})); R = WH.CFG.get('epoch_rings', []); allc = [k for _, v, d in LAYERS for k in v + d]
    try:   # C185 breaking rule: units that hang on a physical break sit at the temperature the field gives that break
        import breaks as BK; T.update(BK.unit_T(cand))
    except Exception: pass
    def hottest(k):
        w = prev.get(k, {}).get('walls', {}); lz = [x for s in ('lo', 'hi') for x in w.get(s, []) if ':' in x]
        ts = [T.get(l.split(':')[0]) for l in lz if T.get(l.split(':')[0]) is not None]
        if ts: return max(ts)
        for i, (_, v, d) in enumerate(LAYERS):   # nothing caught yet: fall back to the particle ring it was born in
            if k in v + d: return [1e2, 1.0, 1e-3, 1e-12][i]
    rings = [[name, [], []] for _, name in R]
    for k in allc:
        t = hottest(k); i = next(j for j, (lo, _) in enumerate(R) if t >= lo)
        (rings[i][2] if any(k in d for _, _, d in LAYERS) else rings[i][1]).append(k)
    return [tuple(r) for r in rings if r[1] or r[2]]
def moved(a, b, k):   # C167: compare windows on the dial's own scale (log for dials that span decades)
    B = boxes_cache.get(k)
    if B and not is_lin(k, B) and min(list(a) + list(b)) > 0: return any(abs(math.log(x/y)) > 0.05 for x, y in zip(a, b))
    return any(abs(x - y) > 0.05*max(abs(x), abs(y), 1e-12) for x, y in zip(a, b))
boxes_cache = {}
def run(cand):
    pf = os.path.join(HERE, 'cloud_runs', f'C166_lungs_{cand}.json'); prev = {}
    if os.path.exists(pf):
        for L_ in json.load(open(pf))['layers'].values(): prev.update(L_['containers'])
    else:
        kf = os.path.join(HERE, 'cloud_runs', f'C162_knob_fits_{cand}.json')
        if os.path.exists(kf): prev = {k: dict(window=v['window']) for k, v in json.load(open(kf))['windows'].items() if v.get('window') and not v.get('empty')}
    boxes_cache.update(boxes(cand)); t0 = time.time(); held = {}; rep = dict(candidate=cand, t=time.strftime('%Y-%m-%d %H:%M'), layers={}, leans=[])
    _RINGS = centre_rings if os.environ.get('CENTRE_OUT') == '1' else epoch_rings   # C273: centre-out filtration when the pinch engine asks for it
    for name, vis, dark in _RINGS(cand, prev):   # C167: from the Big Bang outward (or C273 centre out)
        vis = [k for k in vis if k not in ('xi_D', 'dark_proton')]; dark = [k for k in dark if k not in ('xi_D', 'dark_proton')]   # xi_D is set by knob_branch; the dark proton is derived from dark_mismatch - both breathe elsewhere
        if not vis and not dark: continue
        _fz = frozen(cand); members = [k for k in vis + dark if k not in _fz]   # C272: frozen knobs do not breathe
        if not members: continue
        # C199: outer rings are not 'off' while an inner ring breathes - they sit at their last centres (else a paired knob in a later ring, e.g. q_up for eps_up, reads as off and the inner knob sees a flat box)
        outer = {k: c_ for k in (kk for _, v_, d_ in _RINGS(cand, prev) for kk in v_ + d_) if k not in members and k not in held and k not in ('xi_D', 'dark_proton') for c_ in [centre_of(cand, k, prev)] if c_ is not None}
        res, log, centre = breathe_layer(cand, name, members, {**outer, **held}, prev)
        rep['layers'][name] = dict(visible=vis, dark_twin=dark, containers=res, beats=log)
        held.update(centre)   # the inner ring is held at its centres while the next ring breathes
        # LEANS: a container's window moves when the inner layer is held at its new centres vs the old -> who pushes whom
        for k, r_ in res.items():
            p = prev.get(k, {}).get('window')
            if p and moved(r_['window'], p, k): rep['leans'].append(dict(container=k, layer=name, was=p, now=r_['window']))
    # C175 CIRCULATION (Danny: the field is a fluid; the strings carry the flow back through the centre). Containers whose walls are held by the same lens are tied by a string.
    # A container whose window moved pushes along its strings: only the containers it is tied to breathe again (everything else held where it settled). Repeat until nothing
    # moves - the field is secure. Reported: circuits, how far the flow travelled, which strings carried it.
    allc = {k: v for L_ in rep['layers'].values() for k, v in L_['containers'].items()}
    def lens_of(v): return {x for s in ('lo', 'hi') for x in v.get('walls', {}).get(s, []) if ':' in x}
    strings = {k: {kk for kk, vv in allc.items() if kk != k and lens_of(v) & lens_of(vv)} for k, v in allc.items()}
    outer = [k for L_ in list(rep['layers'].values())[-2:] for k in L_['containers']]   # the flow starts at the outside (the sky and the dark wall) and returns through the strings
    moved_now = set(outer) | {x['container'] for x in rep['leans']}; circuits = []; centres = {k: v['centre'] for k, v in allc.items() if v.get('centre') is not None}
    for circuit in range(6):
        wave = sorted({kk for k in moved_now for kk in strings.get(k, set())} - {'xi_D', 'dark_proton'})
        if not wave: break
        held_c = {k: v for k, v in centres.items() if k not in wave}
        res_c, _, cen_c = breathe_layer(cand, f'circulation {circuit + 1}', wave, held_c, allc, max_beats=8)
        moved_now = {k for k, v in res_c.items() if moved(v['window'], allc[k]['window'], k)}
        circuits.append(dict(circuit=circuit + 1, breathed=wave, moved=sorted(moved_now), carried_by={k: sorted(lens_of(allc[k]) & set().union(*[lens_of(allc[j]) for j in strings.get(k, set())]))[:3] for k in moved_now}))
        for k, v in res_c.items(): allc[k] = v; centres[k] = v['centre']
        if not moved_now: break
    rep['circulation'] = dict(circuits=circuits, settled=not moved_now if circuits else True, strings={k: sorted(v) for k, v in strings.items() if v})
    for L_ in rep['layers'].values():   # the settled windows replace the one-way ones
        for k in L_['containers']:
            if k in allc: L_['containers'][k] = allc[k]
    # C167 CLOSING BREATH: every container of every ring squeezed at once (all walls on the same beat) - walls that move now are couplings between rings
    SUPERSEDED = {'xi_D': 'knob_branch'}   # same physics twice: the knob sets xi_D; dark_mismatch derives the dark proton - only one breathes jointly
    allprev = {k: v for L_ in rep['layers'].values() for k, v in L_['containers'].items() if not (k in SUPERSEDED and SUPERSEDED[k] in [kk for L2 in rep['layers'].values() for kk in L2['containers']])}
    joint, jlog, _ = breathe_layer(cand, 'JOINT all rings at once', list(allprev), {}, allprev, max_beats=10)
    rep['joint'] = dict(containers=joint, beats=jlog, cross_ring=[dict(container=k, ring_window=allprev[k]['window'], joint_window=v['window']) for k, v in joint.items()
                         if moved(v['window'], allprev[k]['window'], k)])
    # EXPLORER: the dark proton turned freely (it overrides the derived one while turned) - maps its homes; never held
    ex, _, _ = breathe_layer(cand, 'explore dark proton', ['dark_proton'], {k: v['centre'] for k, v in joint.items()}, prev, max_beats=8)
    rep['explore'] = ex
    # C168: the lungs ARE the compass now - write the master dials' bands in the compass file the gates and knots read
    import compass_field as CF
    walls = {}
    for k, v in {**{kk: vv for L_ in rep['layers'].values() for kk, vv in L_['containers'].items()}, **rep['joint']['containers']}.items():
        if k in CF.BOX and WH.CFG['candidates'][cand]['field']['master'].get(k) is not None:
            walls[k] = dict(band=tuple(v['window']), low=v['walls']['lo'] or ['box edge'], high=v['walls']['hi'] or ['box edge'], islands=v.get('islands'))
    M = WH.CFG['candidates'][cand]['field']['master']
    json.dump(dict(state={k: M.get(k) for k in walls}, history=[dict(cycle=1, order=list(walls), moved=[], walls=walls, source='lungs C168')]), open(os.path.join(HERE, 'cloud_runs', f'C139_compass_{cand}.json'), 'w'), indent=1, default=float)
    rep['seconds'] = time.time() - t0; json.dump(rep, open(pf, 'w'), indent=1, default=float); return rep
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_onehost', 'quiver_mirror']):
        r = run(c); print(f"== {c}: breath centre -> out in {r['seconds']:.0f} s")
        for name, L_ in r['layers'].items():
            print(f"  {name}: {len(L_['containers'])} containers, {len(L_['beats'])} beats, not solid both ways: {[k for k, v in L_['containers'].items() if not v['solid']]}")
        print('  leans (windows that moved when the inner rings were held at their new centres):', [(x['container'], [round(v, 4) for v in x['now']]) for x in r['leans']][:10])
        cc = r.get('circulation', {}); print(f"  circulation through the strings: {len(cc.get('circuits', []))} circuit(s), settled: {cc.get('settled')}", [(c['circuit'], len(c['breathed']), c['moved']) for c in cc.get('circuits', [])])
        print('  explorer dark proton:', {k: ([round(x, 4) for x in v['window']], 'solid' if v['solid'] else 'NOT solid (second home)') for k, v in r.get('explore', {}).items()})
        print('  closing joint breath: cross-ring couplings', [(x['container'], [round(v, 4) for v in x['joint_window']]) for x in r['joint']['cross_ring']][:10])
