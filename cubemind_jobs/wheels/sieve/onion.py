"""C352 the onion ladder (Danny 18:21): everything coming out of the centre, tied together at each level and across every level, beginning to end.
Levels = the board's own rings by temperature (wheel_config epoch_rings: R1 Big Bang ... R6 today; R0 = the centre geometry, units with no temperature).
Strings = every numeric dial of the field (centre, visible, dark, every knob), moved through core.glob (after the field is built) at x e^{+-H} and x4, x1/4.
Ties measured: (1) WITHIN a level - lights joined by a shared string (connected components); (2) ACROSS levels - which levels each string reaches
(a thread from the beginning to the end); (3) per level - how many of its lights hang on the centre, on fitted knobs, or on nothing that moves.
Teeth: every scored light gets exactly one level; the volume (Vol) reaches both the first and the last level."""
import json, math, os
H = 0.05

# C358 (Danny 18:39): the states of matter as the layers - each boundary is a real change of state of the plasma (temperature in GeV)
PHASES = [[1e15, 'P1 strings and inflation (before any matter)'], [1e9, 'P2 reheating: hot plasma of everything, heavy neutrinos'],
          [160.0, 'P3 the electroweak plasma (before electricity and magnetism separate)'], [0.15, 'P4 electromagnetism on: quark-gluon plasma'],
          [1e-3, 'P5 crystallised: quarks bind into protons and neutrons (QCD)'], [1e-6, 'P6 nuclei form (BBN), electrons and positrons annihilate'],
          [1e-11, 'P7 plasma -> neutral gas: atoms (recombination), dark atoms'], [0.0, 'P8 the cold, clumped sky today']]
RINGS = 'epoch'   # toggle: 'epoch' (the board's 6 rings) or 'phases' (the states of matter)
def levels(C, cand, base):
    cfg = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'wheel_config.json')))
    T, rings = cfg['epoch_T_GeV'], (PHASES if RINGS == 'phases' else cfg['epoch_rings'])
    def ring(T_):
        if T_ is None: return 0
        for i, (t0, _) in enumerate(rings, 1):
            if T_ >= t0: return i
        return len(rings)
    return {l: ring(T.get(l.split(':')[0])) for l in base['scored']}, ['R0 the centre (geometry)'] + [r[1] for r in rings]

def touch(C, cand, st, key, base):
    out = set()
    for f in (math.exp(H), math.exp(-H), 4.0, 0.25):
        if key.startswith('knob_'): C.glob = {}; e = C.evaluate(cand, dict(st, **{key: st[key]*f}))
        else: C.glob = {key: f}; e = C.evaluate(cand, st)
        for l in base['scored']:
            a, b = base['residuals'].get(l, {}).get('margin'), e['residuals'].get(l, {}).get('margin')
            if base['lights'][l] != e['lights'].get(l) or (isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) > 1e-9): out.add(l)
    C.glob = {}; return out

def components(nodes, links):
    par = {n: n for n in nodes}
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for s, ls in links.items():
        ls = [l for l in ls if l in par]
        for a, b in zip(ls, ls[1:]): par[find(a)] = find(b)
    g = {}
    for n in nodes: g.setdefault(find(n), []).append(n)
    return sorted(g.values(), key=len, reverse=True)

def run(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C352_onion.json'):
    from sieve import core as CO
    C = CO.Core(); st = json.load(open(state_file))['state']; base = C.evaluate(cand, st); lv, names = levels(C, cand, base)
    dials = [k for k, v in base['dials'].items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v not in (0, 0.0) and math.isfinite(v) and not k.startswith('knob_')]
    knobs = [k for k, v in st.items() if k.startswith('knob_') and isinstance(v, (int, float)) and v]
    links = {k: touch(C, cand, st, k, base) for k in dials + knobs}; links = {k: v for k, v in links.items() if v}
    CENTRE = ('Vol', 'W0_m', 'gs_m', 'm32')
    rows = []
    for i, nm in enumerate(names):
        L = sorted(l for l, r in lv.items() if r == i)
        if not L: rows.append(dict(level=nm, lights=0)); continue
        sub = {s: [l for l in ls if lv[l] == i] for s, ls in links.items()}; sub = {s: v for s, v in sub.items() if v}
        comp = components(L, sub); held = {l for s, ls in sub.items() if s.startswith('knob_') for l in ls}
        cen = {l for s, ls in sub.items() if s in CENTRE for l in ls}; moved = set().union(*map(set, sub.values())) if sub else set()
        rows.append(dict(level=nm, lights=len(L), IN=sum(1 for l in L if base['lights'][l] == 'IN'), ties_within=len(comp), largest_tie=len(comp[0]),
                         on_centre=len(cen), on_knobs=len(held), on_nothing=len(set(L) - moved), knobs_entering=sorted(s[5:] for s in sub if s.startswith('knob_')),
                         not_in=[l for l in L if base['lights'][l] != 'IN']))
    span = {s: sorted({lv[l] for l in ls}) for s, ls in links.items()}
    threads = sorted(((s, r) for s, r in span.items() if len(r) >= 4), key=lambda x: -len(x[1]))
    res = dict(levels=rows, threads_4plus=[dict(string=s, levels=r) for s, r in threads], n_strings=len(links),
               full_thread=[s for s, r in span.items() if r and min(r) <= 1 and max(r) >= len(names) - 1])
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

def teeth():
    from sieve import core as CO
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; base = C.evaluate('quiver_onehost_lbu', st)
    lv, names = levels(C, 'quiver_onehost_lbu', base); one = len(lv) == len(base['scored'])
    r = {lv[l] for l in touch(C, 'quiver_onehost_lbu', st, 'Vol', base)}
    return one and (1 in r or 0 in r) and (len(names) - 1) in r, dict(assigned=len(lv), vol_levels=sorted(r))

# ---- C353 (Danny 18:24): tie each level to the centre, then walk level to level and watch the axes turn and flip
def jac_all(C, cand, st, base, strings, h=0.02):
    import numpy as np
    lights = sorted(base['scored']); J = np.zeros((len(lights), len(strings)))
    def marg(e): return np.array([float(e['residuals'].get(l, {}).get('margin')) if isinstance(e['residuals'].get(l, {}).get('margin'), (int, float)) else 0.0 for l in lights])
    for j, s in enumerate(strings):
        if s.startswith('knob_'): C.glob = {}; up = C.evaluate(cand, dict(st, **{s: st[s]*math.exp(h)})); dn = C.evaluate(cand, dict(st, **{s: st[s]*math.exp(-h)}))
        else: C.glob = {s: math.exp(h)}; up = C.evaluate(cand, st); C.glob = {s: math.exp(-h)}; dn = C.evaluate(cand, st)
        J[:, j] = (marg(up) - marg(dn))/(2*h)
    C.glob = {}; return lights, J

def turning(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C353_turning.json', k=3):
    import numpy as np
    from sieve import core as CO
    C = CO.Core(); st = json.load(open(state_file))['state']; base = C.evaluate(cand, st); lv, names = levels(C, cand, base)
    on = json.load(open('cloud_runs/C352_onion.json')) if os.path.exists('cloud_runs/C352_onion.json') else None
    strings = sorted({s for s in (d['string'] for d in (on or {}).get('threads_4plus', []))} | {'Vol', 'm32', 'W0_m', 'gs_m'} |
                     {kk for kk, v in st.items() if kk.startswith('knob_') and isinstance(v, (int, float)) and v} |
                     {kk for kk in ('dD_p', 'dD_e', 'dD_a', 'xi_D', 'LamD_ratio', 'seq_power', 'quiver_higgs') if isinstance(base['dials'].get(kk), (int, float))})
    lights, J = jac_all(C, cand, st, base, strings); ci = {s: i for i, s in enumerate(strings)}; per = []
    for i, nm in enumerate(names):
        rows = [r for r, l in enumerate(lights) if lv[l] == i]
        if not rows: continue
        U, S, Vt = np.linalg.svd(J[rows], full_matrices=False)
        ax = []
        for a in range(min(k, len(S))):
            v = Vt[a]*np.sign(Vt[a][ci['Vol']] if abs(Vt[a][ci['Vol']]) > 1e-9 else (Vt[a][np.argmax(np.abs(Vt[a]))]))   # orient each axis by the centre (Vol) where it can
            ax.append(dict(stiffness=float(S[a]), top=[(strings[j], round(float(v[j]), 3)) for j in np.argsort(-np.abs(v))[:5]], vec=v.tolist()))
        cen = {s: float(np.sum(J[rows, ci[s]])) for s in ('Vol', 'm32') if s in ci}   # how the whole level leans when the centre breathes out
        per.append(dict(level=nm, lights=len(rows), axes=ax, centre_lean=cen))
    steps = []
    for a, b in zip(per, per[1:]):
        if not a['axes'] or not b['axes']: continue
        va, vb = np.array(a['axes'][0]['vec']), np.array(b['axes'][0]['vec']); cos = float(va @ vb)
        flips = [s for s in ('Vol', 'm32') if s in a['centre_lean'] and a['centre_lean'][s]*b['centre_lean'].get(s, 0) < 0]
        steps.append(dict(frm=a['level'][:2], to=b['level'][:2], turn_deg=round(math.degrees(math.acos(min(1, abs(cos)))), 1), axis_flipped=cos < 0, centre_flips=flips))
    res = dict(strings=strings, levels=[{kk: v for kk, v in p.items()} for p in per], steps=steps)
    for p in res['levels']:
        for a in p['axes']: a.pop('vec', None)
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

if __name__ == '__main__':
    import sys, time; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    if 'phases' in sys.argv: RINGS = 'phases'
    if 'turn' in sys.argv:
        t = time.time(); r = turning()
        for p in r['levels']: print('%-40s lights %3d | axis 1 %s | lean on centre %s' % (p['level'][:40], p['lights'], p['axes'][0]['top'][:3] if p['axes'] else '-', {k_: round(v, 2) for k_, v in p['centre_lean'].items()}))
        for s_ in r['steps']: print('  %s -> %s : main axis turns %5.1f deg, flipped %s, centre flips %s' % (s_['frm'], s_['to'], s_['turn_deg'], s_['axis_flipped'], s_['centre_flips']))
        print('seconds', round(time.time() - t, 1)); raise SystemExit
    t = time.time(); r = run()
    for x in r['levels']:
        if not x.get('lights'): print('%-60s (no lights)' % x['level'][:60]); continue
        print('%-55s lights %3d IN %3d | tied in %2d groups (largest %3d) | centre %3d knobs %3d nothing %2d | knobs: %s' % (x['level'][:55], x['lights'], x['IN'], x['ties_within'], x['largest_tie'], x['on_centre'], x['on_knobs'], x['on_nothing'], ','.join(x['knobs_entering'])))
    print('strings', r['n_strings'], '| threads through >= 4 levels:', [(d['string'], d['levels']) for d in r['threads_4plus'][:12]])
    print('beginning-to-end threads:', r['full_thread'][:20]); turning(); print('seconds', round(time.time() - t, 1))   # C353: the turning runs with every onion job
