"""C161 hands-on knob session: turn knobs on the live field, watch every light move, roll back and forth.
  base(cand)                         the field with every knob off
  turn(cand, **knobs)                set knobs, show every light that moved vs base, counts with/without knob units
  roll(cand, knob, lo, hi, n)        sweep one knob (others held), print the light trail; returns the fit window (all lights at their best)"""
import math, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH, scanner as S
def lights(cand, knobs):
    L, *_ = S.spin(cand, over=dict(knobs)); return L
def turn(cand, base=None, **knobs):
    B = base or lights(cand, {}); L = lights(cand, knobs)
    mv = {k: (B.get(k), L.get(k)) for k in sorted(set(B) | set(L)) if B.get(k) != L.get(k)}
    return WH._count(L), mv, L
def roll(cand, knob, lo, hi, n=25, held=None):
    held = dict(held or {}); xs = [lo*(hi/lo)**(i/(n - 1)) for i in range(n)]; trail = []
    for x in xs: L = lights(cand, {**held, knob: x}); trail.append((x, S.score(S.dedupe(L)), L))
    best = min(s for _, s, _ in trail); win = [x for x, s, _ in trail if s == best]
    return dict(window=(min(win), max(win)), best_score=best, trail=[(x, s) for x, s, _ in trail],
                flips=[(round(math.sqrt(a[0]*b[0]), 6), k, a[2].get(k), b[2].get(k)) for a, b in zip(trail, trail[1:]) for k in set(a[2]) | set(b[2]) if a[2].get(k) != b[2].get(k)])

# ---- C162: fit every knob (roll with its group held at the data centres), keep the windows as containers
FLAV = ('knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd',
        'knob_pmns12', 'knob_pmns13', 'knob_pmns23', 'knob_MN3', 'knob_MN2', 'knob_nuCP')
LIN = {'knob_ckmd', 'knob_nuCP', 'knob_w0', 'knob_wa', 'knob_dark_sign', 'knob_OmegaL', 'knob_W0flux', 'knob_pmns23', 'knob_pmns12'}
def centres(cand):
    R = json.load(open(os.path.join(HERE, 'data_registry.json'))); K = json.load(open(os.path.join(HERE, 'cloud_runs', f'KNOTS_{cand}.json')))
    g = lambda k: K.get(k, {}).get('target')
    c = dict(knob_eps_up=g('flavour_eps_up'), knob_q_up=g('flavour_rad_power_up'), knob_eps_down=g('flavour_eps_down'), knob_q_down=g('flavour_rad_power_down'),
             knob_eps_lepton=g('flavour_eps_lepton'), knob_q_lepton=g('flavour_rad_power_lepton'), knob_btau=R['y_b'][0]/R['y_tau'][0],
             knob_ckm12=R['ckm_th12'][0], knob_ckm23=R['ckm_th23'][0], knob_ckm13=R['ckm_th13'][0], knob_ckmd=R['ckm_delta'][0],
             knob_pmns12=R['theta12'][0], knob_pmns13=R['s2th13'][0], knob_pmns23=R['s2th23'][0], knob_MN3=g('heavy_partner_m3'), knob_MN2=g('heavy_partner_m2'), knob_nuCP=R['delta_CP'][0],
             knob_tauY=g('hypercharge_D7_cycle'), knob_branch=min(g('inflaton_branching_dark') or 0.003, 0.003), knob_cpAD=0.5, knob_n_dark=0.01, knob_Li7=3.0, knob_OmegaL=R['Omega_L'][0],
             knob_S8=0.025, knob_beta=R['beta_birefringence_deg'][0], knob_W0flux=1.0, knob_NO3=4.0, knob_EWSB=1e-8, knob_M1=1e9, knob_hid=0.01, knob_w0=-1.0, knob_wa=0.0, knob_dark_sign=1.0)
    return {k: v for k, v in c.items() if v is not None}
def fit_all(cand, n=31):
    C = centres(cand); B = WH.CFG['knob_boxes']; out = {}
    held_flav = {k: C[k] for k in FLAV if k in C}
    for k, (lo, hi) in B.items():
        held = dict(held_flav) if k in FLAV else {}
        if k == 'knob_wa': held['knob_w0'] = C['knob_w0']
        held.pop(k, None)
        if k in LIN:
            xs = [lo + (hi - lo)*i/(n - 1) for i in range(n)]
        else: xs = [lo*(hi/lo)**(i/(n - 1)) for i in range(n)]
        if k == 'knob_dark_sign': xs = [-1.0, 1.0]
        sc = [(x, S.score(S.dedupe(L)), L) for x in xs for L in [lights(cand, {**held, k: x})]]
        best = min(s for _, s, _ in sc); xb = [x for x, s, _ in sc if s == best]
        # refine: fine grid around the best run, then bisect each edge (windows narrower than the coarse step are found)
        if k != 'knob_dark_sign':
            a, b = min(xb), max(xb)
            if k in LIN: span = (hi - lo)/(n - 1); fx = [max(lo, a - span) + (min(hi, b + span) - max(lo, a - span))*i/40 for i in range(41)]
            else: f_ = (hi/lo)**(1/(n - 1)); fx = [max(lo, a/f_)*((min(hi, b*f_)/max(lo, a/f_))**(i/40)) for i in range(41)]
            sc += [(x, S.score(S.dedupe(L)), L) for x in fx for L in [lights(cand, {**held, k: x})]]
            sc.sort(key=lambda t: t[0]); best = min(s for _, s, _ in sc); xb = [x for x, s, _ in sc if s == best]
            xs_all = [x for x, _, _ in sc]
            def edge(inside, outside):
                for _ in range(10):
                    m = (inside + outside)/2 if k in LIN else math.sqrt(inside*outside)
                    if S.score(S.dedupe(lights(cand, {**held, k: m}))) == best: inside = m
                    else: outside = m
                return inside
            lo_i = xs_all.index(min(xb)); hi_i = xs_all.index(max(xb))
            wl = edge(min(xb), xs_all[lo_i - 1]) if lo_i > 0 else min(xb); wh = edge(max(xb), xs_all[hi_i + 1]) if hi_i + 1 < len(xs_all) else max(xb)
            win = [wl, wh]
        else: win = xb
        tgt = [kk for _, _, L in sc for kk in L]   # placeholder for symmetry
        Lb = next(L for x, s, L in sc if s == best)
        empty = not any(Lb.get(kk) == 'IN' for kk in set(kk for _, _, L in sc for kk in L if any(L2.get(kk) != L.get(kk) for _, _, L2 in sc)))
        base = lights(cand, held); moved = sorted({kk for _, _, L in sc for kk in L if L.get(kk) != base.get(kk)})
        empty = bool(moved) and not any(Lb.get(kk) == 'IN' for kk in moved if not kk.startswith('U55'))   # C162: its own lenses are never IN anywhere in the box
        out[k] = dict(window=(min(win), max(win)), centre=C.get(k), best_score=best, lenses_moved=moved, held=sorted(held), empty=bool(empty))
    allk = {k: (v['window'][0] + v['window'][1])/2 if k in LIN else math.sqrt(max(v['window'][0], 1e-300)*v['window'][1]) for k, v in out.items()}
    Lall = lights(cand, allk); Lbase = lights(cand, {})
    rep = dict(t=__import__('time').strftime('%Y-%m-%d %H:%M'), candidate=cand, windows=out, all_knobs_at_window_centres=dict(knobs=allk, counts=WH._count(Lall), base=WH._count(Lbase),
               still_OUT=[k for k, v in Lall.items() if v == 'OUT'], still_EDGE=[k for k, v in Lall.items() if v == 'EDGE']))
    json.dump(rep, open(os.path.join(HERE, 'cloud_runs', f'C162_knob_fits_{cand}.json'), 'w'), indent=1, default=float); return rep
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_onehost', 'quiver_mirror']):
        r = fit_all(c); print(f'== {c}')
        for k, v in r['windows'].items(): print(f"  {k:16s} window {float('%.4g' % v['window'][0])} .. {float('%.4g' % v['window'][1])}{'  EMPTY (its lens is never IN)' if v.get('empty') else ''}   moves {v['lenses_moved'][:4]}")
        a = r['all_knobs_at_window_centres']; print('  ALL KNOBS:', a['base'], '->', a['counts']); print('  still OUT:', a['still_OUT']); print('  still EDGE:', a['still_EDGE'])
