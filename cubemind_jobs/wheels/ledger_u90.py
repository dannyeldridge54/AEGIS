"""C438 U90 ledger (PREREG_C438_LEDGER): the 45 datasets added in C437 wired into board lights.
Each light carries its source label: BOARD, INHERITED (declared background inputs), DECOUPLED (SM/GR value: new states at or above the soft scale or the
modulus mass), ESTIMATE (a stated standard formula). Lights: 0 IN, 1 EDGE, 2 OUT."""
import os, json, math
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
IN, EDGE, OUT = 0.0, 1.0, 2.0
M_W = 80.36; HBARC_GEV_M = 1.973269804e-16; AU_M = 1.495978707e11; ECM_PER_INVGEV = 1.973269804e-14

@lru_cache(maxsize=1)
def _reg():
    return json.load(open(os.path.join(HERE, 'data_registry.json')))

def _v(k): return _reg()[k][0]
def _s(k): return _reg()[k][1]

def pull_light(x): return IN if x <= 2 else (EDGE if x <= 3 else OUT)
def bound_light(ok): return IN if ok else OUT

def background(omega_m, omega_b, Omega_L, sum_mnu, T_cmb=2.7255, N_eff=3.044):
    omega_r = 2.469e-5*(T_cmb/2.7255)**4*(1 + 0.2271*N_eff)
    h = math.sqrt((omega_m + omega_r)/(1 - Omega_L)); Om = omega_m/h**2; Or = omega_r/h**2
    n = 20000; t = 0.0                                   # t0 = (1/H0) int_0^1 da / (a E(a)), midpoint in a
    for i in range(n):
        a = (i + 0.5)/n; t += 1.0/(a*math.sqrt(Or/a**4 + Om/a**3 + Omega_L))/n
    t0 = t*977.792/(100*h)                              # Gyr
    om_nu = sum_mnu/93.14; om_cb = omega_m - om_nu
    rd = 55.154*math.exp(-72.3*(om_nu + 0.0006)**2)/(om_cb**0.25351*omega_b**0.12807)
    return dict(h=h, Omega_m=Om, age_Gyr=t0, r_d=rd)

def input_errors(sum_mnu):
    """D1: error of the INHERITED predictions from the declared inputs' errors (finite differences, uncorrelated)"""
    base = dict(omega_m=_v('omega_m'), omega_b=_v('omega_b'), Omega_L=_v('Omega_L')); sig = dict(omega_m=_s('omega_m'), omega_b=_s('omega_b'), Omega_L=_s('Omega_L'))
    B0 = background(base['omega_m'], base['omega_b'], base['Omega_L'], sum_mnu, _v('T_cmb')); B0['hrd'] = B0['h']*B0['r_d']; var = {k: 0.0 for k in ('h', 'Omega_m', 'age_Gyr', 'hrd')}
    for p in base:
        q = dict(base); q[p] += sig[p]; B1 = background(q['omega_m'], q['omega_b'], q['Omega_L'], sum_mnu, _v('T_cmb')); B1['hrd'] = B1['h']*B1['r_d']
        for k in var: var[k] += (B1[k] - B0[k])**2
    return {k: math.sqrt(v) for k, v in var.items()}

def joint_RD():
    import numpy as np
    from scipy.stats import chi2, norm
    d = np.array([_v('R_D') - _v('R_D_SM'), _v('R_Dstar') - _v('R_Dstar_SM')])
    s1, s2, rho = _s('R_D'), _s('R_Dstar'), -0.39
    C = np.array([[s1*s1, rho*s1*s2], [rho*s1*s2, s2*s2]]) + np.diag([_s('R_D_SM')**2, _s('R_Dstar_SM')**2])
    x2 = float(d @ np.linalg.solve(C, d)); p = float(chi2.sf(x2, 2)); return x2, float(norm.isf(p/2))

def u90(m32=8.9e12, Vol=6.74e4, seq_power=0.75, M_s_in=1.5e15, f_a_GeV=1.5e15, m_a_eV=3.8e-9, eps_D=1e-12, m_modulus_GeV=3.4e10,
        sum_mnu=0.059, tau_Knu_yr=1e35, g_agamma_max=7.7e-18, sidm_cluster=1.7e-12, sidm_cluster_ions=3.3e-10):
    o = {}; L = {}
    # ---- INHERITED background
    B = background(_v('omega_m'), _v('omega_b'), _v('Omega_L'), sum_mnu, _v('T_cmb')); H0 = 100*B['h']
    o.update(led_H0=H0, led_Omega_m=B['Omega_m'], led_age_Gyr=B['age_Gyr'], led_rd_Mpc=B['r_d'], led_hrd_Mpc=B['h']*B['r_d'])
    E = input_errors(sum_mnu)                            # D1: propagate the declared inputs' own errors
    o.update(led_H0_err=100*E['h'], led_hrd_err=E['hrd'])
    for k in ('H0_CMB', 'H0_local', 'H0_CCHP'): L[k] = pull_light(abs(H0 - _v(k))/math.hypot(_s(k), 100*E['h']))
    L['Omega_m_DESI'] = pull_light(abs(B['Omega_m'] - _v('Omega_m_DESI'))/math.hypot(_s('Omega_m_DESI'), E['Omega_m']))
    hrd = B['h']*B['r_d']; L['hrd_DESI'] = pull_light(abs(hrd - _v('hrd_DESI_Mpc'))/math.sqrt(_s('hrd_DESI_Mpc')**2 + (0.003*hrd)**2 + E['hrd']**2))
    L['age'] = pull_light(abs(B['age_Gyr'] - _v('age_Gyr'))/math.hypot(_s('age_Gyr'), E['age_Gyr']))
    L['oldest_stars'] = bound_light(B['age_Gyr'] >= _v('oldest_stars_Gyr') - 2*_s('oldest_stars_Gyr'))
    # ---- BOARD / ESTIMATE inflation
    L['Omega_k'] = pull_light(abs(0.0 - _v('Omega_k'))/_s('Omega_k'))
    fnl = 5/12*(1 - _v('n_s')); o['led_fNL'] = fnl; L['fNL'] = pull_light(abs(fnl - _v('fNL_local'))/_s('fNL_local'))
    # ---- DECOUPLED flavour / precision
    m_s = m32*Vol**(-seq_power); c = (M_W/m_s)**2; o['led_m_soft'] = m_s; o['led_np_coeff'] = c
    br = c*c; o['led_BR_LFV_max'] = br
    for k in ('mu_3e_90', 'mu_e_conv_Au_90', 'tau_mu_gamma_90'): L[k[:-3]] = bound_light(br <= _v(k))
    d_mu = 0.1057/(16*math.pi**2*m_s**2)*ECM_PER_INVGEV; d_q = 0.005/(16*math.pi**2*m_s**2)*ECM_PER_INVGEV
    o['led_d_mu'] = d_mu; o['led_d_q'] = d_q
    L['d_mu'] = bound_light(d_mu <= _v('d_mu_95')); L['d_Hg'] = bound_light(d_q <= _v('d_Hg_95'))
    x2, sig = joint_RD(); o['led_RD_chi2'] = x2; o['led_RD_sigma'] = sig; L['R_D_joint'] = pull_light(sig)
    L['R_K'] = pull_light(abs(1.0 - _v('R_K_central'))/math.hypot(_s('R_K_central'), 0.01))
    kl = _v('kappa_lambda_95'); L['kappa_lambda'] = bound_light(kl[0] <= 1.0 <= kl[1])
    L['Gamma_H'] = pull_light(abs(4.1 - _v('Gamma_H_MeV'))/2.4)
    # ---- BOARD proton
    r = tau_Knu_yr/_v('proton_Knu_90'); o['led_tau_Knu_ratio'] = r; L['proton_Knu'] = IN if r >= 10 else (EDGE if r >= 1 else OUT)
    # ---- gauge
    mZp = M_s_in/10; o['led_mZprime_min_GeV'] = mZp; L['Zprime'] = bound_light(mZp >= _v('Zprime_SSM_lower_GeV'))
    L['dark_photon'] = bound_light(eps_D <= _v('dark_photon_eps_babar')); L['photon_mass'] = IN
    # ---- ESTIMATE neutrino magnetic moment
    mnu = math.sqrt(_v('dm3l')); mu = 3.2e-19*mnu; o['led_mu_nu_muB'] = mu
    L['nu_mm_xenonnt'] = bound_light(mu <= _v('nu_magnetic_moment_xenonnt')); L['nu_mm_RGB'] = bound_light(mu <= _v('nu_magnetic_moment_RGB'))
    # ---- DECOUPLED gravity
    rng = HBARC_GEV_M/m_modulus_GeV; o['led_modulus_range_m'] = rng; short = rng < AU_M
    L['PPN_gamma'] = pull_light(abs(0.0 - _v('PPN_gamma_minus_1'))/_s('PPN_gamma_minus_1')) if short else OUT
    L['Gdot'] = pull_light(abs(0.0 - _v('Gdot_over_G_per_yr'))/_s('Gdot_over_G_per_yr')) if short else OUT
    L['graviton_mass'] = IN
    # ---- BOARD dark sector
    sv = eps_D**2*3e-26; o['led_sv_SM_photons'] = sv; L['fermi_dwarfs'] = bound_light(sv <= _v('fermi_dwarfs_sv'))
    sm = max(sidm_cluster, sidm_cluster_ions); o['led_sidm'] = sm; L['SIDM'] = bound_light(sm <= _v('SIDM_sigma_over_m'))
    L['WDM'] = IN; L['FDM'] = bound_light(m_a_eV >= _v('m_FDM_lyA_eV'))
    # ---- BOARD axion
    L['axion_CAST'] = bound_light(g_agamma_max <= _v('axion_gag_CAST'))
    gae = 5.11e-4/f_a_GeV; o['led_g_ae'] = gae; L['axion_gae'] = bound_light(gae <= _v('axion_gae_TRGB'))
    for k, x in L.items(): o['light_led_' + k] = x
    return o

SOURCES = dict(H0_CMB='INHERITED', H0_local='INHERITED', H0_CCHP='INHERITED', Omega_m_DESI='INHERITED', hrd_DESI='INHERITED', age='INHERITED',
               oldest_stars='INHERITED', Omega_k='BOARD', fNL='ESTIMATE', mu_3e='DECOUPLED', mu_e_conv_Au='DECOUPLED', tau_mu_gamma='DECOUPLED',
               d_mu='DECOUPLED', d_Hg='DECOUPLED', R_D_joint='DECOUPLED', R_K='DECOUPLED', kappa_lambda='DECOUPLED', Gamma_H='DECOUPLED',
               proton_Knu='BOARD', Zprime='BOARD', dark_photon='BOARD', photon_mass='BOARD', nu_mm_xenonnt='ESTIMATE', nu_mm_RGB='ESTIMATE',
               PPN_gamma='DECOUPLED', Gdot='DECOUPLED', graviton_mass='DECOUPLED', fermi_dwarfs='BOARD', SIDM='BOARD', WDM='BOARD', FDM='BOARD',
               axion_CAST='BOARD', axion_gae='BOARD')
OUTPUTS = ['led_H0', 'led_H0_err', 'led_hrd_err', 'led_Omega_m', 'led_age_Gyr', 'led_rd_Mpc', 'led_hrd_Mpc', 'led_fNL', 'led_m_soft', 'led_np_coeff', 'led_BR_LFV_max', 'led_d_mu', 'led_d_q',
           'led_RD_chi2', 'led_RD_sigma', 'led_tau_Knu_ratio', 'led_mZprime_min_GeV', 'led_mu_nu_muB', 'led_modulus_range_m', 'led_sv_SM_photons', 'led_sidm',
           'led_g_ae'] + ['light_led_' + k for k in SOURCES]
INPUTS = ['m32', 'Vol', 'seq_power', 'M_s_in', 'f_a_GeV', 'm_a_eV', 'eps_D', 'm_modulus_GeV', 'sum_mnu', 'tau_Knu_yr', 'g_agamma_max', 'sidm_cluster', 'sidm_cluster_ions']

def teeth():
    P = background(0.143, 0.02237, 0.6847, 0.06)
    t_h = abs(P['h'] - 0.6735) < 0.001; t_rd = abs(P['r_d'] - 147.1) < 0.5; t_age = abs(P['age_Gyr'] - 13.80) < 0.03
    x2, sig = joint_RD(); t_rd_joint = 2.9 < sig < 3.7
    o = u90(); t_all = len([k for k in o if k.startswith('light_led_')]) == 33 and set(o) == set(OUTPUTS)
    res = dict(h=(t_h, P['h']), r_d=(t_rd, P['r_d']), age=(t_age, P['age_Gyr']), RD_joint=(t_rd_joint, sig), outputs=(t_all, len(o)))
    return all(v[0] for v in res.values()), res

if __name__ == '__main__':
    print(teeth())
