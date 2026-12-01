"""C343 the stepper (Danny 16:41): place knobs -> twist them -> connect them -> contain them, one light at a time, stepping until a pass changes nothing.
  place   : at the target light, put a probe knob on every numeric input wire of its unit (a local scale factor on that wire only) plus every
            board knob that reaches it (C341 map); keep the ones that move the light's margin.
  twist   : move the kept knobs together (coordinate + pair-rotation steps in ln-space) to drive the target IN while every other IN light stays IN.
  connect : a local wire fix is only real if the source of that number agrees: the same factor is applied globally (to the dial / every reader
            of that value) and the board is re-spun; what breaks is the price of the connection.
  contain : at the twisted point, bisect each knob's window (all lights IN) -> the box that holds the fix.
Every step is a toggle (STEPS). Wire knobs are DIAGNOSTICS (what physics would have to supply), never adoptions: nothing is written to the board.
Teeth: (1) wire factor 1 reproduces the board exactly; (2) a light broken on purpose (b_tau, knob x1.6) is stepped back IN."""
import json, math, os
def pending(e):
    """C344 bug fix: lights whose background job has no result for this state yet (CMB cache keyed by inputs) are PENDING, not broken"""
    return {'U76:cmb_spectra'} if e['values'].get('cmb_stale') == 1.0 else set()
_DIALS = {}
STEPS = dict(place=True, twist=True, connect=True, contain=True)
CAND, STATE = 'quiver_onehost_lbu', 'cloud_runs/C191_fitall_quiver_onehost_lbu.json'

def unit_of(C, light):
    p = light.split(':')[0] + ' '
    for n in C.B.order:
        if n.startswith(p): return n

def evaluate(C, st, wires=None, glob=None, cand=CAND):
    """wires: {(unit, input): factor} local; glob: {dial: factor} applied to the dial before the spin (every reader sees it)"""
    wires, glob = dict(wires or {}), dict(glob or {})
    dk = (cand, repr(sorted(st.items())))
    if _DIALS.get('k') != dk: _DIALS.update(k=dk, v=C.dials(cand, st))   # C344: dials computed once per state, not per probe
    d, F = dict(_DIALS['v'][0]), _DIALS['v'][1]
    for k, f in glob.items():
        if isinstance(d.get(k), (int, float)): d[k] = d[k]*f
    by = {}
    for (u, i), f in wires.items(): by.setdefault(u, {})[i] = f
    def wrap(n, sc):
        fn = C.fns[n]; return lambda **kw: fn(**{k: (v*sc[k] if k in sc and isinstance(v, (int, float)) and not isinstance(v, bool) else v) for k, v in kw.items()})
    C.override = {u.split()[0]: wrap(u, sc) for u, sc in by.items()}
    C._uctx = {u.split()[0]: 'step:' + repr(sorted(sc.items())) for u, sc in by.items()}   # only wrapped units miss the memo; glob dials change inputs, so memo stays exact
    try: done, recs, vals = C.spin(d)
    finally: C.override = {}; C._uctx = {}
    return C._finish(done, recs, vals, d, F)

def _m(e, l):
    r = e['residuals'].get(l, {}); m = r.get('margin')
    if isinstance(m, (int, float)): return m
    return {'IN': -1.0, 'EDGE': 0.5, 'OUT': 2.0}.get(e['lights'].get(l), 2.0)   # discrete lights: status as a coarse margin

def _apply(st, x, base_wires):
    s, w, g = dict(st), dict(base_wires), {}
    for k, lx in x.items():
        if k[0] == 'knob': s[k[1]] = st[k[1]]*math.exp(lx)
        elif k[0] == 'wire': w[(k[1], k[2])] = math.exp(lx)
        else: g[k[1]] = math.exp(lx)
    return s, w, g

def place(C, st, base, light, kmap=None):
    u = unit_of(C, light); ins, _ = C.B._io(u); out = []
    cands = [('wire', u, i) for i in ins if isinstance(base['values'].get(i), (int, float)) and not isinstance(base['values'].get(i), bool) and base['values'].get(i)]
    if kmap: cands += [('knob', 'knob_' + k) for k, p in kmap['knobs'].items() if light in p['moved'] or light in p['flips']]
    m0 = _m(base, light)
    for c in cands:
        ms = [_m(evaluate(C, *_apply(st, {c: s}, {})[:2]), light) for s in (math.log(4), -math.log(4))] if c[0] == 'wire' else \
             [_m(C.evaluate(CAND, _apply(st, {c: s}, {})[0]), light) for s in (math.log(4), -math.log(4))]
        if any(abs(m - m0) > 1e-9 for m in ms): out.append(dict(knob=c, up=ms[0] - m0, down=ms[1] - m0))
    return out

def _score(C, st, base, light, x, keep):
    s, w, g = _apply(st, x, {}); e = evaluate(C, s, w, g)
    broke = [l for l in keep if e['lights'].get(l) != 'IN' and l not in pending(e)]
    return _m(e, light) + 10.0*len(broke), e, broke

def twist(C, st, base, light, placed, rounds=6, step=math.log(4)):
    keep = [l for l in base['scored'] if base['lights'][l] == 'IN' and l != light]
    ks = [p['knob'] for p in placed]; x = {k: 0.0 for k in ks}; f, e, br = _score(C, st, base, light, x, keep); h = step
    for _ in range(rounds):
        moved = False
        for k in ks:   # coordinate steps
            for sgn in (1, -1):
                y = dict(x); y[k] += sgn*h; fy, ey, by = _score(C, st, base, light, y, keep)
                if fy < f - 1e-12: x, f, e, br, moved = y, fy, ey, by, True
        for i, a in enumerate(ks):   # pair rotations: two knobs turned together (the twist)
            for b in ks[i + 1:]:
                for sa, sb in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    y = dict(x); y[a] += sa*h/2; y[b] += sb*h/2; fy, ey, by = _score(C, st, base, light, y, keep)
                    if fy < f - 1e-12: x, f, e, br, moved = y, fy, ey, by, True
        if _m(e, light) < 0 and not br: break
        if not moved: h /= 2
        if h < 1e-3: break
    return dict(x={repr(k): v for k, v in x.items()}, factors={repr(k): math.exp(v) for k, v in x.items()}, margin=_m(e, light), status=e['lights'].get(light),
                broke=br, closed=bool(e['lights'].get(light) == 'IN' and not br)), x

def connect(C, st, base, light, x):
    """a wire factor is replaced by the same factor on the dial of that name (global); report what the global version breaks"""
    keep = [l for l in base['scored'] if base['lights'][l] == 'IN' and l != light]; d0, _ = C.dials(CAND, st); out = {}
    for k, lx in x.items():
        if k[0] != 'wire' or abs(lx) < 1e-9: continue
        if k[2] not in d0: out[repr(k)] = dict(global_source=None, note='computed by another unit (not a dial): the fix must come from that unit'); continue
        e = evaluate(C, st, glob={k[2]: math.exp(lx)}); out[repr(k)] = dict(global_source=k[2], target=e['lights'].get(light), broke=[l for l in keep if e['lights'].get(l) != 'IN' and l not in pending(e)], pending=sorted(pending(e)))
    return out

def contain(C, st, base, light, x, steps=6):
    keep = [l for l in base['scored'] if base['lights'][l] == 'IN' and l != light] + [light]; box = {}
    for k in x:
        lim = {}
        for sgn in (1, -1):
            lo, hi = 0.0, math.log(4)
            ok = lambda t: (lambda e: all(e['lights'].get(l) == 'IN' or l in pending(e) for l in keep))(evaluate(C, *_apply(st, {**x, k: x[k] + sgn*t}, {})))
            if ok(hi): lim[sgn] = math.exp(x[k] + sgn*hi); continue
            if not ok(0.0): lim[sgn] = None; continue
            for _ in range(steps):
                mid = (lo + hi)/2; lo, hi = (mid, hi) if ok(mid) else (lo, mid)
            lim[sgn] = math.exp(x[k] + sgn*lo)
        box[repr(k)] = (lim[-1], lim[1])
    return box

def run(lights=None, out='cloud_runs/C343_stepper.json', st=None, max_passes=3):
    from sieve import core as CO
    C = CO.Core(); st = st or json.load(open(STATE))['state']; base = C.evaluate(CAND, st)
    kmap = json.load(open('cloud_runs/C341_knobmap.json')) if os.path.exists('cloud_runs/C341_knobmap.json') else None
    lights = lights or [l for l in base['scored'] if base['lights'][l] != 'IN']; res = {}
    for p in range(max_passes):
        changed = False
        for l in lights:
            if l in res and res[l].get('twist', {}).get('closed'): continue
            r = res.setdefault(l, {})
            if STEPS['place']: r['placed'] = place(C, st, base, l, kmap)
            if not r.get('placed'): r['verdict'] = 'nothing on the board moves this light (no wire, no knob)'; continue
            if STEPS['twist']: r['twist'], x = twist(C, st, base, l, r['placed']); changed |= r['twist']['closed']
            else: x = {}
            if STEPS['connect']: r['connect'] = connect(C, st, base, l, x)
            if STEPS['contain'] and r.get('twist', {}).get('closed'): r['contain'] = contain(C, st, base, l, x)
            r['placed'] = [dict(p_, knob=repr(p_['knob'])) for p_ in r['placed']]
        if not changed: break
    json.dump(dict(steps=STEPS, results=res), open(out, 'w'), indent=1, default=str); return res

def teeth():
    from sieve import core as CO
    C = CO.Core(); st = json.load(open(STATE))['state']; base = C.evaluate(CAND, st)
    u = unit_of(C, 'U42:b_tau'); i = C.B._io(u)[0][0]
    same = evaluate(C, st, {(u, i): 1.0})['lights'] == base['lights']
    broken = dict(st, knob_btau=st['knob_btau']*1.6); bb = C.evaluate(CAND, broken)
    kmap = json.load(open('cloud_runs/C341_knobmap.json'))
    pl = [p for p in place(C, broken, bb, 'U42:b_tau', kmap) if p['knob'][0] == 'knob']
    tw, _ = twist(C, broken, bb, 'U42:b_tau', pl)
    return bool(same and bb['lights']['U42:b_tau'] != 'IN' and tw['closed']), dict(identity=same, broken=bb['lights']['U42:b_tau'], restored=tw['status'], factors=tw['factors'])

if __name__ == '__main__':
    import sys; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    r = run([a for a in sys.argv[1:] if ':' in a] or None)
    for l, x in r.items(): print(l, '| placed', len(x.get('placed', [])), '| twist', {k: x.get('twist', {}).get(k) for k in ('closed', 'status', 'margin', 'broke', 'factors')}, '|', x.get('verdict', ''), '| connect', x.get('connect'))

# ---- C344 attach (Danny 16:45): hang every other string of the board on the light's input wires, in different ways, and see what closes.
ATTACH_WAYS = ('replace', 'times', 'over')   # input <- v ; input <- input * v/v_rec... (scale-free: ratio to its own record is 1, so use v directly) ; input <- input / v
def attach(C, st, base, light, span=1e3, control=200, seed=344):
    import numpy as np
    u = unit_of(C, light); ins, _ = C.B._io(u); V = base['values']; keep = [l for l in base['scored'] if base['lights'][l] == 'IN' and l != light]
    num = {k: float(v) for k, v in V.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and 1e-300 < abs(v) < 1e300}
    hits, tried, ctrl_hits, ctrl_tried = [], 0, 0, 0; rng = np.random.default_rng(seed)
    def test(i, new):
        x0 = V[i]; f = new/x0 if x0 else None
        if f is None or not (f == f) or f <= 0: return None
        e = evaluate(C, st, {(u, i): f}); return e['lights'].get(light) == 'IN', [l for l in keep if e['lights'].get(l) != 'IN' and l not in pending(e)]
    for i in ins:
        x0 = num.get(i)
        if x0 is None: continue
        for k, v in num.items():
            if k == i or k.startswith(('light_', 'pull_', 'margin_')): continue
            for way, new in (('replace', v), ('times', x0*abs(v)), ('over', x0/abs(v))):
                if way == 'replace' and (v*x0 <= 0 or abs(math.log(abs(v)) - math.log(abs(x0))) > math.log(span)): continue
                if way != 'replace' and not (1/span <= abs(v) <= span) or abs(v) == 1.0: continue
                r = test(i, new); tried += 1
                if r and r[0]: hits.append(dict(input=i, string=k, way=way, value=new, factor=new/x0, broke_local=r[1]))
        lo, hi = x0/span, x0*span   # chance control: random numbers on the same log span
        for z in np.exp(rng.uniform(math.log(abs(lo)), math.log(abs(hi)), control))*math.copysign(1, x0):
            r = test(i, float(z)); ctrl_tried += 1; ctrl_hits += bool(r and r[0])
    for h in hits:   # connect: hang the same string globally where the input is a dial
        d0, _ = C.dials(CAND, st)
        if h['input'] in d0:
            e = evaluate(C, st, glob={h['input']: h['factor']}); h['global'] = dict(target=e['lights'].get(light), broke=[l for l in keep if e['lights'].get(l) != 'IN' and l not in pending(e)], pending=sorted(pending(e)))
        else: h['global'] = 'input is computed by another unit, not a dial'
    return dict(unit=u, inputs=ins, tried=tried, hits=len(hits), hit_rate=len(hits)/max(tried, 1), control_rate=ctrl_hits/max(ctrl_tried, 1), clean_local=[h for h in hits if not h['broke_local']], all_hits=hits)
