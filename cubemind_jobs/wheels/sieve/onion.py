"""C352 the onion ladder (Danny 18:21): everything coming out of the centre, tied together at each level and across every level, beginning to end.
Levels = the board's own rings by temperature (wheel_config epoch_rings: R1 Big Bang ... R6 today; R0 = the centre geometry, units with no temperature).
Strings = every numeric dial of the field (centre, visible, dark, every knob), moved through core.glob (after the field is built) at x e^{+-H} and x4, x1/4.
Ties measured: (1) WITHIN a level - lights joined by a shared string (connected components); (2) ACROSS levels - which levels each string reaches
(a thread from the beginning to the end); (3) per level - how many of its lights hang on the centre, on fitted knobs, or on nothing that moves.
Teeth: every scored light gets exactly one level; the volume (Vol) reaches both the first and the last level."""
import json, math, os
H = 0.05

def levels(C, cand, base):
    cfg = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'wheel_config.json')))
    T, rings = cfg['epoch_T_GeV'], cfg['epoch_rings']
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

if __name__ == '__main__':
    import sys, time; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    t = time.time(); r = run()
    for x in r['levels']:
        if not x.get('lights'): print('%-60s (no lights)' % x['level'][:60]); continue
        print('%-55s lights %3d IN %3d | tied in %2d groups (largest %3d) | centre %3d knobs %3d nothing %2d | knobs: %s' % (x['level'][:55], x['lights'], x['IN'], x['ties_within'], x['largest_tie'], x['on_centre'], x['on_knobs'], x['on_nothing'], ','.join(x['knobs_entering'])))
    print('strings', r['n_strings'], '| threads through >= 4 levels:', [(d['string'], d['levels']) for d in r['threads_4plus'][:12]])
    print('beginning-to-end threads:', r['full_thread'][:20]); print('seconds', round(time.time() - t, 1))
