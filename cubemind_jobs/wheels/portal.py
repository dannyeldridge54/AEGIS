"""C205 (lock PREREG_C205): do the visible-dark portals (photon lace eps, Higgs lace lambda_HD) thermalize the sectors after the last reheating T_d?
Order-of-magnitude rates, declared x10 uncertainty in Gamma; lights IN < 0.1, EDGE 0.1-10, OUT > 10 on max Gamma/H over T < T_d."""
import math
import numpy as np
MPL, ALPHA, ME, MH, V = 1.22e19, 1/137.036, 0.000511, 125.25, 246.22
MQ = dict(u=2.16e-3, d=4.67e-3, s=0.0934, c=1.27, b=4.18, t=172.7); ML = dict(e=0.000511, mu=0.10566, tau=1.777); LAM_H = MH**2/(2*V*V)
def gstar(T): return 106.75 if T > 100 else (86.25 if T > 10 else 61.75)
def H(T): return 1.66*math.sqrt(gstar(T))*T*T/MPL
def Hv(T):   # C240: vectorised H(T)
    T = np.asarray(T); g = np.where(T > 100, 106.75, np.where(T > 10, 86.25, 61.75)); return 1.66*np.sqrt(g)*T*T/MPL
def grid(lo, hi, n=400): lo, hi = math.log(lo), math.log(max(hi, lo*1.0001)); return np.exp(lo + (hi - lo)*np.arange(n)/(n - 1))   # C240: numpy grid
def kinetic(eps, d_e, T_d):
    m = max(d_e*ME, ME); Tp = m/3
    Ts = grid(min(Tp/10, T_d), T_d); f = 0.1*ALPHA**2*Ts*np.where(Ts >= Tp, 1.0, np.exp(-np.clip(m/Ts - 3, 0, 745)))/Hv(Ts)   # C240 vectorised (same grid, same formula)
    x1 = float(f.max()); x = eps*eps*x1; return x, (1/math.sqrt(x1) if x1 > 0 else 1e30)
def contact(lam, r, T_d, m_hD=None):
    m = r*MH if m_hD is None else m_hD
    Ts = grid(max(min(m/30, T_d), 1e-3), T_d); f = 2.2e-3*Ts*np.where(Ts >= m, 1.0, np.exp(-np.clip(m/Ts - 1, 0, 745)))/Hv(Ts)   # C240 vectorised
    x1 = float(f.max()); x = lam*lam*x1; return x, (1/math.sqrt(x1) if x1 > 0 else 1e30)
def _K2(z):
    from scipy.special import kn; return kn(2, z)
def mixing(lam, r, d_e, T_d):
    vD = r*V; mhD = r*MH; th = lam*V*vD/abs(mhD**2 - MH**2) if abs(r - 1) > 1e-9 else min(lam*V*V/(MH*4.1e-3), 1.0)
    G0 = 0.0
    for f, m in MQ.items():
        mD = m*r
        if 2*mD < MH: y = math.sqrt(2)*m/V; G0 += 3*MH*y*y*th*th/(16*math.pi)*(1 - 4*mD*mD/MH**2)**1.5
    for f, m in ML.items():
        mD = m*d_e
        if 2*mD < MH: y = math.sqrt(2)*m/V; G0 += MH*y*y*th*th/(16*math.pi)*(1 - 4*mD*mD/MH**2)**1.5
    if G0 == 0: return 0.0, 1e30, th   # no open channel: sentinel (no limit)
    from scipy.special import kn as _kn
    Ts = grid(1.0, min(T_d, 160.0)); z = MH/Ts; g = np.where(Ts > 100, 106.75, np.where(Ts > 10, 86.25, 61.75))   # C240 vectorised
    f = G0*(Ts**3/(2*math.pi**2)*z*z*_kn(2, z))/(g*1.2020569*Ts**3/math.pi**2)/Hv(Ts); x = float(f.max()); x1 = x/(lam*lam) if lam > 0 else 0.0; return x, (1/math.sqrt(x1) if x1 > 0 else 1e30), th
def light(x): return 0.0 if x < 0.1 else (1.0 if x <= 10 else 2.0)
def u64(eps_D=1e-12, lamHD=1e-6, dD_h=1.0, dD_e=1.0, T_d_moduli=1e7, dD_p=1.0):
    dD_h = dD_h if dD_h and dD_h > 0 else dD_p   # same convention as U57/U48: dD_h = 0 means unset -> follow the dark proton
    k, eps_max = kinetic(eps_D, dD_e, T_d_moduli); c, lam_max_c = contact(lamHD, dD_h, T_d_moduli); m, lam_max_m, th = mixing(lamHD, dD_h, dD_e, T_d_moduli)
    return dict(portal_kinetic_ratio=k, eps_max=eps_max, portal_contact_ratio=c, lam_max_contact=lam_max_c, portal_mixing_ratio=m, lam_max_mixing=lam_max_m, higgs_mixing_angle=th,
                light_portal_kinetic=light(k), light_portal_higgs=max(light(c), light(m)))
def control():   # C205 D1: kinetic window re-centred on the same-criterion literature estimate 5e-9 (Berezhiani-Lepidi 0810.1317) x/÷ 3.2 (the declared x10 in Gamma)
    _, e = kinetic(1e-9, 1.0, 1e7); _, l = contact(1e-6, 0.0, 1e7, m_hD=MH)
    return dict(eps_max_mirror=e, lam_max_singlet=l, ok=1.5e-9 <= e <= 1.6e-8 and 1e-8 <= l <= 1e-6)
if __name__ == '__main__':
    print('control', control())
