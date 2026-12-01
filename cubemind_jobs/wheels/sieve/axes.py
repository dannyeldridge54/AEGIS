"""C346 multi-axial probe (Danny 17:13: inwards and outwards, every direction, up and down).
Every knob at once: the Jacobian of every scored light's margin against ln(knob) (central differences), split by SVD into principal axes
(each axis = a combined direction through all knobs; the singular value = how hard the board pushes back along it). Each axis is walked
both ways (out: +, in: -) by bisection to the first light that breaks; the lights that load on an axis are the poles that interact along it.
Pending lights (CMB cache) are not breaks. Toggles: H (difference step), REACH, STEPS. Teeth: a one-knob axis reproduces that knob's own edge."""
import json, math, os
import numpy as np
H, REACH, STEPS = 0.02, math.log(4), 8
SKIP = ('knob_branch', 'knob_dark_sign', 'knob_n_dark', 'knob_W0flux')

def _margins(e, lights):
    out = []
    for l in lights:
        m = e['residuals'].get(l, {}).get('margin')
        out.append(float(m) if isinstance(m, (int, float)) and m == m else 0.0)
    return np.array(out)

def jacobian(C, cand, st, knobs, lights):
    J = np.zeros((len(lights), len(knobs)))
    for j, k in enumerate(knobs):
        up = C.evaluate(cand, dict(st, **{k: st[k]*math.exp(H)})); dn = C.evaluate(cand, dict(st, **{k: st[k]*math.exp(-H)}))
        J[:, j] = (_margins(up, lights) - _margins(dn, lights))/(2*H)
    return J

def walk(C, cand, st, knobs, v, L0, sign, pend):
    """bisect t in (0, REACH] along ln k = ln k0 + sign t v for the first light that changes"""
    def at(t):
        s = dict(st)
        for k, x in zip(knobs, v): s[k] = st[k]*math.exp(sign*t*x)
        e = C.evaluate(cand, s); return [l for l in L0 if e['lights'].get(l) != L0[l] and l not in pend(e)]
    lo, hi = 0.0, REACH; first = at(hi)
    if not first: return dict(t=None, breaks=[])
    for _ in range(STEPS):
        mid = (lo + hi)/2; c = at(mid)
        if c: hi, first = mid, c
        else: lo = mid
    return dict(t=hi, breaks=sorted(first))

def run(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C346_axes.json', n_axes=None):
    from sieve import core as CO, stepper as SP
    C = CO.Core(); st = json.load(open(state_file))['state']; base = C.evaluate(cand, st)
    knobs = [k for k, v in sorted(st.items()) if k.startswith('knob_') and k not in SKIP and isinstance(v, (int, float)) and v != 0]
    lights = sorted(base['scored']); J = jacobian(C, cand, st, knobs, lights)
    U, S, Vt = np.linalg.svd(J, full_matrices=False); L0 = base['lights']; axes = []
    for i in range(len(S) if n_axes is None else min(n_axes, len(S))):
        v = Vt[i]; v = v/np.max(np.abs(v)) if np.max(np.abs(v)) > 0 else v   # largest knob moves by t in ln units
        load = sorted(((lights[r], float(U[r, i]*S[i])) for r in range(len(lights)) if abs(U[r, i]*S[i]) > 1e-3*max(S[0], 1e-30)), key=lambda x: -abs(x[1]))
        axes.append(dict(axis=i, stiffness=float(S[i]), knobs={k[5:]: round(float(x), 4) for k, x in zip(knobs, v) if abs(x) > 0.05},
                         lights=[l for l, _ in load[:12]], outward=walk(C, cand, st, knobs, v, L0, 1, SP.pending), inward=walk(C, cand, st, knobs, v, L0, -1, SP.pending)))
    flat = [k[5:] for j, k in enumerate(knobs) if not np.any(np.abs(J[:, j]) > 1e-9)]
    res = dict(knobs=[k[5:] for k in knobs], n_lights=len(lights), rank=int(np.sum(S > 1e-6*max(S[0], 1e-30))), stiffness=S.tolist(), flat_knobs=flat, axes=axes)
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

def teeth():
    """a single-knob direction (btau alone) walked out/in must land on that knob's own C341 edges (within the bisection step)"""
    from sieve import core as CO, stepper as SP
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; L0 = C.evaluate('quiver_onehost_lbu', st)['lights']
    up = walk(C, 'quiver_onehost_lbu', st, ['knob_btau'], np.array([1.0]), L0, 1, SP.pending)['t']; dn = walk(C, 'quiver_onehost_lbu', st, ['knob_btau'], np.array([1.0]), L0, -1, SP.pending)['t']
    km = json.load(open('cloud_runs/C341_knobmap.json'))['knobs']['btau']['edges']; tol = REACH/2**STEPS*1.5 + math.log(4)/2**7*1.5
    ok = abs(up - math.log(km['1']['factor'])) < tol and abs(dn + math.log(km['-1']['factor'])) < tol
    return ok, dict(out=math.exp(up), inward=math.exp(-dn), c341=(km['-1']['factor'], km['1']['factor']))

if __name__ == '__main__':
    import sys; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    import time; t = time.time(); r = run()
    print('knobs', len(r['knobs']), 'lights', r['n_lights'], 'rank', r['rank'], 'flat', r['flat_knobs'], 'seconds', round(time.time() - t, 1))
    for a in r['axes']:
        f = lambda w: ('x%.3g -> %s' % (math.exp(w['t']), ','.join(x.split(':')[1] for x in w['breaks'][:3]))) if w['t'] else 'free to x4'
        print('axis %2d stiff %-9.3g knobs %-60s out %-40s in %s' % (a['axis'], a['stiffness'], str(a['knobs'])[:60], f(a['outward'])[:40], f(a['inward'])[:40]))
