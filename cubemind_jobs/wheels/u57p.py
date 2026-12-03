"""u57_partial: dark-sector observables for a PARTIAL dark copy (dark SU(3) x 4 Dirac flavours + one dark U(1), no dark Higgs/leptons/weak force).
Standalone (repo read-only); reuses darkmirror.lam_qcd and residual_ionization by import. Units GeV unless noted."""
import math, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import darkmirror as DM
GeV2cm2 = 0.3894e-27; GeV_g = 1.78266e-24; GeV2cm3s = 1.1673e-17; c_kms = 299792.458
MP, MPI, FPI = 0.93827, 0.1380, 0.0921         # visible proton, pion (isospin avg), f_pi
MQ4 = dict(u=2.16e-3, d=4.70e-3, s=0.0935, c=1.273)

def spectrum(r=3000.0, kappa=None):
    """kappa = Lambda_D/Lambda_QCD (hadronic scale factor). Default: darkmirror lam_qcd ratio with thresholds x r."""
    if kappa is None: kappa = DM.lam_qcd(r)/DM.lam_qcd(1.0)
    mpi = MPI*math.sqrt(r*kappa)                    # GMOR: m_pi^2 ~ m_q Lambda  (both scale)
    fpi = FPI*kappa
    mB = max(MP*kappa + 0*r, (2*MQ4['u'] + MQ4['d'])*r)  # chiral part ~ kappa; quark-mass part already in visible m_p (r ~ kappa)
    mK = 0.4957*math.sqrt(r*kappa)
    return dict(kappa=kappa, m_pi=mpi, f_pi=fpi, m_K=mK, m_B=mB, m_glueball=1.7*kappa, mq={k: v*r for k, v in MQ4.items()})

def relic(S, xi=0.075, Ob_ratio=5.36):
    """symmetric thermal relic (cold sector: Omega ∝ xi x_fD / <sigma v>, Feng-Tu-Yu 0808.2318) vs asymmetric requirement."""
    k = S['kappa']
    sv_pp = 6e-16/k**2                      # visible pbar-p annihilation sigma v ~ 6e-16 cm3/s at low v, scaled 1/kappa^2
    sv_pipi = 0.3/S['m_pi']**2*GeV2cm3s     # chiral pi-pi annihilation ~ c/m^2
    need = 2.2e-26*xi                       # cold sector needs xi times the WIMP value
    m_unit = MP*math.sqrt(6e-16/need)       # mass at which strong annihilation gives the full relic (Griest-Kamionkowski-like)
    return dict(sv_BB=sv_pp, sv_pipi=sv_pipi, sv_needed=need, Omega_sym_B_frac=need/sv_pp, Omega_sym_pi_frac=need/sv_pipi,
                m_unitarity_TeV=m_unit/1e3, eta_ratio_needed=Ob_ratio*MP/S['m_B'])   # n_BD/n_b

def sidm_strong(S, v_kms):
    """s-wave unitarity ceiling sigma <= 4 pi/k^2 (Tulin-Yu 1705.02358) and scaled np cross section (20.4 b at threshold, ∝ 1/kappa^2)."""
    m = S['m_B']; k = (m/2)*v_kms/c_kms
    uni = 4*math.pi/k**2*GeV2cm2/(m*GeV_g); scaled = 20.4e-24/S['kappa']**2/(m*GeV_g)
    return dict(unitarity_max=uni, scaled_np=scaled)

def sidm_coulomb(m, aD, v_kms, lnL=60.0):    # ionized charged DM, transfer cross section (Agrawal et al 1610.04611)
    b = v_kms/c_kms; return 8*math.pi*aD**2/(m**2*b**4)*lnL*GeV2cm2/(m*GeV_g)

def plasma(m, aD): amax = 6.2e-29*m**2; return dict(alpha_max=amax, orders=math.log10(aD/amax))   # 2411.11958

def pionic_atom(S, aD, xi0):
    """dark 'hydrogen' = dark proton + flavoured pi^- (the only negative stable carrier; no dark leptons). Reuses KKRW 0909.0753 freeze-out."""
    d_e = S['m_pi']/0.51099895e-3; d_p = S['m_B']/0.93827209; d_a = aD*137.035999
    X = DM.residual_ionization(d_e, d_a, d_p, xi0)
    mu = S['m_pi']*S['m_B']/(S['m_pi'] + S['m_B']); a0 = 1/(aD*mu); B = 0.5*aD**2*mu
    sig_atom = 10*a0**2*GeV2cm2/((S['m_B'] + S['m_pi'])*GeV_g)   # generous geometric atom-atom ~10 a0^2
    return dict(X_ion=X, B_GeV=B, sig_m_atom=sig_atom)

def dNeff(xi_rh=0.075, massless_U1=True, gD_hi=2*8 + 7/8*48 + 2, gs_hi=106.75):
    """entropy conserved separately; after confinement all dark hadrons dump into gamma_D (massless branch). Bose: dN = (8/7)(11/4)^(4/3) (g/2) xi^4"""
    if not massless_U1: return dict(xi_today=0.0, dNeff=0.0)
    xi0 = xi_rh*(gD_hi/2)**(1/3)*(3.909/gs_hi)**(1/3)
    return dict(xi_today=xi0, dNeff=(8/7)*(11/4)**(4/3)*xi0**4, dNeff_hot_early=(4/7)*gD_hi*xi_rh**4)

def pi0_lifetime_massiveU1(S, Ms, g=0.5):
    """massive Stueckelberg U(1) at Ms: pi0_D -> t tbar via axial Z' exchange, Gamma ~ Nc g^4 f^2 m_t^2 m_pi/(8 pi Ms^4) (helicity-suppressed)"""
    mt = 172.7
    if S['m_pi'] < 2*mt: mt = 4.18
    G = 3*g**4*S['f_pi']**2*mt**2*S['m_pi']/(8*math.pi*Ms**4); return 6.582e-25/G

def u57_partial(r_D=3000.0, kappa_D=0.0, xi_D=0.075, U1_massless=0.0, alpha_D=0.01, B_charge_lightest=0.0, M_s=1e16, eta_ratio=0.0, L=dict(IN=0.0, EDGE=1.0, OUT=2.0)):
    S = spectrum(r_D, kappa_D or None); R = relic(S, xi_D); m = S['m_B']
    d30, d1k = sidm_strong(S, 30), sidm_strong(S, 1000); N = dNeff(xi_D, bool(U1_massless))
    out = dict(m_BD_GeV=m, m_piD_GeV=S['m_pi'], f_piD_GeV=S['f_pi'], Omega_sym_frac=R['Omega_sym_B_frac'], eta_ratio_needed=R['eta_ratio_needed'],
               sidm_dwarf=d30['unitarity_max'], sidm_cluster=d1k['unitarity_max'], dNeff_dark=N['dNeff'], S8_shift=0.0)
    # relic: all DM only if asymmetric with n_BD/n_b = eta_ratio_needed (knob eta_ratio)
    out['light_relic'] = L['EDGE'] if not eta_ratio else (L['IN'] if abs(math.log(eta_ratio/R['eta_ratio_needed'])) < math.log(1.1) else L['OUT'])
    sc = d30['unitarity_max']
    if U1_massless and B_charge_lightest:          # charged DM: Coulomb + plasma + atoms
        A = pionic_atom(S, alpha_D, N['xi_today']); X = A['X_ion']
        sc = (1 - X)**2*A['sig_m_atom'] + X**2*sidm_coulomb(m, alpha_D, 30); P = plasma(m, alpha_D)
        out.update(dark_ionized=X, plasma_orders=P['orders'], light_plasma=L['IN'] if (X < 0.01 or P['orders'] <= 0) else L['OUT'],
                   sidm_dwarf=sc, sidm_cluster=(1 - X)**2*A['sig_m_atom'] + X**2*sidm_coulomb(m, alpha_D, 1000))
    else: out['light_plasma'] = L['IN']            # neutral DM (or U(1) Higgsed at M_s): no plasma
    out['light_cores'] = L['IN'] if 0.5 <= out['sidm_dwarf'] <= 10 else (L['EDGE'] if 0.2 <= out['sidm_dwarf'] <= 30 else L['OUT'])
    out['light_cluster'] = L['IN'] if out['sidm_cluster'] < 0.5 else (L['EDGE'] if out['sidm_cluster'] < 1 else L['OUT'])
    out['light_dNeff'] = L['IN'] if N['dNeff'] < 0.1 else L['EDGE']
    if not U1_massless:                             # pi0_D/eta_D have no dark decay channel: must leave via M_s-suppressed operators before BBN
        tau = pi0_lifetime_massiveU1(S, M_s); out['tau_pi0D_s'] = tau
        out['light_pi0_BBN'] = L['IN'] if tau < 1 else (L['EDGE'] if tau < 1e4 else L['OUT'])
    out['light_S8'] = L['IN']                       # cold, heavy, collisionless: LCDM S8 (no help, no harm)
    return out

if __name__ == '__main__':
    for kap in (None, 3500.0, 900.0):
        S = spectrum(3000, kap); print('spectrum', {k: (round(v, 4) if isinstance(v, float) else v) for k, v in S.items()})
        print(' relic', relic(S)); print(' sidm30', sidm_strong(S, 30), 'sidm1000', sidm_strong(S, 1000))
    S = spectrum(3000, 3500.0); m = S['m_B']
    print('Coulomb sigma/m @30 km/s, aD=1e-2:', sidm_coulomb(m, 1e-2, 30), ' aD needed for 1 cm2/g:', math.sqrt(1/sidm_coulomb(m, 1.0, 30)))
    print('plasma', m, plasma(m, 1e-2), plasma(m, 1/137))
    N = dNeff(0.075); print('dNeff', N)
    for aD in (1e-1, 1e-2, 1e-3):
        try: print('pionic atom aD', aD, pionic_atom(S, aD, N['xi_today']))
        except Exception as e: print('atom fail', aD, e)
    for Ms in (1e6, 1e8, 1e10, 1e16): print('tau pi0D massive U1 Ms=%.0e: %.3g s' % (Ms, pi0_lifetime_massiveU1(S, Ms)))
    print('U57P massless charged', u57_partial(kappa_D=3500, U1_massless=1, B_charge_lightest=1))
    print('U57P massless neutral', u57_partial(kappa_D=3500, U1_massless=1))
    print('U57P massive', u57_partial(kappa_D=3500, U1_massless=0, M_s=1e16))

def u83(vD_ratio=3000.0, dD_p=0.0, xi_D=0.075, M_s_in=1e16, dark_U1_massless=0.0, knob_etaD=0.0):
    """C429 U83: partial dark copy (D6) observables - agent K unit; kappa_D read from the board's dD_p (PREREG_C429_AGENTS)."""
    o = u57_partial(r_D=vD_ratio or 3000.0, kappa_D=dD_p or 0.0, xi_D=xi_D, U1_massless=dark_U1_massless, M_s=M_s_in, eta_ratio=knob_etaD)
    return {k: (float(v) if isinstance(v, (int, float)) else v) for k, v in o.items()}
