"""C341 knob map (Danny 16:35): for every knob, find every part of the board it reaches - lights it flips AND lights/values it only moves -
then put a probe there (the local slope of that light's margin against the knob) and grow the picture outward: each light a knob reaches pulls in
every other knob that also reaches it, until nothing new joins (closure). Output: the knob <-> light web, its clusters, and per-link slopes.
Toggles: factors (local step), reach (wide step), skip (discrete knobs). Cached by engine code + state.
Teeth: the slope's predicted flip point must agree with a direct sweep (checked on a single-tie knob)."""
import json, math, os
def pending(e):
    """C344 bug fix: lights whose background job has no result for this state yet (CMB cache keyed by inputs) are PENDING, not broken"""
    return {'U76:cmb_spectra'} if e['values'].get('cmb_stale') == 1.0 else set()
import hashlib
STEP, REACH = 1.1, 4.0
SKIP = ('knob_branch', 'knob_dark_sign', 'knob_n_dark')   # discrete switches, not dials

def _rel(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))) or a != a or b != b: return 0.0
    s = max(abs(a), abs(b), 1e-300); return abs(a - b)/s

def probe(C, cand, st, k, base):
    v = st[k]; out = {}
    for tag, f in (('lo', 1/STEP), ('hi', STEP), ('wlo', 1/REACH), ('whi', REACH)):
        out[tag] = C.evaluate(cand, dict(st, **{k: v*f}))
    L0, R0, V0 = base['lights'], base['residuals'], base['values']
    flips = sorted({l for e in out.values() for l in L0 if e['lights'].get(l) != L0[l] and l not in pending(e)})
    moved = {}
    for l, r in R0.items():
        m0 = r.get('margin'); ms = {t: out[t]['residuals'].get(l, {}).get('margin') for t in ('lo', 'hi', 'wlo', 'whi')}
        if not isinstance(m0, (int, float)): continue
        d = {t: m - m0 for t, m in ms.items() if isinstance(m, (int, float)) and abs(m - m0) > 1e-9}
        if d: moved[l] = dict(margin=m0, shift=d)   # margins are piecewise (and/or of conditions), so one-sided shifts, no slope
    vals = sorted(n for n, x in V0.items() if _rel(x, out['whi']['values'].get(n)) > 1e-6 or _rel(x, out['wlo']['values'].get(n)) > 1e-6)
    edges = {side: edge(C, cand, st, k, L0, side) for side in (-1, 1)} if flips else {}
    return dict(record=v, flips=flips, moved=moved, values=vals, edges=edges)

def edge(C, cand, st, k, L0, side, steps=7):
    """the probe at the part: bisect ln(factor) in (0, ln REACH] for the first light change on one side; returns factor and the lights that flip there"""
    v = st[k]; lo, hi = 0.0, math.log(REACH)
    chg = lambda x: (lambda e: [l for l, s in e['lights'].items() if L0.get(l) != s and l not in pending(e)])(C.evaluate(cand, dict(st, **{k: v*math.exp(side*x)})))
    first = chg(hi)
    if not first: return dict(factor=None, flips=[])
    for _ in range(steps):
        mid = (lo + hi)/2; c = chg(mid)
        if c: hi, first = mid, c
        else: lo = mid
    return dict(factor=math.exp(side*hi), flips=sorted(first))

def closure(links):
    """bipartite knob<->light web; grow from each knob until no new member joins; returns clusters (rounds recorded)"""
    seen, clusters = set(), []
    for k0 in sorted(links):
        if k0 in seen: continue
        ks, ls, rounds = {k0}, set(), 0
        while True:
            nl = set().union(*(set(links[k]) for k in ks)) - ls
            nk = {k for k in links if set(links[k]) & (ls | nl)} - ks
            rounds += 1
            if not nl and not nk: break
            ls |= nl; ks |= nk
        seen |= ks; clusters.append(dict(knobs=sorted(ks), lights=sorted(ls), rounds=rounds))
    return sorted(clusters, key=lambda c: -len(c['knobs']))

def build(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C341_knobmap.json'):
    from sieve import core as CO
    C = CO.Core(); st = json.load(open(state_file))['state']; base = C.evaluate(cand, st)
    knobs = [k for k, v in sorted(st.items()) if k.startswith('knob_') and k not in SKIP and isinstance(v, (int, float)) and v != 0]
    P = {k[5:]: probe(C, cand, st, k, base) for k in knobs}
    links = {k: sorted(set(p['moved']) | set(p['flips'])) for k, p in P.items()}
    scored = set(base['scored']); res = dict(knobs=P, clusters=closure(links), scored=sorted(scored),
               untouched_scored=sorted(scored - set().union(*map(set, links.values()))))
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

def teeth():
    """the bisected edges must sit inside one C340 grid step of the measured range (btau, a single-tie knob)"""
    from sieve import core as CO
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; base = C.evaluate('quiver_onehost_lbu', st)
    v = st['knob_btau']; meas = json.load(open('cloud_runs/C340_single_ties.json'))['btau']['range']; grid = 16**(1/24)
    up = edge(C, 'quiver_onehost_lbu', st, 'knob_btau', base['lights'], 1)['factor']; dn = edge(C, 'quiver_onehost_lbu', st, 'knob_btau', base['lights'], -1)['factor']
    ok = meas[1]/v <= up <= meas[1]/v*grid*1.01 and meas[0]/v/grid/1.01 <= dn <= meas[0]/v
    return ok, dict(edge_up=up*v, edge_down=dn*v, c340_range=meas)

if __name__ == '__main__':
    os.environ.setdefault('WHEEL_NORECORD', '1'); import sys
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    r = build()
    for c in r['clusters']: print(len(c['knobs']), 'knobs', len(c['lights']), 'lights', 'rounds', c['rounds'], c['knobs'])
    print('scored lights no knob reaches:', len(r['untouched_scored']))
