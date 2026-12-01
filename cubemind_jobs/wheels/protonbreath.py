"""C158 (Danny, 30 Nov): the proton and the dark proton as dials, breathed both ways.
  INSIDE-OUT   start at the centre (our proton: measured alpha_s -> 938 MeV; dark proton: the value derived from r) and breathe outward in growing steps
               (x1.25, x1.5, x2 ...) on each side until a light flips: that is the wall, with the lens that made it.
  OUTSIDE-IN   start at the box edges and breathe inward in growing steps until the field reaches the centre's score: the wall seen from outside.
  If the two walls agree the allowed band is one island; if they differ, there is more than one island (reported).
The dark proton dial carries its own amount: kappa_D = (Omega_m/Omega_b - 1)/d_p (gravity weighs both walls, C119), so turning it keeps the matter budget.
python protonbreath.py [candidate]  -> cloud_runs/C158_protonbreath_<cand>.json"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scanner as S, field as FD, wheel as WH
R = json.load(open(os.path.join(HERE, 'data_registry.json'))); RC = R['omega_m'][0]/R['omega_b'][0] - 1
DIALS = {
  'dark_proton': dict(key='dD_p', box=(1e-3, 1e9), force=lambda v: {'dD_p': v, 'kappa_D': RC/v}, label='m_pD / m_p'),
  'proton':      dict(key='mp_scale', box=(0.1, 10.0), force=lambda v: {'mp_scale': v}, label='m_p / (QCD-derived m_p)'),
}
import compass_field as CF
def auto_dials(cand):
    """every unknown the scanner finds (master / assumption / inherited / target) plus the two proton dials; box from the compass, else 3 decades each side"""
    cu = S.cups(cand)['unknown']; g, d0, *_ = FD.wire(cand); out = dict(DIALS)
    KB = WH.CFG.get('knob_boxes', {}); kt = {}
    try:
        import knots as KN_; KK = KN_.run(cand)
        m = dict(knob_tauY='hypercharge_D7_cycle', knob_branch='inflaton_branching_dark', knob_MN3='heavy_partner_m3', knob_cpAD='AD_CP_phase',
                 **{f'knob_eps_{s}': f'flavour_eps_{s}' for s in ('up', 'down', 'lepton')}, **{f'knob_q_{s}': f'flavour_rad_power_{s}' for s in ('up', 'down', 'lepton')})
        kt = {k: KK.get(v, {}).get('target') for k, v in m.items()}
    except Exception: pass
    for k, box in KB.items():   # C161: every knob breathes from its data-measured centre (or the box middle)
        c0 = kt.get(k) or ((box[0] + box[1])/2 if (box[0] <= 0 or box[1]/box[0] < 20) else math.sqrt(box[0]*box[1])); c0 = min(max(c0, box[0]), box[1])
        out[k] = dict(key=k, box=tuple(box), over=True, force=None, label='knob', centre=c0)
    for k, role in cu.items():
        if k in KB: continue
        if k in ('dD_p', 'fermion_model', 'strings_scale', 'mu_sign') or k in out: continue   # labels/switches are flipped by the scanner, not breathed
        v = d0.get(k, WH.CFG['candidates'][cand]['field']['master'].get(k))
        if not isinstance(v, (int, float)) or v in (0.0,) or (v in (1.0,) and k not in S.CONTINUOUS and role != 'master'): continue   # switches are flipped by the scanner, not breathed
        box = CF.BOX.get(k) or ((v/1e3, v*1e3) if v > 0 else None)
        if not box or box[0] <= 0: continue
        if k in WH.CFG['candidates'][cand]['field']['master'] and k in S.MASTER_STRINGS: out[k] = dict(key=k, box=box, over=True, force=None, label=role)
        else: out[k] = dict(key=k, box=box, force=(lambda kk: (lambda v_: {kk: v_}))(k), label=role)
    return out
def lights(cand, f, over=False):
    try:
        if over: L, *_ = S.spin(cand, over=f); return S.dedupe(L)
        L, *_ = S.spin(cand, force=f); return S.dedupe(L)
    except Exception as e: return {'CRASH:' + type(e).__name__: 'OUT'}   # C163: a setting outside a wheel's domain is a wall, not a crash of the breath
def breathe(cand, name, n=None, D=None):
    n = n or int(WH.CFG.get('breath_points', 17))   # C246: probe points per breath (config)
    D = D or DIALS[name]; g, d0, *_ = FD.wire(cand); c = float(D['centre']) if D.get('centre') is not None else float(d0.get(D['key'], WH.CFG['candidates'][cand]['field']['master'].get(D['key'], 1.0))); lo, hi = D['box']
    ov = D.get('over', False); F = (lambda v: {D['key']: v}) if (ov or not D.get('force')) else D['force']; lights_ = lambda x: lights(cand, F(x), ov)
    L0 = lights_(c); s0 = S.score(L0)
    probe = [x for x in ((lo, c - (hi - lo)/4, c + (hi - lo)/4, hi) if (lo <= 0 or hi/lo < 20) else (lo, c/3, c*3, hi)) if lo <= x <= hi]; pp = {x: lights_(x) for x in probe}
    if all(L == L0 for L in pp.values()):   # C158 pulse first: nothing on any wheel answers -> quiet dial, no breath needed
        return dict(centre=c, centre_score=s0, quiet=True, islands=[[lo, hi]], centre_on_best=True, best_score=s0, inside_out_up=[], inside_out_down=[], outside_in_from_top=[], outside_in_from_bottom=[], n_points=len(pp) + 1)
    lin = lo <= 0 or hi/lo < 20   # C162: boxes that cross zero or are narrow are breathed on a linear grid (w0, wa, CP, signs)
    mid = (lambda a, b: (a + b)/2) if lin else (lambda a, b: math.sqrt(a*b))
    xs = sorted(set([(lo + (hi - lo)*i/(n - 1)) if lin else lo*(hi/lo)**(i/(n - 1)) for i in range(n)] + [c])); pts = {x: lights_(x) for x in xs}; pts.update(pp)
    for _ in range(8):                        # fracture: bisect every interval where any light changes
        new = []; ks = sorted(pts)
        for a, b in zip(ks, ks[1:]):
            if pts[a] != pts[b] and ((b - a) > 0.01*(hi - lo) if lin else b/a > 1.02): new.append(mid(a, b))
        if not new: break
        for x in new: pts[x] = lights_(x)
    ks = sorted(pts)
    def trans(seq):                           # walk a path of points; every light that changes on the way, where, and to what
        out = []
        for a, b in zip(seq, seq[1:]):
            for k in sorted(set(pts[a]) | set(pts[b])):
                if pts[a].get(k) != pts[b].get(k): out.append(dict(at=round(mid(a, b), 6), lens=k, frm=pts[a].get(k), to=pts[b].get(k)))
        return out
    up = [x for x in ks if x >= c]; dn = [x for x in ks if x <= c][::-1]
    res = dict(centre=c, centre_score=s0, centre_counts={v: sum(1 for x in L0.values() if x == v) for v in ('IN', 'EDGE', 'OUT')},
               inside_out_up=trans(up), inside_out_down=trans(dn), outside_in_from_top=trans(up[::-1]), outside_in_from_bottom=trans(dn[::-1]))
    # islands: runs of points whose score is the best seen anywhere
    sc = {x: S.score(pts[x]) for x in ks}; best = min(sc.values()); isl = []; cur = None
    for x in ks:
        if sc[x] == best: cur = [x, x] if cur is None else [cur[0], x]
        elif cur: isl.append(cur); cur = None
    if cur: isl.append(cur)
    res.update(best_score=best, islands=isl, centre_on_best=sc[c] == best, n_points=len(ks))
    return res
if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_onehost'; res = {}
    for n in DIALS:
        r = breathe(cand, n); res[n] = r
        print(f"{cand} {n} ({DIALS[n]['label']}): centre {r['centre']:.4g} score {r['centre_score']} {r['centre_counts']}  best {r['best_score']}  islands {[[round(a,4), round(b,4)] for a, b in r['islands']]}  ({r['n_points']} points)")
        for k in ('inside_out_down', 'inside_out_up'): print(f"   {k}: " + '; '.join(f"{t['at']:.4g} {t['lens']} {t['frm']}->{t['to']}" for t in r[k]))
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', f'C158_protonbreath_{cand}.json'), 'w'), indent=1, default=float)
