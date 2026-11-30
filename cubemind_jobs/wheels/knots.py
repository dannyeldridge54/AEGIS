"""C161 KNOTS: everything the wheel cannot derive yet still sits ON the field - a knot tied to the strings and lenses it touches, with the data
measuring what it must be (a target band). When a derivation arrives it is scored against its knot (derived value inside the band -> the knot ties off).
Two kinds:
  DATA KNOTS     a named unknown of a mechanism we know the shape of (flavour split, radiative power, hypercharge cycle, inflaton branching, heavy-neutrino partner ...):
                 the target is solved from the registry data through the wheel's own strings (inverse problem), with the data error carried through.
  COMPASS KNOTS  every chosen/assumed dial: its target is the compass band (where the whole field stays at its best), read from C139.
Each knot lists its ties (strings and lenses) so a pulse on it shows what it moves.
python knots.py [cand ...] -> cloud_runs/KNOTS_<cand>.json"""
import json, os, sys, math, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH
R = json.load(open(os.path.join(HERE, 'data_registry.json')))
def r(k): return R[k][0], (R[k][1] or 0.0)
def ratio(a, b):   # value and fractional error of a/b
    (x, ex), (y, ey) = r(a), r(b); return x/y, math.hypot(ex/x, ey/y)
def data_knots(cand):
    F = WH.CFG['candidates'][cand]['field']; d = FD.strings(F['master'], FD._SRC.get(cand) or FD.wire(cand)[3], F['source']['type'])
    lnV = math.log(d['Vol']); K = {}
    # FLAVOUR (G48): tree level (M, m, 0) at a dP point; m/M = eps (VEV over cut-off); lightest family radiative, m1/M = Vol^-q
    for s, (lo, mid, hi) in dict(up=('y_u', 'y_c', 'y_t'), down=('y_d', 'y_s', 'y_b'), lepton=('y_e', 'y_mu', 'y_tau')).items():
        e, fe = ratio(mid, hi); x, fx = ratio(lo, hi)
        K[f'flavour_eps_{s}'] = dict(kind='data', target=e, band=(e*(1 - 3*fe), e*(1 + 3*fe)), ties=['U42:' + {'up': 'up_masses', 'down': 'down_masses', 'lepton': 'lepton_masses'}[s], 'yt_hi'],
                                    what=f'second/third family Yukawa ratio in the {s} sector = Phi/Lambda at the dP point', goalpost='G48')
        q = -math.log(x)/lnV; dq = fx/lnV
        K[f'flavour_rad_power_{s}'] = dict(kind='data', target=q, band=(q - 3*dq, q + 3*dq), ties=['U42:' + {'up': 'up_masses', 'down': 'down_masses', 'lepton': 'lepton_masses'}[s], 'Vol'],
                                          what=f'lightest {s} mass from bulk loops, m1/m3 = Vol^-q (Vol = {d["Vol"]:.3g})', goalpost='G48')
    # HYPERCHARGE (G33): the 4-cycle a D7 U(1) must wrap, for each allowed coefficient c
    if d.get('tauY_needed_c1'):
        K['hypercharge_D7_cycle'] = dict(kind='data', target=4*d['tauY_needed_c1'], band=(4*d['tauY_needed_c1']*0.8, 4*d['tauY_needed_c1']*1.2),   # c = 1/2 (the knob's coefficient) ties=['U53:hypercharge_D7', 'U53:sin2w', 'Vol', 'tau_s_LVS'],
                                         what='tau_Y for c = 1/2 (tau_Y = 20.8/c^2 in general); one of the h11 - 2 spare Kahler moduli must sit here', goalpost='G33')
    # INFLATON BRANCHING (G42/G27): energy share of the dark copy at reheating
    try:
        import darkmirror as DM; dmax = r('N_eff')[0] + 2*r('N_eff')[1] - 3.044; b = DM.branching_max(d.get('vD_ratio', 1e4) or 1e4, dmax)
        K['inflaton_branching_dark'] = dict(kind='data', target=b, band=(0.0, b), ties=['xi_D', 'U48:extra_radiation', 'U24:Neff', 'T_rh'],
                                            what='Gamma_dark / Gamma_visible at reheating (where the inflaton sits between the two dP3 points)', goalpost='G27')
    except Exception as e: K['inflaton_branching_dark'] = dict(kind='data', error=str(e))
    # HEAVIER NEUTRINOS (G49): heavy partner scale for m3 and m2 with the quiver coupling y (C156)
    mu = d['m32']/math.sqrt(d['Vol']); y = math.sqrt(8*math.pi/d['alpha_G_inv']) if d.get('alpha_G_inv') == d.get('alpha_G_inv') else 0.8
    for nm, key in (('m3', 'dm3l'), ('m2', 'dm21')):
        m, em = math.sqrt(r(key)[0]), 0.5*r(key)[1]/r(key)[0]; MN = y*174*math.sqrt(mu/(m*1e-9))
        K[f'heavy_partner_{nm}'] = dict(kind='data', target=MN, band=(MN*(1 - em), MN*(1 + em)), ties=['U40:nu_osc_scale', 'U42:nu_split', 'mu_S'],
                                        what=f'inverse-seesaw heavy partner of {nm} (y = {y:.2f}, mu = {mu:.3g} GeV): a D7 or 3-7 mass scale to derive', goalpost='G49')
    # CP phase for the asymmetry (C156)
    if d.get('AD_delta_needed') is not None:
        K['AD_CP_phase'] = dict(kind='data', target=d['AD_delta_needed'], band=(d['AD_delta_needed'], 1.0), ties=['U36:matter_asymmetry', 'T_rh', 'mnu1_pred_eV'],
                                what='effective CP phase of the L Hu1 Affleck-Dine field (>= this value gives eta_B)', goalpost='G24')
    return K
def compass_knots(cand):
    fs = glob.glob(os.path.join(HERE, 'cloud_runs', f'C139_compass_{cand}.json')); K = {}
    if not fs: return K
    walls = json.load(open(fs[0]))['history'][-1]['walls']; roles = WH.CFG.get('dial_roles', {})
    for k, w in walls.items():
        K[f'dial_{k}'] = dict(kind='compass', target=None, band=tuple(w['band']), ties=sorted(set(w['low'] + w['high']) - {'box edge'}),
                              role=roles.get(k, {}).get('role', '?'), what=f'chosen/assumed dial {k}: the band the whole field allows', pinned=('box edge' not in w['low'] and 'box edge' not in w['high']))
    return K
def run(cand):
    K = {**data_knots(cand), **compass_knots(cand)}; json.dump(K, open(os.path.join(HERE, 'cloud_runs', f'KNOTS_{cand}.json'), 'w'), indent=1, default=float); return K
if __name__ == '__main__':
    import breathe_all as BA
    for c in (sys.argv[1:] or BA.live_cands()):
        K = run(c); print(f'== {c}: {len(K)} knots on the field')
        for k, v in K.items():
            if v.get('kind') == 'data': print(f"  {k:28s} target {v.get('target', float('nan')):.4g}  band {tuple(round(x, 4) if abs(x) > 1e-3 else float('%.3g' % x) for x in v.get('band', ()))}  ties {v.get('ties')}")
        print(f"  + {sum(1 for v in K.values() if v['kind'] == 'compass')} compass knots ({sum(1 for v in K.values() if v['kind'] == 'compass' and v['pinned'])} pinned on both sides by lenses)")
