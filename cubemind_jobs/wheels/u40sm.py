"""u40_sm: light-neutrino scale m3 for an SM-like quiver on D3-branes at a dP3 singularity in LVS (replaces the Pati-Salam
inverse seesaw of live_board.u40 for the h11=13 WP4[7,2,12,6,3] lead).

Mechanisms (all masses GeV unless _eV; v_u = 174.1 sin(beta) GeV):
 (a) 'weinberg_cc'  Conlon-Cremades hep-ph/0611144: physical dim-5 coefficient Zhat = e^{K/2} Z / Ktilde^2 with the local matter metric
                    Ktilde ~ k/Vol^{2/3}  =>  Lambda = M_P Vol^{1/3} ... inverted: Lambda = M_P * c_loc / Vol^{1/3}
                    (D7 on tau_s: c_loc = tau_s^{2/3}; D3 at a singularity: no tau_s factor, c_loc = k^2/Z = O(1)).  m3 = lam v_u^2 / Lambda.
 (a') 'weinberg_Ms' naive dim-5 suppressed by M_s (no canonical LVS normalisation; CC argue against it). Reported for comparison.
 (b) 'seesaw_inst'  Blumenhagen-Cvetic-Weigand hep-th/0609191 / Ibanez-Uranga hep-th/0609213: M_R = x M_s exp(-S_inst), S_E3 = 2 pi tau_inst
                    (Einstein-frame string units). m3 = y_D^2 v_u^2 / M_R (type-I seesaw; valid only if M_R >> y_D v_u).
 (c) 'dirac'        m3 = y_nu v_u. Perturbative D3-at-singularity Yukawas are Vol-independent (e^{K/2}/Ktilde^{3/2} ~ Vol^0) and O(1) or
                    symmetry-zero; a tiny y_nu needs an instanton, y_nu = exp(-S_D) (Cvetic-Richter-Weigand hep-th/0703028).
Lepton number in a D-brane quiver is a perturbative global remnant of Stueckelberg-massive U(1)s, so (a) is only generated
non-perturbatively at the singularity; (a) as a perturbative operator is therefore CONDITIONAL on L being broken.
"""
import math

M_P = 2.435e18          # reduced Planck mass, GeV
V_EW = 174.1            # GeV, <H> = v/sqrt(2)
L = {'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}


def _target():
    try:
        import regcache
        return math.sqrt(regcache.load()['dm3l'][0])
    except Exception:
        return 0.0503   # sqrt(2.534e-3 eV^2), NuFIT 6.0 NO


def _label(m3, tgt):
    if not (m3 > 0): return L['OUT']
    r = max(m3/tgt, tgt/m3)
    return L['IN'] if r <= 2 else (L['EDGE'] if r <= 5 else L['OUT'])


def tau_s_lvs(Vol, W0, a=2*math.pi, A=1.0):
    """LVS small-cycle size from Vol = 3 W0 sqrt(tau)/(4 a A) exp(a tau) (hep-th/0505076, leading order)."""
    t = 1.0
    for _ in range(80): t = math.log(Vol*4*a*A/(3*W0*math.sqrt(t)))/a
    return t


def u40_sm(M_s_in, m32, Vol, g_s, W0=3.79, mech='weinberg_cc', tanb=None, lam=1.0, c_loc=1.0,
           y_D=1.0, x_inst=1.0, S_inst=None, y_nu=None):
    """Returns m3 (eV) for the chosen mechanism + light_nu_osc_scale (IN: within x2 of sqrt(dm3l), EDGE: x5, OUT otherwise),
    plus every candidate and the parameter each would need to hit the target. m32, g_s enter only via the diagnostics."""
    tgt = _target(); s2b = 1.0 if tanb is None else tanb**2/(1 + tanb**2)
    vu2 = V_EW**2*s2b
    ts = tau_s_lvs(Vol, W0)
    # (a) Conlon-Cremades
    Lam_cc = M_P*c_loc/Vol**(1/3); m_cc = lam*vu2/Lam_cc*1e9
    Lam_req = vu2/(tgt*1e-9); Vol_req_cc = (M_P*c_loc/Lam_req)**3
    # (a') M_s-suppressed
    m_ms = lam*vu2/M_s_in*1e9
    # (b) instanton seesaw; default S = 2 pi tau_s (an E3 on a rigid cycle the size of the LVS small cycle)
    S = 2*math.pi*ts if S_inst is None else S_inst
    M_R = x_inst*M_s_in*math.exp(-S); mD = y_D*math.sqrt(vu2)
    m_ss = (mD**2/M_R*1e9) if M_R > 3*mD else float('nan')    # seesaw regime only
    MR_req = mD**2/(tgt*1e-9); S_req = math.log(x_inst*M_s_in/MR_req) if MR_req < x_inst*M_s_in else float('nan')
    # (c) Dirac
    y_req = tgt*1e-9/math.sqrt(vu2); S_D_req = -math.log(y_req)
    m_dir = (y_nu*math.sqrt(vu2)*1e9) if y_nu is not None else float('nan')
    m3 = {'weinberg_cc': m_cc, 'weinberg_Ms': m_ms, 'seesaw_inst': m_ss, 'dirac': m_dir}[mech]
    return dict(m3_eV=m3, mech=mech, light_nu_osc_scale=_label(m3, tgt), target_eV=tgt,
                Lambda_CC=Lam_cc, m3_CC_eV=m_cc, Vol_needed_CC=Vol_req_cc,
                m3_Ms_eV=m_ms,
                tau_s_LVS=ts, S_inst=S, M_R=M_R, m3_seesaw_eV=m_ss, S_inst_needed=S_req, M_R_needed=MR_req,
                m3_dirac_eV=m_dir, y_nu_needed=y_req, S_dirac_needed=S_D_req,
                m_soft_unseq=m32/math.sqrt(Vol), g_s=g_s)


if __name__ == '__main__':
    P = dict(M_s_in=3e15, m32=8.9e12, Vol=6.74e4, g_s=0.1065, W0=3.79)
    for mech, kw in [('weinberg_cc', {}), ('weinberg_cc', dict(c_loc=8.5)), ('weinberg_Ms', {}),
                     ('seesaw_inst', {}), ('seesaw_inst', dict(y_D=0.5)), ('seesaw_inst', dict(S_inst=2*math.pi/(6*0.1065))),
                     ('seesaw_inst', dict(S_inst=2*math.pi/0.1065)), ('dirac', dict(y_nu=1.0)), ('dirac', dict(y_nu=2.9e-13))]:
        r = u40_sm(mech=mech, **P, **kw)
        print(f"{mech:12s} {str(kw):34s} m3={r['m3_eV']:.3e} eV  label={r['light_nu_osc_scale']}")
    r = u40_sm(**P)
    for k in ['target_eV', 'Lambda_CC', 'Vol_needed_CC', 'tau_s_LVS', 'S_inst', 'M_R', 'S_inst_needed', 'M_R_needed',
              'y_nu_needed', 'S_dirac_needed', 'm_soft_unseq']:
        print(f"  {k:16s} {r[k]:.4g}")
    print('  y_D=0.5: S_needed =', round(u40_sm(**P, y_D=0.5)['S_inst_needed'], 3),
          '; y_D=0.01: S_needed =', round(u40_sm(**P, y_D=0.01)['S_inst_needed'], 3))
