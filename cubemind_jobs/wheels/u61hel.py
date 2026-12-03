"""u61_hel: helical hypercharge magnetogenesis from an LVS Kahler-modulus inflaton (SERAPIS).

Drop-in, pure-python (math only). Natural Heaviside-Lorentz units, GeV; reduced Planck mass.

Chain (labels):
  1. Coupling (DERIVED from 1206.5237 / 1206.0819): visible SM on fractional D3 at a dP
     singularity has f_a = S + q_a T_loc (local quiver moduli only; bulk/inflaton T absent;
     local axions eaten by anomalous U(1)s).  -> coupling kappa = 0 unless the visible
     stack is a D7 WRAPPING the inflaton cycle (geometric-regime option of 1005.5076).
  2. Axion decay constant (1206.0819): local/blow-up f = M_s/(sqrt(4pi) tau^(1/4)),
     fibre f = M_P/(4 pi tau_f), M_s = M_P/sqrt(4 pi V).
  3. xi = alpha_cs * a_dot / (2 f H) with alpha_cs/f = kappa alpha_Y/(2 pi f_a)
     (L = -(alpha_cs/4f) a F Ftilde).  a_dot = vfrac * sqrt(2 eps) H M_P, eps = r/16.
     vfrac = fraction of slow-roll speed carried by the AXION; LVS saxion inflation -> ~0
     (blow-up axion pinned with m_a ~ m_tau; fibre axion flat, Hubble-frozen).
  4. Gauge production (1806.08769 eqs, no backreaction): <B^2> = 3.0e-4 e^{2 pi xi} H^4/xi^5,
     <E^2> = 2.6e-4 e^{2 pi xi} H^4/xi^3, valid xi >~ 3; Schwinger cap
     B_max ~ 3 pi^2 xi^2 H^2/(g Q)^3_eff (valid 4 <~ xi <~ 20). Energy cap rho_EM < eps*rho_inf.
  5. Maximal helicity h = B^2/k_p, k_p = 2 xi H; comoving conservation through reheating
     (matter era, a ~ rho^{-1/3}) and radiation era; today the inverse-cascade line
     lambda_0 = 1 pc (B_0/1e-14 G) (1602.02109) -> B_0 = (h_0 * 1e-14 G/pc)^{1/3}.
  6. Baryon overproduction from helicity decay at EW crossover (CONDITIONAL):
     Fujita-Kamada 1602.02109: eta_B ~ 1e-10 C (B_0/1e-13 G), C in [0.1, 10];
     Kamada-Long 1610.03074 (hypermag->EM conversion included): eta_B ~ 1e-10 at
     B_0 ~ 1e-17..1e-16 G; linear extrapolation eta_B ~ 1e-10 (B_0/3e-17 G).
"""
import math

MP = 2.435e18            # reduced Planck mass, GeV
G_GEV2 = 1.95e-20        # 1 Gauss in GeV^2 (Heaviside-Lorentz)
PC_INV_GEV = 1.5637e32   # 1 pc in GeV^-1
T0 = 2.348e-13           # CMB temperature today, GeV
GS0 = 3.909
ETA_OBS = 0.86e-10       # n_B/s (as quoted in 1602.02109)
B_TARGET = 1.6e-15       # model's light IGMF requirement
B_FERMI = 7.1e-16        # Fermi/HESS bound (2506.22285v2)
B_CONS = 2e-17           # conservative bound (2506.22285v2)
# SM hypercharge Schwinger weight: sum over Weyl fermions of |Y|^3 (3 gens) / 2 -> Dirac-equivalent
SUM_Y3_DIRAC = 3 * (6 * (1/6)**3 + 3 * (2/3)**3 + 3 * (1/3)**3 + 2 * (1/2)**3 + 1.0) / 2.0


def u61_hel(V=6.74e4, g_s=0.1065, H_inf=5.8e12, T_rh=6.4e8, r=4.6e-4,
            inflaton='blowup', tau_inf=None, kappa=None, visible='dP_D3',
            vfrac=None, alpha_Y=0.0145, g_Y=0.43, g_star=106.75, C_FK=1.0,
            B0_override=None):
    """Return dict(B_today_G, xi_param, light_IGMF (0 IN/1 EDGE/2 OUT), verdict, ...).

    visible: 'dP_D3' (fractional D3 at dP singularity, default) or 'D7_wraps_inflaton'.
    kappa:   coefficient of T_inf in f_Y (None -> 0 for dP_D3, 1 for D7_wraps_inflaton).
    vfrac:   axion speed / slow-roll speed (None -> 0: saxion inflaton, axion frozen).
    B0_override: evaluate the baryon/IGMF verdict for an externally claimed B_0 (Gauss).
    """
    eps = r / 16.0
    Ms = MP / math.sqrt(4 * math.pi * V)
    if tau_inf is None:
        tau_inf = V ** (2.0 / 3.0) if inflaton == 'fibre' else 10.0
    if inflaton == 'fibre':
        f_a = MP / (4 * math.pi * tau_inf)
    else:
        f_a = Ms / (math.sqrt(4 * math.pi) * tau_inf ** 0.25)
    if kappa is None:
        kappa = 0.0 if visible == 'dP_D3' else 1.0
    if vfrac is None:
        vfrac = 0.0
    phidot_sr = math.sqrt(2 * eps) * H_inf * MP          # slow-roll field speed (GeV^2)
    a_over_f = kappa * alpha_Y / (2 * math.pi * f_a)      # alpha_cs/f
    xi = a_over_f * vfrac * phidot_sr / (2 * H_inf)
    xi_opt = (alpha_Y / (2 * math.pi * f_a)) * phidot_sr / (2 * H_inf)  # kappa=1, vfrac=1
    kappa_needed_xi5 = 5.0 / xi_opt

    # --- gauge field at end of inflation (physical, GeV^2) ---
    H = H_inf
    if xi >= 1.0:
        B2 = 3.0e-4 * math.exp(2 * math.pi * xi) * H**4 / xi**5
        E2 = 2.6e-4 * math.exp(2 * math.pi * xi) * H**4 / xi**3
        B_sch = 3 * math.pi**2 * xi**2 * H**2 / (g_Y**3 * SUM_Y3_DIRAC)
        B_end = min(math.sqrt(B2), B_sch)
        rho_cap = eps * 3 * H**2 * MP**2                   # backreaction energy ceiling
        B_end = min(B_end, math.sqrt(2 * rho_cap))
        schwinger_capped = math.sqrt(B2) > B_sch
        k_p = 2 * xi * H
        h_end = B_end**2 / k_p                              # maximal helicity density GeV^3
    else:
        B_end, h_end, k_p, schwinger_capped = 0.0, 0.0, 0.0, False

    # --- dilution end-of-inflation -> today ---
    rho_end = 3 * H**2 * MP**2
    rho_rh = math.pi**2 / 30 * g_star * T_rh**4
    a_end_rh = (rho_rh / rho_end) ** (1.0 / 3.0)            # matter-dominated reheating
    a_rh_0 = (GS0 / g_star) ** (1.0 / 3.0) * T0 / T_rh
    dil3 = (a_end_rh * a_rh_0) ** 3
    h0 = h_end * dil3
    lam_coef = 1e-14 * G_GEV2 / PC_INV_GEV                 # B0/lambda0 on the cascade line
    B0 = (h0 * lam_coef) ** (1.0 / 3.0) / G_GEV2 if h0 > 0 else 0.0

    # absolute ceiling: rho_B = rho_rad at reheating, lambda = Hubble radius
    H_rh = math.sqrt(rho_rh / 3) / MP
    h_ceiling0 = (2 * rho_rh / H_rh) * a_rh_0**3
    B0_ceiling = (h_ceiling0 * lam_coef) ** (1.0 / 3.0) / G_GEV2

    B_eval = B0 if B0_override is None else B0_override
    eta_FK = 1e-10 * C_FK * B_eval / 1e-13
    eta_KL = 1e-10 * B_eval / 3e-17
    over_FK = eta_FK / ETA_OBS
    over_KL = eta_KL / ETA_OBS
    lam0_pc = B_eval / 1e-14

    # --- classification ---
    # Kamada-Long (updated EW-crossover treatment) is primary; factor-10 tolerance.
    if B_eval < B_CONS or over_KL > 10:
        light = 2
    elif B_eval >= B_TARGET and over_KL <= 3:
        light = 0
    else:
        light = 1
    if kappa == 0 or vfrac == 0:
        status = 'BLOCKED'
    else:
        status = 'CONDITIONAL'
    tag = {0: 'IN', 1: 'EDGE', 2: 'OUT'}[light]
    verdict = (f"{status}: xi={xi:.3g} (optimistic kappa=vfrac=1: {xi_opt:.3g}, need kappa~{kappa_needed_xi5:.0f} "
               f"for xi=5); B_0={B_eval:.3g} G vs 1.6e-15 G; eta_B/obs FK={over_FK:.3g}, KL={over_KL:.3g} -> {tag}")
    return dict(B_today_G=B_eval, B_today_mech_G=B0, xi_param=xi, xi_optimistic=xi_opt,
                kappa_needed_xi5=kappa_needed_xi5, f_a_GeV=f_a, M_s_GeV=Ms,
                B_end_GeV2=B_end, schwinger_capped=schwinger_capped,
                B0_ceiling_G=B0_ceiling, lambda0_pc=lam0_pc,
                eta_over_obs_FK=over_FK, eta_over_obs_KL=over_KL,
                light_IGMF=light, status=status, verdict=verdict)


if __name__ == '__main__':
    print('--- 1. default (dP/D3 visible, saxion inflaton):')
    print(u61_hel()['verdict'])
    print('--- 2. D7 wraps inflaton, kappa=1, axion carries full slow-roll speed:')
    print(u61_hel(visible='D7_wraps_inflaton', vfrac=1.0)['verdict'])
    print('--- 3. same with fibre inflaton:')
    print(u61_hel(inflaton='fibre', visible='D7_wraps_inflaton', vfrac=1.0)['verdict'])
    print('--- 4. what kappa*vfrac would be needed; xi scan (kappa large, toy):')
    base = u61_hel(visible='D7_wraps_inflaton', vfrac=1.0)
    for xi_t in (3, 4, 5, 6, 7, 8):
        k = xi_t / base['xi_optimistic']
        d = u61_hel(visible='D7_wraps_inflaton', vfrac=1.0, kappa=k)
        print(f"  xi={d['xi_param']:.2f} kappa={k:.0f} B0={d['B_today_mech_G']:.3g} G "
              f"Schwinger={d['schwinger_capped']} light={d['light_IGMF']} etaFK/obs={d['eta_over_obs_FK']:.3g} etaKL/obs={d['eta_over_obs_KL']:.3g}")
    print('--- 5. claimed 4e-13 .. 1e-12 G (max helical at reheating):')
    for b in (4e-13, 1e-12):
        print(' ', u61_hel(B0_override=b, visible='D7_wraps_inflaton', vfrac=1.0)['verdict'])
    print('ceiling B0 (rho_B=rho_rad at T_rh, lambda=1/H_rh):', f"{base['B0_ceiling_G']:.3g} G")
    print('f_a blowup / M_s:', f"{base['f_a_GeV']:.3g} / {base['M_s_GeV']:.3g} GeV;",
          'f_a fibre:', f"{u61_hel(inflaton='fibre')['f_a_GeV']:.3g} GeV")
