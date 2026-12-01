"""C272 PINCH ENGINE (Danny 2026-12-01 07:48: "take the entire thing and get it as close to complete as you can every time you look at it. Every part at once.")
One pass pinches the WHOLE field on every live candidate at once, on every core, then repeats until a pass changes nothing (a fixed point).

  1. CENSUS     every knob on every candidate is pushed to both ends of its box and to off; the lights that move are recorded.
                A knob that moves no light at any of the three is DEAD: frozen at off (lungs/fit-all skip it, the parameter count drops).
                Every other knob is graded by how tightly the data pins it (window/box from the last fit).
  2. CHORD      a joint re-centre around each candidate's string point (W0 x{0.8,1,1.25}, g_s x{0.985,1,1.015}, p +-0.04): at every point
                every dial refits (chord_joint.work); all candidates' points share one process pool.
  3. SQUEEZE    a candidate whose best chord point beats its current fit is moved there (master dials + seeded state) and squeezed by the
                composer (never-backward fit-all, no DB writes).
  4. SORT       walls present at every chord point of a candidate are OFF the chord: no dial reaches them -> the NEEDS-PHYSICS list.
  5. REPORT     cloud_runs/PINCH_<pass>.json and PINCH_REPORT.md; PINCH_STATE.json carries the frozen knobs.

Speed rules (Danny's standing rule): run alone on the machine (the caller stops the auto tracks first), WHEEL_NORECORD for every spin,
one spawn pool with a worker per core, every independent spin in that pool, the composer only where a candidate actually moved.
python pinch.py [cand ...] [--passes=N]"""
import json, os, sys, time, math, re, subprocess, itertools
os.environ['WHEEL_NORECORD'] = '1'; os.environ.setdefault('CENTRE_OUT', '1')   # C273: the pinch breathes centre-out (string chord held, rings by dependency)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CR = os.path.join(HERE, 'cloud_runs'); PS = os.path.join(CR, 'PINCH_STATE.json')

def _state(c): return json.load(open(os.path.join(CR, f'C191_fitall_{c}.json')))['state']

def census_task(a):   # (cand, knob) -> lights moved at lo / hi / off
    c, k = a; os.environ['LB_TRACK'] = f'_pc{os.getpid()}'
    import lungs as LG
    st = _state(c); B = LG.boxes(c)
    if k not in B: return c, k, None
    s0, L0 = LG.score(c, st); moved = {}
    for tag, x in (('lo', B[k][0]), ('hi', B[k][1]), ('off', 0.0)):
        try: s, L = LG.score(c, dict(st, **{k: x}))
        except Exception as e: moved[tag] = ['CRASH:' + type(e).__name__]; continue
        f = sorted(kk for kk in set(L) | set(L0) if L.get(kk) != L0.get(kk))
        if f: moved[tag] = f
    return c, k, moved

def chord_task(a):
    import chord_joint as CJ; r = CJ.work(a); r['_c'] = a[0]; return r   # the row carries its candidate

def set_master(c, W0, gs, p):   # minimal text edit of the candidate's master block (the file keeps its own layout)
    f = os.path.join(HERE, 'wheel_config.json'); s = open(f).read(); i = s.index('"%s": {' % c); j = s.index('"master": {', i); k = s.index('}', j); blk = s[j:k]
    for key, val in (('W0', W0), ('g_s', gs), ('p', p)):
        if re.search(r'"%s":\s*[-0-9.eE+]+' % key, blk): blk = re.sub(r'("%s":\s*)[-0-9.eE+]+' % key, r'\g<1>%r' % val, blk, count=1)
        else: blk = blk.replace('"master": {', '"master": {"%s": %r, ' % (key, val), 1)
    s = s[:j] + blk + s[k:]; json.loads(s); open(f, 'w').write(s)

def one_pass(cands, n):
    from multiprocessing import get_context
    import lungs as LG, wheel as WH
    t0 = time.time(); P = json.load(open(PS)) if os.path.exists(PS) else {'frozen': {}, 'passes': []}
    rep = dict(pass_=n, t=time.strftime('%Y-%m-%d %H:%M'), candidates={})
    # 1 CENSUS (all candidates x all knobs in one pool)
    jobs = [(c, k) for c in cands for k in LG.boxes(c) if (k.startswith('knob_') or k in ('xi_D', 'lamHD', 'theta2_D', 'dark_mismatch', 'thread_amp')) and k not in LG.frozen(c)]   # C278: frozen knobs are not re-censused
    # 2 CHORD jobs (built now so both stages share one pool)
    cj = []
    for c in cands:
        st = _state(c); W0, gs, p = st.get('W0'), st.get('g_s'), st.get('p')
        m = WH.CFG['candidates'][c]['field']['master']; W0 = W0 or m.get('W0', 10.0); gs = gs or m.get('g_s', 0.12); p = p or m.get('p', 1.0)
        cj += [(c, float(W0*a), float(gs*b), float(min(max(p + d, 0.3), 1.5))) for a, b, d in itertools.product((0.8, 1.0, 1.25), (0.985, 1.0, 1.015), (-0.04, 0.0, 0.04))]
    with get_context('spawn').Pool(os.cpu_count() or 2) as pool:
        cens = pool.map(census_task, jobs, chunksize=4)
        chord = pool.map(chord_task, cj, chunksize=1)
    t1 = time.time()
    newly_frozen = {}
    for c in cands:
        dead = sorted(k for cc, k, mv in cens if cc == c and mv is not None and not mv)
        live = {k: mv for cc, k, mv in cens if cc == c and mv}
        fz = P['frozen'].setdefault(c, {})
        for k in dead:
            if k not in fz: fz[k] = 0.0; newly_frozen.setdefault(c, []).append(k)
        rows = [r for r in chord if r.get('state') and abs(r['W0']) > 0 and r.get('score', 1e9) < 1e6 and r_c(r, c)]
        cur_s, cur_L = LG.score(c, _state(c)); best = min(rows, key=lambda r: r['score']) if rows else None
        off_chord = sorted(set.intersection(*[set(r['not_in']) for r in rows])) if rows else []
        knob_reach = {x for mv in live.values() for v_ in mv.values() for x in v_}   # C275: lights some knob can move
        needs_physics = [w for w in off_chord if w not in knob_reach]; knob_fixable = [w for w in off_chord if w in knob_reach]
        moved = False
        if best and best['score'] < cur_s:
            set_master(c, best['W0'], best['g_s'], best['p'])
            F = json.load(open(os.path.join(CR, f'C191_fitall_{c}.json'))); F['state'] = best['state']; F['history'].append(dict(step=f'pinch pass {n} chord', score=best['score']))
            json.dump(F, open(os.path.join(CR, f'C191_fitall_{c}.json'), 'w'), indent=1, default=float); moved = True
        rep['candidates'][c] = dict(score_before=cur_s, not_in_before={k: v for k, v in cur_L.items() if v != 'IN'}, chord_best=None if not best else
                                   {x: best[x] for x in ('W0', 'g_s', 'p', 'score', 'n_not_in', 'n_out')}, moved=moved, dead_knobs=dead,
                                   knobs_that_move_lights={k: sorted({x for v in mv.values() for x in v})[:6] for k, mv in live.items()},
                                   needs_physics_off_chord=needs_physics, off_chord_but_knob_fixable=knob_fixable)
    # 3 SQUEEZE where a candidate moved (each composer uses the whole machine)
    for c in cands:
        if rep['candidates'][c]['moved'] or newly_frozen.get(c):
            subprocess.run([sys.executable, os.path.join(HERE, 'composer.py'), c, '--keep-slow'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        s, L = LG.score(c, _state(c)); rep['candidates'][c].update(score_after=s, not_in_after={k: v for k, v in L.items() if v != 'IN'})
    # 4b SOLID LOCK (C274, Danny 07:57: "as each point gets solid, simplify it so you don't have to go back in"): a dial whose window (both walls) is
    # <= 2% of its box and moved <= 10% of its own width since the last pass is locked at its centre; reopened when its physics/data signature changes
    sig = LG._solid_sig()
    if P.get('solid_sig') != sig: P['solid'] = {}; P['solid_sig'] = sig   # code or data changed -> every lock reopens
    newly_solid = {}
    for c in cands:
        try: Ct = json.load(open(os.path.join(CR, f'CONTAINERS_{c}.json')))
        except Exception: continue
        B = LG.boxes(c); prevw = P.setdefault('windows', {}).setdefault(c, {}); sol = P['solid'].setdefault(c, {})
        for k, v in Ct.items():
            w = v.get('window'); bx = B.get(k)
            if not w or not bx or k in sol or w[0] is None or w[1] is None: continue
            lin = LG.is_lin(k, bx)
            if not lin and (w[0] <= 0 or bx[0] <= 0): continue
            width = (w[1] - w[0]) if lin else math.log(w[1]/w[0]); boxw = (bx[1] - bx[0]) if lin else math.log(bx[1]/bx[0])
            pw = prevw.get(k)
            if pw and boxw > 0 and width/boxw <= 0.02:
                shift = (abs(w[0] - pw[0]) + abs(w[1] - pw[1])) if lin else (abs(math.log(w[0]/pw[0])) + abs(math.log(w[1]/pw[1])))
                if shift <= 0.10*max(width, 1e-300):
                    sol[k] = dict(value=LG.mid(lin, w[0], w[1]), window=w, locked=rep['t']); newly_solid.setdefault(c, []).append(k)
            prevw[k] = w
    rep['newly_solid'] = newly_solid
    rep['seconds'] = dict(census_chord=round(t1 - t0), total=round(time.time() - t0)); rep['newly_frozen'] = newly_frozen
    P['passes'].append(dict(n=n, t=rep['t'], newly_frozen=newly_frozen, scores={c: (rep['candidates'][c]['score_before'], rep['candidates'][c]['score_after']) for c in cands}))
    json.dump(P, open(PS, 'w'), indent=1); json.dump(rep, open(os.path.join(CR, f'PINCH_{n}.json'), 'w'), indent=1, default=float)
    changed = bool(newly_frozen) or bool(newly_solid) or any(rep['candidates'][c]['score_after'] < rep['candidates'][c]['score_before'] for c in cands)
    return rep, changed

def r_c(r, c): return r.get('_c', c) == c   # chord rows carry no candidate key; filled below

def report(reps):
    L = ['# PINCH REPORT', '']
    for rep in reps:
        L.append(f"## pass {rep['pass_']} ({rep['t']}, {rep['seconds']['total']} s)")
        for c, v in rep['candidates'].items():
            L.append(f"- **{c}**: score {v['score_before']} -> {v['score_after']}; not IN {len(v['not_in_before'])} -> {len(v['not_in_after'])} {sorted(v['not_in_after'])}")
            if v['dead_knobs']: L.append(f"  - dead knobs (frozen, out of the fit): {v['dead_knobs']}")
            if v['needs_physics_off_chord']: L.append(f"  - NEEDS PHYSICS (no chord point and no knob moves them): {v['needs_physics_off_chord']}")
            if v.get('off_chord_but_knob_fixable'): L.append(f"  - off the chord but a knob moves them (fit, next pass): {v['off_chord_but_knob_fixable']}")
        if rep.get('newly_solid'): L.append(f"- newly SOLID (locked at their centre; reopen if physics/data change): {rep['newly_solid']}")
    open(os.path.join(CR, 'PINCH_REPORT.md'), 'w').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    import breathe_all as BA
    cands = [a for a in sys.argv[1:] if not a.startswith('--')] or BA.live_cands()
    npass = int(next((a.split('=')[1] for a in sys.argv if a.startswith('--passes=')), 3)); reps = []
    import machine_lock as ML
    for n in range(1, npass + 1):
        with ML.hold('pinch'): rep, changed = one_pass(cands, n)   # C277: the pass has the machine; the tracks wait
        reps.append(rep); report(reps)
        print(f"pass {n}: " + '; '.join(f"{c} {v['score_before']}->{v['score_after']} ({len(v['not_in_after'])} not IN, dead {len(v['dead_knobs'])}, off-chord {v['needs_physics_off_chord']})" for c, v in rep['candidates'].items()) + f" [{rep['seconds']['total']} s]", flush=True)
        if not changed: print('fixed point: a pass changed nothing', flush=True); break
