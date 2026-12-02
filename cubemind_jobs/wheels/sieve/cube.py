"""C347 the cube (Danny 17:17-17:18): split the light beam into its visible and dark halves, flip it, turn it, and after every move find where the
two halves attach in the middle, then build outward from that shape ring by ring.
  sides   : VISIBLE = the board's knobs (not zD); DARK = the dark-sector strings (dilations, temperature ratio, laces, confinement) + knob_zD;
            CENTRE = the hub every scale hangs on (Vol, W0, m32, g_s).
  moves   : I (as is) · S split-fold (dark folded onto visible: every dilation -> 1, xi_D -> 1) · F flip (dark mirrored through visible: x -> 1/x for
            dilations and xi_D) · T turn (dark_sign / every signed dark lace reversed in sign) · and their compositions up to DEPTH.
  measure : per orientation - the board (score, not IN), the MIDDLE = lights both halves reach, CENTRE-attached lights, the axes (rank,
            stiffest directions, all knobs at once), and the SHELLS = rings grown outward from the middle (light -> strings that move it -> lights).
Dark strings are moved through core.glob (after the field is built), so every reader sees the move. Teeth: I = the record; F.F = I; S is idempotent."""
import json, math, os, itertools
import numpy as np
DEPTH = 2
REFIT = True   # toggle: refit every orientation (the twist back to the numbers)
DARK = ('dD_p', 'dD_e', 'dD_a', 'dD_h', 'dD_nu', 'xi_D', 'kappa_D', 'eps_D', 'lamHD', 'theta2_D', 'LamD_ratio')
DILATE = ('dD_p', 'dD_e', 'dD_a', 'dD_h', 'dD_nu', 'xi_D')
SIGNED = ('kappa_D',)
CENTRE = ('Vol', 'W0_m', 'm32', 'gs_m')
H = 0.05

def S(v): return {k: (1.0 if k in DILATE else x) for k, x in v.items()}
def F(v): return {k: (1/x if k in DILATE and x else x) for k, x in v.items()}
def T(v): return {k: (-x if k in SIGNED else x) for k, x in v.items()}
MOVES = dict(S=S, F=F, T=T)

def orient(v0, word):
    v = dict(v0)
    for c in word: v = MOVES[c](v)
    return v

def _touch(C, cand, st, glob0, key, kind):
    """lights a string moves (margin change at +-H, or status change at x4 / x1/4)"""
    out = set(); base = C.evaluate(cand, st)
    for f in (math.exp(H), math.exp(-H), 4.0, 0.25):
        if kind == 'knob': C.glob = dict(glob0); e = C.evaluate(cand, dict(st, **{key: st[key]*f}))
        else: C.glob = dict(glob0, **{key: glob0.get(key, 1.0)*f}); e = C.evaluate(cand, st)
        for l in base['scored']:
            a, b = base['residuals'].get(l, {}).get('margin'), e['residuals'].get(l, {}).get('margin')
            if base['lights'][l] != e['lights'].get(l) or (isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) > 1e-9): out.add(l)
    C.glob = dict(glob0); return out

def shells(links, middle, n=6):
    """rings outward from the middle: ring k+1 = lights reached by any string that reaches ring k"""
    seen, ring, out = set(middle), set(middle), [sorted(middle)]
    for _ in range(n):
        strings = {s for s, ls in links.items() if ls & ring}; nxt = set().union(*(links[s] for s in strings)) - seen if strings else set()
        if not nxt: break
        out.append(sorted(nxt)); seen |= nxt; ring = nxt
    return out

def run_serial(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C347_cube.json', only=None):
    from sieve import core as CO, axes as AX, stepper as SP
    C = CO.Core(); st = json.load(open(state_file))['state']; e0 = C.evaluate(cand, st); v0 = {k: e0['dials'][k] for k in DARK if isinstance(e0['dials'].get(k), (int, float))}
    knobs = [k for k, x in sorted(st.items()) if k.startswith('knob_') and k not in AX.SKIP and isinstance(x, (int, float)) and x != 0]
    words = [''] + [''.join(w) for d in range(1, DEPTH + 1) for w in itertools.product('SFT', repeat=d)]
    res = dict(record_dark=v0, orientations={}); seen_states = {}
    for w in words:
        if only is not None and (w or 'I') not in only: continue
        v = orient(v0, w); glob0 = {k: (v[k]/v0[k] if v0[k] else 1.0) for k in v0}
        sig = json.dumps({k: round(x, 12) for k, x in sorted(v.items())})
        if sig in seen_states: res['orientations'][w or 'I'] = dict(same_as=seen_states[sig]); continue
        seen_states[sig] = w or 'I'; C.glob = dict(glob0); e = C.evaluate(cand, st)
        vis = {k: _touch(C, cand, st, glob0, k, 'knob') for k in knobs if k != 'knob_zD'}
        drk = {k: _touch(C, cand, st, glob0, k, 'dark') for k in v0}; drk['knob_zD'] = _touch(C, cand, st, glob0, 'knob_zD', 'knob') if 'knob_zD' in st else set()
        cen = {k: _touch(C, cand, st, glob0, k, 'dark') for k in CENTRE if isinstance(e['dials'].get(k), (int, float))}
        Lv, Ld = set().union(*vis.values()), set().union(*drk.values()); middle = Lv & Ld
        links = {**vis, **drk, **cen}
        C.glob = dict(glob0); lights = sorted(e['scored']); J = AX.jacobian(C, cand, st, knobs, lights); s_ = np.linalg.svd(J, compute_uv=False)
        res['orientations'][w or 'I'] = dict(
            dark={k: v[k] for k in DILATE if k in v}, score=e['score'], not_in=sorted(l for l in e['scored'] if e['lights'][l] != 'IN' and l not in SP.pending(e)),
            pending=sorted(SP.pending(e)), middle=sorted(middle), visible_only=len(Lv - Ld), dark_only=len(Ld - Lv),
            centre_attached=sorted(set().union(*cen.values())) if cen else [], strings_in_middle=sorted(s for s, ls in links.items() if ls & middle),
            shells=shells(links, middle), axes_rank=int(np.sum(s_ > 1e-6*max(s_[0], 1e-30))), stiffest=[float(x) for x in s_[:4]])
        if REFIT:   # C347 D1 (Danny 17:20): after the move, let the board move and twist however it needs to get the numbers right
            from sieve import fit as FT
            C.glob = dict(glob0); P = FT.Problem(C, cand, st); u0 = P.to_u(st); ev0 = P.eval(u0)
            u, ev, J, hist = FT.lm(P, u0, log=lambda *a: None); s1 = P.to_state(u)
            moved = sorted(((abs(math.log(abs(s1[k]/st[k]))) if isinstance(st.get(k), (int, float)) and st[k] and s1.get(k) and s1[k]/st[k] > 0 else 0.0, k) for k in s1), reverse=True)[:6]
            res['orientations'][w or 'I']['refit'] = dict(score_before=ev0['score'], score_after=ev['score'], not_in_after=sorted(k for k, x in ev['lights'].items() if x != 'IN'),
                                                          most_moved=[(k, round(math.exp(m), 4)) for m, k in moved if m > 1e-6], evals=P.nevals)
        C.glob = {}
    if out: json.dump(res, open(out, 'w'), indent=1, default=float)
    return res

def _job(args): return run_serial(args[0], args[1], None, set(args[2]))
def run(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C347_cube.json'):
    """C359 speed: the distinct orientations are independent - split across every core, then merged (same_as links rebuilt here)"""
    from multiprocessing import get_context
    from sieve import core as CO
    C = CO.Core(); st = json.load(open(state_file))['state']; e0 = C.evaluate(cand, st); v0 = {k: e0['dials'][k] for k in DARK if isinstance(e0['dials'].get(k), (int, float))}
    words = [''] + [''.join(w) for d in range(1, DEPTH + 1) for w in itertools.product('SFT', repeat=d)]; seen, same, distinct = {}, {}, []
    for w in words:
        sig = json.dumps({k: round(x, 12) for k, x in sorted(orient(v0, w).items())})
        if sig in seen: same[w or 'I'] = seen[sig]
        else: seen[sig] = w or 'I'; distinct.append(w or 'I')
    n = min(os.cpu_count() or 2, len(distinct)); groups = [distinct[i::n] for i in range(n)]
    with get_context('fork').Pool(n) as P: parts = P.map(_job, [(cand, state_file, g) for g in groups])
    res = dict(record_dark=parts[0]['record_dark'], orientations={})
    for w in [x or 'I' for x in words]:
        if w in same: res['orientations'][w] = dict(same_as=same[w])
        else: res['orientations'][w] = next(p['orientations'][w] for p in parts if w in p['orientations'])
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

def teeth():
    v = dict(dD_p=5509.3, dD_e=5.7e5, xi_D=0.2, kappa_D=1e-3, lamHD=3e-7)
    ff = orient(v, 'FF'); ok1 = all(abs(ff[k] - v[k]) <= 1e-12*abs(v[k]) for k in v)
    ok2 = orient(v, 'SS') == orient(v, 'S'); ok3 = orient(v, 'TT') == v
    from sieve import core as CO
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; a = C.evaluate('quiver_onehost_lbu', st)
    C.glob = {k: 1.0 for k in DARK}; b = C.evaluate('quiver_onehost_lbu', st); C.glob = {}
    ok4 = a['lights'] == b['lights']
    return ok1 and ok2 and ok3 and ok4, dict(flip_twice=ok1, fold_idempotent=ok2, turn_twice=ok3, identity_is_record=ok4)

if __name__ == '__main__':
    import sys, time; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    t = time.time(); r = run()
    for w, o in r['orientations'].items():
        if 'same_as' in o: print('%-3s = %s' % (w, o['same_as'])); continue
        print('%-3s score %-4s notIN %-2d middle %-2d (%s) vis-only %-3d dark-only %-3d shells %s rank %d' % (w, o['score'], len(o['not_in']), len(o['middle']), ','.join(x.split(':')[1] for x in o['middle'][:5]), o['visible_only'], o['dark_only'], [len(s) for s in o['shells']], o['axes_rank']))
        if o.get('refit'): print('     refit: score %s -> %s, not IN after %s, moved %s' % (o['refit']['score_before'], o['refit']['score_after'], [x.split(':')[1] for x in o['refit']['not_in_after']], o['refit']['most_moved'][:3]))
    print('seconds', round(time.time() - t, 1))
