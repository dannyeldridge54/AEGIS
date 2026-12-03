"""C429 TIERS: the four tiers of WIRING_MAP_C429.md in one place, computed every run (PREREG_C429_M7_TIERS)."""
import os, sys, json
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
LEAD = dict(W0=3.7894692544082362, g_s=0.10649071257958663, W0_from='flux')
DARK = dict(vD_ratio=3000.0, xi_D=0.075, dark_mismatch=None)   # C430 REF2 R6: dark scale from running; the steered dD_p_set is TUNED
RAILS = dict(baryo_mech='lepto', coupled_de=1.0, tauY_loop=1.0, loop_R=0.0127)   # C430 TIERFIX: literature-central loop ratio
NATURAL = dict(thread_amp=0.01)
TUNED = dict(infl_vol_coupling=1.0, sfermion_channel=1.0, p=0.57, loop_R=0.185, dd_beta=-0.2, dd_slope=1.5, lepto_phi0=0.014, beta_vol=(1/3)/67393.6**(2/3), dark_U1_massless=1.0, dark_qD_set=2.0, dD_p_set=3460.0, lepto_tau_M=1.847)   # C430 TIERFIX: tuned, not natural
KNOBS = dict(knob_Li7=3.0, knob_S8=0.01, knob_mgD=0.01, knob_B=1e-15, fermion_model=8.0)
TIERS = {'DERIVED': dict(LEAD, **DARK), 'RAILS': dict(LEAD, **DARK, **RAILS), 'NATURAL': dict(LEAD, **DARK, **RAILS, **NATURAL),
         'CONDITIONAL': {**LEAD, **DARK, **RAILS, **NATURAL, **TUNED, **KNOBS}}
LABEL = {'DERIVED': 'derivations and board fixes only', 'RAILS': '+ leptogenesis (with modulus dilution), coupled-field dark energy (rail beta), hypercharge on the K3 fibre (literature R 0.0127)',
         'NATURAL': '+ literature-range dials only (thread_amp)',
         'CONDITIONAL': '+ TUNED (volume hold beta, sfermion p 0.57, loop R 0.185 (fit to sin2w), dark-energy beta -0.2, small modulus displacement) + knobs Li7, S8, dark-photon mass, IGMF, fitted flavour M8'}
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

def d_EXTRAS(ctx):
    """C429 agent rails on the board as reported values (no light changes): exact LVS barrier, dark-photon Stueckelberg mass, helical IGMF at reheating."""
    import math, ufe_derive as UD
    v = UD._vac(ctx); Vol, m32 = v['Vol'], v['m32']; MP = 2.435e18
    Hb_est = m32 ** 1.5 / MP ** 0.5
    Hb_exact = (0.055 * Hb_est, 0.22 * Hb_est)            # agent: uplifted LVS potential calibrated at (6.74e4, 1.8): 0.94e9-3.8e9 GeV
    m_st = (2.34e14 * math.sqrt(6.74e4 / Vol), 5.7e12 * math.sqrt(6.74e4 / Vol))   # 1103.3705 eq 2.15: isotropic .. max anisotropy (GeV), or exactly 0
    B_hel = (4e-13, 1e-12)                                 # agent: helical field from reheating, eps_rh = 0.1 (needs phi F Ftilde to U(1)_Y + gauge preheating)
    return dict(status='ESTIMATE', values=dict(H_barrier_est=Hb_est, H_barrier_exact_range=Hb_exact, r_max_LVS_exact=2e-11, dark_photon_stueckelberg_GeV=m_st,
                dark_photon_window_eV=(4e-14, 1.3e7), IGMF_helical_G=B_hel, IGMF_needed_G=1.6e-15,
                loop_alpha_derived=0.5, tau_f_band={R_: round((764.5*R_)**(2/3), 1) for R_ in (0.004, 0.045, 1.0, 2.0)}, volstab_beta_tau_b=(0.150, 0.742), volstab_mV_over_H=6.0,
                flavour_rail_predicts=0, M8_ordering='FAIL (r_d 0.0068 < r_u 0.0098)', ct_conditional=(0.00385, 0.00326, 'vs y_c/y_t at 1e16 GeV: EDGE +18%')),
                note=f'LVS barrier: estimate {Hb_est:.1e} GeV, exact (uplifted) {Hb_exact[0]:.1e}-{Hb_exact[1]:.1e} GeV (r_max ~2e-11); dark photon Stueckelberg 0 or '
                     f'{m_st[1]:.1e}-{m_st[0]:.1e} GeV (window 4e-14 eV - 13 MeV: blocked); helical IGMF from the inflaton BLOCKED (inflaton absent from f_Y at a dP singularity; forced xi gives 1e-18 G; 4e-13-1e-12 G is only the equipartition ceiling and overproduces baryons x1e4); loop alpha 1/2 DERIVED, tau_f 2-133 over R 0.004-2 (CONDITIONAL); VOLSTAB beta*tau_b 0.15-0.74 (tuned); dP flavour rail 0/15, M8 ordering FAIL')

STAGES = [('EXTRAS', 'agent rails as reported values (barrier, dark photon, IGMF)', d_EXTRAS), ('RADMASS', 'radiative light-family masses (estimate)', d_RADMASS), ('TIERS', 'the four tiers: derived / rails / natural / conditional', d_TIERS)]
if __name__ == '__main__':
    r = d_TIERS({}, press=('--press' in sys.argv)); print('TIERS', r['note'])
    for k, v in r['values'].items(): print(f"  {k:12s} {len(v['OUT']):2d} OUT  {v['OUT']}")
