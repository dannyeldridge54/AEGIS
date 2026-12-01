"""C162 CONTAINERS: each knob's fit window, measured on the live field, is kept as a container - the target its future derivation must land in.
Source of each window, best first: the engine's latest breath of that knob (C158_breath_<cand>.json, best island), else the hand knob session (C161_knob_session_<cand>.json),
else the data knot band (KNOTS_<cand>.json). A container's status:
  open    no derivation of the knob yet (the string DERIVED[knob] does not exist)
  tied    the derived value sits inside the window  -> its gap item closes by itself
  broken  the derived value sits outside             -> logged as a failed derivation (the window is not moved to meet it)
python containers.py [cand ...] -> cloud_runs/CONTAINERS_<cand>.json"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH
DERIVED = dict(knob_tauY='tauY_derived', knob_MN3='MN3_derived', knob_branch='branch_derived', knob_cpAD='cpAD_derived',
               **{f'knob_eps_{s}': f'eps_{s}_derived' for s in ('up', 'down', 'lepton')}, **{f'knob_q_{s}': f'q_{s}_derived' for s in ('up', 'down', 'lepton')})
GOAL = dict(knob_tauY='G33', knob_MN3='G49', knob_MN2='G49', knob_branch='G27', knob_dark_sign='G27', knob_cpAD='G24', knob_M1='G24', **{f'knob_{a}_{s}': 'G48' for a in ('eps', 'q') for s in ('up', 'down', 'lepton')},
            knob_btau='G48', knob_ckm12='G48', knob_ckm23='G48', knob_ckm13='G48', knob_ckmd='G48', knob_pmns12='G49', knob_pmns13='G49', knob_pmns23='G49', knob_nuCP='G49',
            knob_n_dark='G57', knob_Li7='G58', knob_OmegaL='G45', knob_S8='G22', knob_zGM='G63', knob_zD='G27', knob_B='G64', knob_mgD='G65', knob_beta='G59', knob_W0flux='G26', knob_NO3='G60', knob_EWSB='G44', knob_hid='G61', knob_w0='G62', knob_wa='G62')
def load(p):
    p = os.path.join(HERE, 'cloud_runs', p); return json.load(open(p)) if os.path.exists(p) else {}
def build(cand):
    lg = {}
    for L_ in load(f'C166_lungs_{cand}.json').get('layers', {}).values(): lg.update(L_.get('containers', {}))
    br = load(f'C158_breath_{cand}.json'); hs = load(f'C161_knob_session_{cand}.json').get('windows', {}); kn = load(f'KNOTS_{cand}.json'); fit = load(f'C162_knob_fits_{cand}.json').get('windows', {})
    F = WH.CFG['candidates'][cand]['field']; d = FD.strings(F['master'], FD._SRC.get(cand) or FD.wire(cand)[3], F['source']['type'])
    knot_of = dict(knob_tauY='hypercharge_D7_cycle', knob_branch='inflaton_branching_dark', knob_MN3='heavy_partner_m3', knob_cpAD='AD_CP_phase',
                   **{f'knob_eps_{s}': f'flavour_eps_{s}' for s in ('up', 'down', 'lepton')}, **{f'knob_q_{s}': f'flavour_rad_power_{s}' for s in ('up', 'down', 'lepton')})
    out = {}
    for k in WH.CFG.get('knob_boxes', {}):
        b = br.get(k, {})
        if k in fit and fit[k].get('empty'): win, src = None, 'EMPTY: no value of the knob lights its lens'
        elif k in lg: win, src = tuple(lg[k]['window']), 'lungs C166 (centre-out breath, both ways' + ('' if lg[k].get('solid') else '; NOT solid: in/out walls differ') + ')'
        elif k in fit: win, src = tuple(fit[k]['window']), 'knob fit C162 (rolled with its group held at data centres)'
        elif b.get('islands') and not b.get('quiet'):
            isl = max(b['islands'], key=lambda w: w[1]/w[0] if w[0] > 0 else w[1]); win, src = tuple(isl), 'engine breath (best island)'
        elif k in hs: win, src = tuple(hs[k]['window']), 'hand knob session C161'
        elif knot_of.get(k) in kn and kn[knot_of[k]].get('band'): win, src = tuple(kn[knot_of[k]]['band']), 'data knot (inverse through the strings)'
        else: win, src = None, 'none yet'
        dv = d.get(DERIVED.get(k, k.replace('knob_', '') + '_derived')); st = 'empty' if win is None and 'EMPTY' in src else 'open' if dv is None else ('tied' if win and win[0] <= dv <= win[1] else 'broken')
        if k in fit and not fit[k].get('lenses_moved'): win, src, st = None, 'not a gap on this candidate (the knob moves no lens)', 'n/a'
        out[k] = dict(window=win, source=src, derived_string=DERIVED.get(k, k.replace('knob_', '') + '_derived'), derived=dv, status=st, goalpost=GOAL.get(k, 'G-new'), t=time.strftime('%Y-%m-%d %H:%M'))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'CONTAINERS_{cand}.json'), 'w'), indent=1, default=float); return out
if __name__ == '__main__':
    import breathe_all as BA
    for c in (sys.argv[1:] or BA.live_cands()):
        C = build(c); print(f'== {c}: {len(C)} containers')
        for k, v in C.items(): print(f"  {k:18s} {v['status']:6s} window {tuple(float('%.4g' % x) for x in v['window']) if v['window'] else None}  ({v['source']})  -> {v['goalpost']}")
