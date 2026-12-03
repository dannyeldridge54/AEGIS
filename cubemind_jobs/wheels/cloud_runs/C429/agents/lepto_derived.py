"""lepto_derived: the U36 leptogenesis rail (field.py baryo_mech='lepto', C429) as one auditable function.

M1   = x M_s exp(-S_E3),  S_E3 = 2 pi tau_s  (tau_s = Einstein-frame Kahler coordinate of the LVS small cycle, the one in W ~ e^{-a T_s}, a = 2 pi)
       action='string' uses 2 pi tau_s / g_s (double-counts g_s if tau_s is already the Einstein-frame / holomorphic coordinate; kept as the check).
       Form: Blumenhagen-Cvetic-Weigand hep-th/0609191 eq (57) M_m = x M_s exp(-2 pi Vol_E2/(l_s^3 g_s)), x = O(1) (Kahler norm. x one-loop det.);
       Ibanez-Uranga hep-th/0609213: operator e^{-U} nu_R nu_R, Im U shifts under B-L.
eps1 <= 3 M1 m3 / (c pi v_u^2): c = 16 (SM-like, as on the board) or c = 8 (SUSY, the form in the Davidson-Ibarra hep-ph/0202239 abstract), v_u = 174 GeV.
Non-thermal (Asaka-Hamaguchi-Kawasaki-Yanagida hep-ph/9907559 eq 15-16): n_L/s = (3/2) eps1 BR T_rh/m_inf, n_B/s = a_sph n_L/s,
       a_sph = 28/79 (SM, as on the board) or 8/23 (MSSM, AHKY); eta_B = 7.04 n_B/s.  Needs m_inf > 2 M1 and M1 >~ 10 T_rh (N1 out of equilibrium).
Thermal (T_rh >= M1 >= 1e9 GeV): eta_B <= 0.0096 eps1 (kappa = 1, strong-washout-free maximum; SM normalisation).
Dilution D >= 1 (late entropy, e.g. the LVS volume modulus decaying at T_d << T_rh) divides eta_B; default 1 = the board's assumption.
"""
import math

ETA_OBS = 6.1e-10
MP = 2.435e18
ZETA3 = 1.2020569


def tau_s_lvs(chi, g_s):
    """leading-order LVS small-cycle value, same formula as field.py / e2_vacuum.lvs_vol"""
    xi = abs(chi) * ZETA3 / (2 * (2 * math.pi) ** 3)
    return (xi / (2 * g_s ** 1.5)) ** (2 / 3)


def M_s_of(Vol, g_s):
    """scales.MS (board convention)"""
    return g_s ** 0.25 * MP / math.sqrt(4 * math.pi * Vol)


def lepto_derived(M_s, tau_s, g_s, T_rh, m_inf, m3_eV=0.05, *, action='E', x=1.0, susy=False, a_sph=28 / 79,
                  BR=1.0, D=1.0, v_u=174.0):
    S = 2 * math.pi * tau_s / (g_s if action == 'string' else 1.0)
    M1 = x * M_s * math.exp(-S)
    eps = 3 * M1 * m3_eV * 1e-9 / ((8 if susy else 16) * math.pi * v_u ** 2)
    thermal = T_rh >= M1 and M1 >= 1e9
    kin = m_inf > 2 * M1
    ooe = M1 >= 10 * T_rh                    # AHKY: N1 produced out of equilibrium, no washout
    if thermal:
        eta, route = 0.0096 * eps / D, 'thermal'
    elif kin:
        eta, route = 7.04 * a_sph * 1.5 * BR * (T_rh / m_inf) * eps / D, 'non-thermal (inflaton -> N1 N1)'
    else:
        eta, route = 0.0, 'closed (T_rh < M1 and m_inf < 2 M1)'
    ok = eta >= ETA_OBS and (thermal or (kin and ooe))
    BR_min = ETA_OBS / (eta / BR) if eta > 0 else float('inf')
    x_win = None
    if route.startswith('non-thermal') and eta > 0:   # eta and eps scale linearly in x; kinematics caps x
        x_lo = max(x * ETA_OBS / eta, x * 10 * T_rh / M1)
        x_hi = x * m_inf / (2 * M1)
        x_win = (x_lo, x_hi)
    verdict = (('PASS' if ok else 'FAIL') + f': {route}; M1 {M1:.3g} GeV, eps_max {eps:.3g}, eta_B_max {eta:.3g} vs {ETA_OBS:.2g}'
               + (f'; needs BR(inf->N1N1) >= {BR_min:.3g}' if math.isfinite(BR_min) else '')
               + (f'; prefactor window x in [{x_win[0]:.3g}, {x_win[1]:.3g}]' if x_win else '')
               + ('; CONDITIONAL on: x = O(1), E3 with B-L charged zero modes on a cycle of size tau_s, maximal CP phase (DI bound saturated), BR ~ 1, no late entropy (D = 1)' if ok else ''))
    return dict(M1=M1, S_E3=S, eps_max=eps, eta_B_max=eta, route=route, thermal=thermal, kinematic=kin, out_of_eq=ooe,
                BR_min=BR_min, x_window=x_win, light_matter_asymmetry=0 if ok else 2, verdict=verdict)


def modulus_dilution(m32, Vol, T_rh, phi0_over_MP, nH=1.0, g=106.75):
    """late-entropy factor from the LVS volume modulus (m = m32/sqrt(Vol), widths as moduli_dr.calc with z = 1):
    D ~ 1 + (1/6)(phi0/M_P)^2 T_rh/T_d when it starts oscillating before reheating completes."""
    m = m32 / math.sqrt(Vol); u = m ** 3 / (48 * math.pi * MP ** 2); G = (1 + 2 * nH) * u
    Td = (90 / (math.pi ** 2 * g)) ** 0.25 * math.sqrt(G * MP)
    return dict(m_mod=m, T_d=Td, D=1 + phi0_over_MP ** 2 * T_rh / (6 * Td))


def test():
    # lead (field.spin_field RAILS tier, run 2026-12-03): Vol, g_s, chi = 72, T_rh, m_inflaton = 0.866 H_inf
    Vol, gs, chi = 67393.59815307437, 0.10649071257958663, 72.0
    T_rh, m_inf, m32, H = 641176294.3907572, 5013422467876.883, 8912399508916.65, 5789171440966.378
    assert abs(m_inf / (0.866 * H) - 1) < 1e-3
    Ms, ts = M_s_of(Vol, gs), tau_s_lvs(chi, gs)
    r = lepto_derived(Ms, ts, gs, T_rh, m_inf)
    # must reproduce the board (field.py lepto_M1, lepto_eta_max)
    assert abs(r['M1'] / 13787448152.553785 - 1) < 1e-9, r['M1']
    assert abs(r['eta_B_max'] / 6.504962719068627e-10 - 1) < 1e-9, r['eta_B_max']
    assert r['light_matter_asymmetry'] == 0 and not r['thermal'] and r['kinematic'] and r['out_of_eq']
    # 2 pi tau_s / g_s: M1 collapses far below the electroweak scale -> no leptogenesis
    s = lepto_derived(Ms, ts, gs, T_rh, m_inf, action='string')
    assert s['M1'] < 1e-20 and s['light_matter_asymmetry'] == 2
    # the user's coefficient eta = 0.4 eps T/m (i.e. 7.04 a 1.5 = 0.4 -> a = 0.0379) fails
    u = lepto_derived(Ms, ts, gs, T_rh, m_inf, a_sph=0.4 / (7.04 * 1.5))
    assert u['light_matter_asymmetry'] == 2
    # SUSY DI bound (8 pi) + MSSM sphaleron 8/23
    q = lepto_derived(Ms, ts, gs, T_rh, m_inf, susy=True, a_sph=8 / 23)
    assert q['light_matter_asymmetry'] == 0 and abs(q['eta_B_max'] / r['eta_B_max'] - 2 * (8 / 23) / (28 / 79)) < 1e-9
    # blow-up inflaton (field.py: m = 2 m32 ln(M_P/m32)) at the same T_rh
    b = lepto_derived(Ms, ts, gs, T_rh, 2 * m32 * math.log(MP / m32))
    # modulus dilution: phi0 = M_P kills it, small displacement keeps it
    dB = modulus_dilution(m32, Vol, T_rh, 1.0); dS = modulus_dilution(m32, Vol, T_rh, 0.01)
    d1 = lepto_derived(Ms, ts, gs, T_rh, m_inf, D=dB['D'])
    assert d1['light_matter_asymmetry'] == 2
    # phi0 allowed for D <= eta_max/eta_obs
    phi_max = math.sqrt(6 * (r['eta_B_max'] / ETA_OBS - 1) * dB['T_d'] / T_rh)
    phi_max_susy = math.sqrt(6 * (q['eta_B_max'] / ETA_OBS - 1) * dB['T_d'] / T_rh)
    out = dict(M_s=Ms, tau_s=ts, board=r, string_norm=s, user_coeff=u, susy=q, blowup_inflaton=b, dil_MP=dB, dil_001=dS, dil_board=d1,
               phi0_max_SM=phi_max, phi0_max_SUSY=phi_max_susy)
    return out


if __name__ == '__main__':
    o = test()
    print(f"M_s = {o['M_s']:.4g} GeV, tau_s = {o['tau_s']:.4f}, 2 pi tau_s = {2*math.pi*o['tau_s']:.3f}, 2 pi tau_s/g_s = {2*math.pi*o['tau_s']/0.10649071257958663:.2f}")
    for k in ('board', 'string_norm', 'user_coeff', 'susy', 'blowup_inflaton', 'dil_board'):
        print(f"[{k}] light={o[k]['light_matter_asymmetry']} {o[k]['verdict']}")
    for k in ('dil_MP', 'dil_001'):
        print(k, {a: f'{v:.3g}' for a, v in o[k].items()})
    print(f"max modulus displacement phi0/M_P for eta >= obs: SM {o['phi0_max_SM']:.3g}, SUSY {o['phi0_max_SUSY']:.3g}")
    print('ALL TESTS PASS')
