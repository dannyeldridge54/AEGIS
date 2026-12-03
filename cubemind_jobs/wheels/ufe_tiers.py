"""C429 TIERS: the four tiers of WIRING_MAP_C429.md in one place, computed every run (PREREG_C429_M7_TIERS)."""
import os, sys, json
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
LEAD = dict(W0=3.7894692544082362, g_s=0.10649071257958663, W0_from='flux')
DARK = dict(vD_ratio=3000.0, dD_p_set=3460.0, xi_D=0.075, dark_mismatch=None)
RAILS = dict(baryo_mech='lepto', coupled_de=1.0, tauY_loop=1.0)
NATURAL = dict(infl_vol_coupling=1.0, sfermion_channel=1.0, p=0.57, thread_amp=0.01, dd_beta=-0.2, dd_slope=1.5)
KNOBS = dict(knob_Li7=3.0, knob_S8=0.01, knob_mgD=0.01, knob_B=1e-15, fermion_model=7.0)
TIERS = {'DERIVED': dict(LEAD, **DARK), 'RAILS': dict(LEAD, **DARK, **RAILS), 'NATURAL': dict(LEAD, **DARK, **RAILS, **NATURAL),
         'CONDITIONAL': dict(LEAD, **DARK, **RAILS, **NATURAL, **KNOBS)}
LABEL = {'DERIVED': 'derivations and board fixes only', 'RAILS': '+ leptogenesis, coupled-field dark energy, hypercharge on the K3 fibre (R = 1)',
         'NATURAL': '+ inflaton-held volume (beta = 1), sfermion channel + p 0.57, dark-energy dials (assumptions)',
         'CONDITIONAL': '+ knobs Li7, S8, dark-photon mass, IGMF and the fitted SM-at-dP3 flavour texture (M7)'}
def d_TIERS(ctx, press=True):
    os.environ.setdefault('WHEEL_NORECORD', '1')
    import ufe_engine as UE, field as FD, ufe_derive as UD
    cwd = os.getcwd(); os.chdir(UE.ROOT); out = {}
    try:
        for name, ov in TIERS.items():
            L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=ov)['L']
            out[name] = dict(OUT=sorted(k for k, v in L.items() if v == 'OUT'), counts={s: sum(v == s for v in L.values()) for s in ('IN', 'EDGE', 'OUT')}, label=LABEL[name])
    finally: os.chdir(cwd)
    if press:
        for name, ov in TIERS.items():
            o = {k: v for k, v in ov.items() if k not in LEAD}
            cx = {'0.2': {'values': {'best': dict(W0=LEAD['W0'], g_s=LEAD['g_s'], N=100)}}, '_track': f'tier_{name}', '_over': o}
            r = {}
            try: h = UD.d_H1b(cx)['values']; r.update(chi2=round(h['chi2'], 1), dof=h['dof'], p=round(h['p'], 3))
            except Exception: pass
            for k, f in (('n_s', UD.d_C1s), ('eta_B', UD.d_C3b), ('uplift', UD.d_A6)):
                try: r[k] = f(cx)['status']
                except Exception: r[k] = None
            out[name]['press'] = r
    note = '; '.join(f"{k} {len(v['OUT'])} OUT" + (f" (chi2 {v['press'].get('chi2')}/{v['press'].get('dof')})" if v.get('press') else '') for k, v in out.items())
    return dict(status='EDGE' if out['DERIVED']['OUT'] else 'PASS', values=out, note=note)
def d_RADMASS(ctx, a=1.0, r=1.0, eps_pow=0.5, tanb=1.3, p=0.57):
    """C429 radiative light family (agent, hep-ph/9902443 eq 3 / 1002.0227 eq 13; ESTIMATE, report only): gluino/bino loops with a first-family A-term
    A_11/m0 = Vol^-eps_pow. m_q = (2 alpha_s/3 pi) r f(r^2) a eps v_q eta_q, m_e = (alpha_Y/4 pi) r f(r^2) a eps v_d; f(1) = 1/2."""
    import math, ufe_derive as UD
    v = UD._vac(ctx); Vol = v['Vol']; m0 = v['m32'] * Vol ** (-p); eps = Vol ** (-eps_pow)
    b0 = 7.0; aMZ = 0.118; aS = 1 / (1 / aMZ + b0 / (2 * math.pi) * math.log(m0 / 91.19))      # one-loop alpha_s up to m0
    aY = 1 / (98.4 - 41 / 6 / (2 * math.pi) * math.log(m0 / 91.19))                          # hypercharge (alpha_Y^-1(MZ) ~ 98.4, b = 41/6)
    f = 0.5 if abs(r - 1) < 1e-9 else (1 - r * r + r * r * math.log(r * r)) / (r * r - 1) ** 2
    cb = 1 / math.sqrt(1 + tanb ** 2); sb = tanb * cb; eta = (aMZ / aS) ** (4 / 7)
    mu = 2 * aS / (3 * math.pi) * r * f * a * eps * 174 * sb * eta; md = 2 * aS / (3 * math.pi) * r * f * a * eps * 174 * cb * eta; me = aY / (4 * math.pi) * r * f * a * eps * 174 * cb
    data = dict(m_u=1.27e-3, m_d=2.90e-3, m_e=0.487e-3); pred = dict(m_u=mu, m_d=md, m_e=me)
    within = {k: 0.5 <= pred[k] / data[k] <= 2 for k in data}
    return dict(status='ESTIMATE', values=dict(pred_MeV={k: round(x * 1e3, 3) for k, x in pred.items()}, data_MeV={k: x * 1e3 for k, x in data.items()}, within_x2=within, alpha_s_m0=aS, eps=eps),
                note=f"radiative light family (A_11/m0 = Vol^-{eps_pow}, O(1) factors 1): m_u {mu*1e3:.2f}, m_d {md*1e3:.2f}, m_e {me*1e3:.2f} MeV vs 1.27, 2.90, 0.487; within x2: "
                     + ', '.join(k for k, w in within.items() if w))

STAGES = [('RADMASS', 'radiative light-family masses (estimate)', d_RADMASS), ('TIERS', 'the four tiers: derived / rails / natural / conditional', d_TIERS)]
if __name__ == '__main__':
    r = d_TIERS({}, press=('--press' in sys.argv)); print('TIERS', r['note'])
    for k, v in r['values'].items(): print(f"  {k:12s} {len(v['OUT']):2d} OUT  {v['OUT']}")
