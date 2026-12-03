"""dark_pt.py -- dark SU(3) (4 Dirac flavours, m_q = r * visible) thermal transition: order, GW, magnetogenesis.

Inputs: kappa = Lambda_D/Lambda_QCD, xi = T_D/T_vis at the transition, r = dark/visible quark-mass ratio.
Sources (read this session):
  2107.12739 Cuteri-Philipsen-Sciarra: chiral limit of N_f<=6 consistent with SECOND order in continuum; HISQ N_f=3
             N_tau=6 shows no first-order region down to m_PS >~ 50 MeV.
  2009.14033 Cuteri et al: N_f=2 heavy-quark deconfinement endpoint m_pi^c ~ 4 GeV (+-20%), T_c ~ 0.28-0.29 GeV
             -> m_PS^c/T_c ~ 14, i.e. heavy quark M_c/T_c ~ 7.0 (cf. 1912.10500 WHOT-QCD, 2112.06505 Kim-Pham-Philipsen).
  2202.05234 Borsanyi et al: SU(3) pure-gauge latent heat Delta e/T_c^4 = 1.025(21)(27).
  1910.13125 Caprini et al: sound-wave template, eqs. 6, 11, 20, 29-32.
Assumptions (not read here, flagged): kappa_v(alpha) Espinosa et al. v_w->1 fit; beta/H ~ 1e4 for confinement;
  largest-processed-eddy line B = 1e-8 G (lambda/Mpc) (Durrer-Neronov 1303.7121) + Hosking B^2 lambda^5 = const.
"""
import math

MQ4 = dict(u=2.16e-3, d=4.70e-3, s=0.0935, c=1.273)     # u57p.MQ4 (GeV, MSbar 2 GeV / m_c(m_c))
MPI, TPC_VIS = 0.138, 0.1565                            # visible m_pi, crossover T_pc (HotQCD)
LAM_POLE_VIS = 0.1425                                   # darkmirror.lam_qcd(1.0)
MC_OVER_T = 7.0                                         # heavy-quark deconfinement endpoint per flavour (2009.14033)
MPS_CHIRAL_CRIT_OVER_T = 0.050 / TPC_VIS                # upper bound on any chiral first-order region (2107.12739)
LATENT_PG = 1.025                                       # 2202.05234
MPL = 1.2209e19; GEV_TO_HZ = 1.519e24; MPC_CM = 3.0857e24; T0_GEV = 2.348e-13
B_RAD_EQ_G = 3.25e-6                                    # sqrt(8 pi rho_gamma,0)
SENS = {'PTA': (1e-9, 1e-7, 1e-9), 'LISA': (1e-4, 1e-1, 1e-12),   # (f_lo, f_hi, Omega h^2 PLS ~ reach)
        'DECIGO/BBO': (1e-2, 10.0, 1e-16), 'ET/CE': (3.0, 1e3, 1e-12)}


def g_vis(T):  # crude SM g_* step
    return 106.75 if T > 175 else 96.25 if T > 80 else 86.25 if T > 4.2 else 75.75 if T > 1.3 else 61.75 if T > 0.2 else 10.75


def kappa_eff(a):  # Espinosa-Konstandin-No-Servant, v_w -> 1
    return a / (0.73 + 0.083 * math.sqrt(a) + a)


def classify(kappa, r):
    mq = {k: v * r for k, v in MQ4.items()}
    Tc_light = TPC_VIS * kappa
    Tc_heavy = 1.24 * LAM_POLE_VIS * kappa       # pure-gauge T_c/Lambda ~ 1.24, Lambda = 1-loop pole (lowest, most favourable)
    light = [f for f, m in mq.items() if m < Tc_light]          # 'light' = m_q < T_c ~ Lambda_D
    mps_over_T = MPI * math.sqrt(r * kappa) / Tc_light          # GMOR dark pion
    # heavy-quark corner: Z3 breaking h ~ sum_f exp(-M_f/T); first order iff h < N_f=2 critical value
    h = sum(math.exp(-m / Tc_heavy) for m in mq.values())
    heavy_fo = h < 2 * math.exp(-MC_OVER_T)
    chiral_fo = len(light) >= 3 and mps_over_T < MPS_CHIRAL_CRIT_OVER_T   # and even this is a lattice artefact per 2107.12739
    if heavy_fo:
        return dict(first_order=True, kind='deconfinement (heavy-quark Z3 corner)', T_c=Tc_heavy, light=light, h=h,
                    mps_over_T=None, g_D=18.0, alpha_D=LATENT_PG / (math.pi**2 / 30 * 18.0))
    kind = ('chiral (N_light>=3, m_PS below 50 MeV-equivalent)' if chiral_fo else
            'crossover: physical-point-like (mirror of visible QCD)' if light else
            'crossover: intermediate quark masses (between Columbia corners)')
    nl = len(light)
    g_D = 18.0 + 10.5 * nl
    Tc = Tc_light if light else Tc_heavy
    return dict(first_order=chiral_fo, kind=kind, T_c=Tc, light=light, h=h, mps_over_T=mps_over_T, g_D=g_D,
                alpha_D=0.1)


def gw(T_D, xi, g_D, alpha_D, beta_H=1e4, vw=1.0, h=0.674):
    T = T_D / xi; g = g_vis(T)
    frac = g_D * xi**4 / (g + g_D * xi**4)             # rho_D/rho_tot
    K = kappa_eff(alpha_D) * alpha_D / (1 + alpha_D) * frac
    HR = (8 * math.pi)**(1/3) * max(vw, 1/math.sqrt(3)) / beta_H
    cs = 1 / math.sqrt(3)
    F = 3.57e-5 * (100 / g)**(1/3)
    if HR / math.sqrt(K) < 1:      # shocks within a Hubble time (eq. 32)
        Om = 0.687 * F * K**1.5 * (HR / math.sqrt(cs))**2 * 1e-2
    else:                          # eq. 29
        Om = 0.687 * F * K**2 * (HR / cs) * 1e-2
    f = 26e-6 / HR * (T / 100) * (g / 100)**(1/6)
    det = [n for n, (lo, hi, s) in SENS.items() if lo <= f <= hi and Om * h**2 > s]
    return dict(T_vis=T, f_peak_Hz=f, Omega_GW_h2=Om * h**2, K_tot=K, rho_frac=frac, HR=HR, detectable=det)


def magnetogenesis(T_vis, K_tot, HR, dark_U1='massless', eps_mix=1e-3, eps_turb=0.1, screening=1.0):
    """Upper bound on VISIBLE B today. Massive dark U(1) -> no long-range dark field -> 0.
    Massless: after diagonalising, dark currents carry visible millicharge eps*e => B_vis <~ eps * B_D,
    further suppressed by flux-freezing screening in the conducting visible plasma (screening<=1, set 1 = optimistic)."""
    if dark_U1 != 'massless':
        return 0.0, 0.0
    g = g_vis(T_vis)
    dil = (g / 3.36) * (3.91 / g)**(4/3)             # rho_rad,tot a^4 / rho_gamma,0
    B0 = eps_mix * screening * B_RAD_EQ_G * math.sqrt(eps_turb * K_tot * dil)
    lam_H = 1 / (1.66 * math.sqrt(g) * T_vis**2 / MPL) / GEV_TO_HZ * 2.998e10 * (T_vis / T0_GEV) * (g / 3.91)**(1/3) / MPC_CM
    lam0 = HR * lam_H                                  # comoving R_* in Mpc
    if B0 <= 1e-8 * lam0:
        return B0, lam0
    lam_f = (B0**2 * lam0**5 / 1e-16)**(1/7)           # B^2 lam^5 const meets B = 1e-8 G (lam/Mpc)
    return 1e-8 * lam_f, lam_f


def dark_pt(kappa, xi=0.075, r=3000.0, dark_U1='massless', eps_mix=1e-3, beta_H=1e4):
    c = classify(kappa, r)
    gwr = gw(c['T_c'], xi, c['g_D'], c['alpha_D'], beta_H)       # 'if forced first order' numbers
    B, lam = magnetogenesis(gwr['T_vis'], gwr['K_tot'], gwr['HR'], dark_U1, eps_mix)
    fo = c['first_order']
    B_today = B if fo else 0.0
    light_IGMF = 2 if B_today >= 1.6e-15 else 1 if B_today >= 2e-17 else 0
    verdict = (f"kappa={kappa:g}: {c['kind']}; T_c,D={c['T_c']:.3g} GeV (T_vis={gwr['T_vis']:.3g} GeV). "
               + ("FIRST ORDER" if fo else "NO first-order transition -> no GW, no PT magnetogenesis") +
               f". If forced first-order: f_peak={gwr['f_peak_Hz']:.2g} Hz, Omega h2={gwr['Omega_GW_h2']:.2g}, "
               f"B_vis<={B:.2g} G (eps={eps_mix:g}, unscreened).")
    return dict(first_order=fo, kind=c['kind'], light_flavours=c['light'], T_c_GeV=c['T_c'], T_vis_GeV=gwr['T_vis'],
                f_peak_Hz=gwr['f_peak_Hz'] if fo else None, Omega_GW_h2=gwr['Omega_GW_h2'] if fo else 0.0,
                B_today_G=B_today, light_IGMF=light_IGMF, light_GW_detectable=bool(fo and gwr['detectable']),
                if_forced=dict(f_peak_Hz=gwr['f_peak_Hz'], Omega_GW_h2=gwr['Omega_GW_h2'], B_today_G_upper=B,
                               lambda_B_Mpc=lam, K_tot=gwr['K_tot'], rho_frac=gwr['rho_frac'], Z3_h=c['h'],
                               mps_over_Tc=c['mps_over_T']),
                verdict=verdict)


if __name__ == '__main__':
    k11 = 11.327925284515699   # darkmirror.lam_qcd(3000)/lam_qcd(1)
    for k in (k11, 3500.0):
        d = dark_pt(k)
        print(d['verdict']); print('   ', {k_: v for k_, v in d.items() if k_ not in ('verdict',)})
    # tests
    assert not dark_pt(k11)['first_order'] and not dark_pt(3500.0)['first_order']
    assert dark_pt(3500.0)['light_flavours'] == ['u', 'd', 's']
    assert dark_pt(k11)['light_flavours'] == []
    # sanity: heavy-quark limit (r huge) must give pure-gauge first order
    assert dark_pt(11.33, r=3e5)['first_order']
    d = dark_pt(11.33, r=3e5)
    assert d['Omega_GW_h2'] < 1e-15 and d['light_IGMF'] == 0 and not d['light_GW_detectable']
    # massive dark U(1): no visible seed
    assert dark_pt(11.33, r=3e5, dark_U1='massive')['B_today_G'] == 0.0
    # xi -> 1 recovers an O(1e-11..1e-9) signal (template check)
    assert dark_pt(11.33, xi=1.0, r=3e5, beta_H=1e2)['Omega_GW_h2'] > 1e-14
    print('heavy-limit check:', dark_pt(11.33, r=3e5)['verdict'])
    print('threshold T_c for kappa~11 first order (u alone):', 2.16e-3 * 3000 / (MC_OVER_T - math.log(2)), 'GeV')
    print('ALL TESTS PASS')
