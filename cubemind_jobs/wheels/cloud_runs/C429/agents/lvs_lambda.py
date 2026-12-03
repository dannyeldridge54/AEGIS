"""lvs_lambda.py (agent LV) -- the LVS vacuum with the small-cycle volume coefficient lambda kept.

Model (M_P = 1, Einstein-frame string units, the repo's conventions):
  Vol = tau_b^(3/2) - lam tau_s^(3/2),  W = W0 + A_s e^(-a T_s),  K = -2 ln(Vol + xih/2)
  xih = -chi zeta(3) / (2 (2pi)^3 g_s^(3/2))                     (BBCQ hep-th/0502058 eq. 9; xi -> xi g_s^-3/2, CQ hep-th/0509012 after eq. 10)
  U = P [ 8 a^2 A^2 sqrt(tau) e^(-2 a tau)/(3 lam Vol) - 4 a A W0 tau e^(-a tau)/Vol^2 + 3 xih W0^2/(4 Vol^3) ],  P = g_s/(8 pi)
                                                                    (CQ hep-th/0509012 eq. 13 with alpha = 1; CQS hep-th/0505076 eq. 47 form)
Stationary in tau at fixed Vol (CQ 0509012 eq. 14):  x = A e^(-a tau) = 3 lam W0 sqrt(tau)(a tau - 1)/(a Vol (4 a tau - 1)) = W0 y(tau)/Vol.
Stationary in Vol: with y fixed the conditions depend on tau alone:
  S(tau) = -8a^2 y^2 sqrt(tau)/(3 lam) + 8 a y tau - 9 xih/4      (= Vol^4 dU/dVol / (P W0^2))
  F(tau) =  8a^2 y^2 sqrt(tau)/(3 lam) - 4 a y tau + 3 xih/4      (= Vol^3 U / (P W0^2))
  mode 'leading': lam tau^(3/2) = xih/2, y = 3 lam sqrt(tau)/(4 a)   (CQ 0509012 eq. 15 at its minimum; the repo's lambda = 1 closure)
  mode 'ads'    : S(tau) = 0 exactly (the AdS LVS minimum)
  mode 'uplift' : S + n_up F = 0 (Minkowski after an uplift D/Vol^n_up; tau-equation unchanged by the uplift)
Then Vol = W0 y(tau) e^(a tau)/A_s (or A_s from Vol).
Downstream (repo conventions): m32 = sqrt(g_s/8pi) W0/Vol;  M_s = g_s^(1/4)/sqrt(4 pi Vol) (scales.py);  M1 = x M_s e^(-2 pi tau_s) (field.py l.300, x = 1);
eps = 3 M1 m_nu/(8 pi v^2);  eta = 7.04 (8/23) 1.5 (T_rh/m_phi) eps / D;  r_flav = m32/(sqrt2 M_s).
"""
import math
from scipy.optimize import brentq

MP = 2.435e18
ZETA3 = 1.2020569031595942
LAM_DP3 = math.sqrt(2)/(3*math.sqrt(6))          # field.py LOOP_LAMBDA_DP3, D^3 = 6 -> 0.19245
ETA_OBS = 6.1e-10
# board snapshot (ufe_status.json, lead quiver_onehost at the solved vacuum W0 3.789, g_s 0.1065): T_rh, m_inflaton, eta_B_max (incl. dilution)
BOARD = dict(T_rh=641176294.39, m_inf=5013422467876.88, eta_max=6.504962586786875e-10, M1=13787447872.18)


def xi_hat(chi, gs): return -chi*ZETA3/(2*(2*math.pi)**3)/gs**1.5
def MS(Vol, gs): return gs**0.25*MP/math.sqrt(4*math.pi*Vol)

def _y(t, lam, a, mode):
    return 3*lam*math.sqrt(t)/(4*a) if mode == 'leading' else 3*lam*math.sqrt(t)*(a*t - 1)/(a*(4*a*t - 1))

def _SF1(t, lam, a):
    y = _y(t, lam, a, 'ads'); q = 8*a*a*y*y*math.sqrt(t)/(3*lam)
    return -q + 8*a*y*t, q - 4*a*y*t

def _SF(t, lam, a, xih, others=()):
    """others: further blow-up cycles (lam_n, a_n, tau_n) sitting at their own tau-stationary point (e.g. agent I's inflaton cycle)"""
    S, F = _SF1(t, lam, a)
    for ln, an, tn in others: s1, f1 = _SF1(tn, ln, an); S += s1; F += f1
    return S - 9*xih/4, F + 3*xih/4

def tau_s(lam, a, xih, mode='leading', n_up=4/3, others=()):
    if mode == 'leading': return ((xih/2 - sum(ln*tn**1.5 for ln, an, tn in others))/lam)**(2/3)
    g = (lambda t: _SF(t, lam, a, xih, others)[0]) if mode == 'ads' else (lambda t: sum((1, n_up)[i]*v for i, v in enumerate(_SF(t, lam, a, xih, others))))
    return brentq(g, 1.0/a + 1e-9, 500.0, xtol=1e-14)

def lepto(M1, m32, Vol, T_rh=None, m_inf=None):
    """board rail (field.py l.298-311) with the board's T_rh, m_inflaton and dilution; dilution held at the board value"""
    T = BOARD['T_rh'] if T_rh is None else T_rh; m = BOARD['m_inf'] if m_inf is None else m_inf
    eps = lambda M: 3*M*0.05e-9/(8*math.pi*174.0**2)
    raw = lambda M: 7.04*(8/23)*1.5*(T/m)*eps(M) if m > 2*M else 0.0
    D = raw(BOARD['M1'])/BOARD['eta_max']                     # board's volume-modulus dilution factor
    thermal = T >= max(M1, 1e9); eta = 1.0 if thermal else raw(M1)/D
    st = 'PASS' if thermal or eta >= ETA_OBS else ('EDGE' if eta >= ETA_OBS/3 else 'FAIL')
    return dict(eps=eps(M1), eta=eta, dilution=D, thermal=thermal, status=st)

def lvs(W0, g_s, chi, lam, A_s=None, Vol=None, a=2*math.pi, mode='leading', n_up=4/3, x_maj=1.0, others=()):
    xih = xi_hat(chi, g_s); t = tau_s(lam, a, xih, mode, n_up, others); y = _y(t, lam, a, mode)
    if Vol is None:
        A_s = 1.0 if A_s is None else A_s; Vol = W0*y*math.exp(a*t)/A_s
    else:
        A_s = W0*y*math.exp(a*t)/Vol
    m32 = math.sqrt(g_s/(8*math.pi))*W0*MP/Vol; Ms = MS(Vol, g_s); M1 = x_maj*Ms*math.exp(-2*math.pi*t)
    # naturalness: E3 (a = 2pi) prefactor A_s is a one-loop determinant, O(1) (Witten hep-th/9604030; BBCQ eq. 14 'model dependent constants')
    #             SU(N) condensate: a = 2pi/N, A ~ N (times O(1)); N needed for A = N to give this Vol at this tau equation
    nat = 0.01 <= A_s <= 100
    def vol_N(N):
        aa = 2*math.pi/N; tt = tau_s(lam, aa, xih, mode, n_up, others)
        return W0*_y(tt, lam, aa, mode)*math.exp(aa*tt)/N
    try: N_cond = brentq(lambda N: math.log(vol_N(N)/Vol), 1.0001 if mode == 'leading' else 1.05, 60.0)
    except ValueError: N_cond = float('nan')
    verdict = (f"tau_s {t:.3f}, A_s {A_s:.3g}: " + ('natural E3 prefactor' if nat else 'A_s far from O(1): unnatural for an E3 (a = 2pi)')
               + (f"; an SU(N) condensate with A ~ N gives this Vol at N = {N_cond:.2f}" if N_cond == N_cond else ''))
    return dict(Vol=Vol, tau_s=t, A_s=A_s, m32=m32, M_s=Ms, M1=M1, xi_hat=xih, y=y, e3=math.exp(-2*math.pi*t),
                r_flav=m32/(math.sqrt(2)*Ms), N_cond=N_cond, verdict=verdict, mode=mode, lam=lam)

def potential(Vol, t, W0, g_s, chi, lam, A_s, a=2*math.pi):
    xih = xi_hat(chi, g_s); e = A_s*math.exp(-a*t)
    return g_s/(8*math.pi)*(8*a*a*e*e*math.sqrt(t)/(3*lam*Vol) - 4*a*e*W0*t/Vol**2 + 3*xih*W0**2/(4*Vol**3))


if __name__ == '__main__':
    W0, gs, chi = 3.7894692544082362, 0.10649071257958663, -72
    for mode in ('leading', 'ads', 'uplift'):
        print(f'--- mode {mode}')
        for lam, kw in ((1.0, {}), (LAM_DP3, dict(Vol=67393.598)), (LAM_DP3, dict(A_s=1.0))):
            d = lvs(W0, gs, chi, lam, mode=mode, **kw); L = lepto(d['M1'], d['m32'], d['Vol'])
            print(f" lam {lam:.4f} {list(kw) or ['A_s=1']}: Vol {d['Vol']:.4g} tau_s {d['tau_s']:.4f} A_s {d['A_s']:.4g} m32 {d['m32']:.3g} M_s {d['M_s']:.3g} "
                  f"M1 {d['M1']:.3g} e3 {d['e3']:.3g} r {d['r_flav']:.4g} N_cond {d['N_cond']:.3g} | eta {L['eta']:.3g} {L['status']}")


def test():
    """repo reproduction: lambda = 1, A_s = 1, leading order == field.py l.135-137 / l.299-300 and ufe_status B4/C3b"""
    W0, gs = 3.7894692544082362, 0.10649071257958663
    d = lvs(W0, gs, -72, 1.0); L = lepto(d['M1'], d['m32'], d['Vol'])
    xi_ = 72*1.2020569/(2*(2*math.pi)**3); ts = (xi_/(2*gs**1.5))**(2/3); V = 3*W0*math.sqrt(ts)/(4*2*math.pi)*math.exp(2*math.pi*ts)
    ok = [abs(d['tau_s']/ts - 1) < 1e-6, abs(d['Vol']/V - 1) < 1e-6, abs(d['Vol']/67393.598 - 1) < 1e-5,
          abs(d['M_s']/1511515638333313.5 - 1) < 1e-5, abs(d['M1']/13787447872.18 - 1) < 1e-5, abs(L['eta']/6.504962586786875e-10 - 1) < 1e-6, L['status'] == 'PASS',
          abs(lvs(W0, gs, -72, 1.0, Vol=d['Vol'])['A_s'] - 1) < 1e-9]
    # agent I cross-check: lam_dP3, uplifted (n_up 4/3), inflaton cycle tau_n 2.108 at A_n = 1 -> tau_s 4.797, A_s 3.39e7 (kmi.Blowup)
    e = lvs(W0, gs, -72, LAM_DP3, Vol=67393.59815307437, mode='uplift', others=[(LAM_DP3, 2*math.pi, 2.1081801008655647)])
    ok += [abs(e['tau_s'] - 4.797123703910924) < 1e-6, abs(e['A_s']/33945178.778459415 - 1) < 1e-5]
    return all(ok), ok

if __name__ == '__main__':
    print('test', test())
