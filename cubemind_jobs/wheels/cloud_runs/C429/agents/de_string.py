"""de_string(lam, beta): string-motivated exponential quintessence V = V0 exp(-lam phi/M_P), conformally coupled to cold dark matter only
(m_c ~ exp(-beta phi/M_P), the coupled.py / coupled2.py convention of the board: d rho_c/dN = -3 rho_c - beta rho_c phi').

Two routes, both returning the (w0, wa) that a CPL survey fit would read off H(z) on z in [0, 2.33] (same proxy as coupled.py H_cpl):
  * 'ss'  : Scherrer & Sen 2008 thawing approximation (arXiv:0712.3450, eq. 23):
            1 + w(a) = (lam^2/3) [1/sqrt(Om) - (1/Om - 1) artanh(sqrt(Om))]^2,  Om = Omega_phi(a) of LCDM.
            Valid for beta = 0 and slow roll (lam <~ 1); it overestimates 1+w for lam >~ 1.2 (checked against the ODE below).
  * 'ode' : exact background integration (field frozen at z_init, shooting on V0 and rho_c so that H0 = 1 and Omega_c0 fixed).
            z_init = 1100 reproduces the board (coupled.py, NI = -ln 1101); z_init = 1e5 adds the phi-matter-dominated era
            (phi-MDE, Amendola 1999) that a nonzero beta drives before recombination - the board omits it.
light_desi: the board's U62 rule (2503.14738 DESI DR2 + CMB + SN, 2-dof Gaussian sigma, worst of the three SN sets; DES slot = DES-Dovekie
2511.07517 as in the board registry): 0 IN (<= 2 sigma), 1 EDGE (<= 3), 2 OUT.
"""
import math, numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve, minimize
from scipy.stats import chi2 as _c2, norm as _n

h = 0.688; Oc, Ob = 0.12/h**2, 0.0224/h**2; Or = 2.469e-5*(1 + 0.2271*3.044)/h**2; Om = Oc + Ob   # = coupled.py
ZS = np.linspace(0, 2.33, 120)
DESI = {   # board registry (data_registry.json): (w0, wa), (s0, sa), rho
    'DESDovekie': ((-0.803, -0.72), (0.054, 0.21), -0.59),
    'PantheonP':  ((-0.838, -0.62), (0.055, 0.205), -0.55),
    'Union3':     ((-0.667, -1.09), (0.088, 0.29), -0.54),
    'DESY5':      ((-0.752, -0.86), (0.057, 0.215), -0.59),   # reported only (board default DES slot is Dovekie)
}

def H_cpl(z, w0, wa):
    a = 1/(1 + z); ODE = 1 - Om - Or
    return np.sqrt(Or*a**-4 + Om*a**-3 + ODE*a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a)))

def _fit_cpl(z, H):
    f = lambda x: float(np.sum((H_cpl(z, x[0], x[1])/H - 1)**2))
    r = minimize(f, [-0.9, -0.3], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-14, maxfev=2000))
    return float(r.x[0]), float(r.x[1]), math.sqrt(r.fun/len(z))

# ---------- route 1: Scherrer-Sen thawing approximation ----------
def _ss_1pw(a, lam):
    ODE = 1 - Om - Or; Oph = 1/(1 + (1/ODE - 1)*a**-3); s = math.sqrt(Oph)
    return lam*lam/3*(1/s - (1/Oph - 1)*math.atanh(s))**2

def ss(lam):
    def H(z):
        a = 1/(1 + z); I = quad(lambda x: 3*_ss_1pw(math.exp(x), lam), math.log(a), 0)[0]   # ln(rho/rho0) = 3 int_a^1 (1+w) dln a
        return math.sqrt(Or*a**-4 + Om*a**-3 + (1 - Om - Or)*math.exp(I))
    Hz = np.array([H(z) for z in ZS]); return _fit_cpl(ZS, Hz)

# ---------- route 2: exact coupled background ----------
def _integrate(lam, beta, V0, rci, NI, dense=False):
    def rhs(N, y):
        p, dp, rc = y; V = V0*math.exp(-lam*p); rb, rr = 3*Ob*math.exp(-3*N), 3*Or*math.exp(-4*N)
        H2 = (rr + rb + rc + V)/(3 - dp*dp/2); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
        return [dp, -(3 + dlnH)*dp + lam*V/H2 + beta*rc/H2, -3*rc - beta*rc*dp]
    NS = -np.log1p(ZS)[::-1]
    return solve_ivp(rhs, (NI, 0.0), [0.0, 0.0, rci], rtol=1e-9, atol=1e-12, method='LSODA', dense_output=dense, t_eval=None if dense else NS)

def _Hof(lam, V0, y, N):
    p, dp, rc = y; V = V0*np.exp(-lam*p); return np.sqrt((3*Or*np.exp(-4*N) + 3*Ob*np.exp(-3*N) + rc + V)/(3 - dp*dp/2))

def ode(lam, beta, z_init=1100.0):
    NI = -math.log1p(z_init)
    def F(x):
        V0, rci = math.exp(x[0]), math.exp(x[1]); s = _integrate(lam, beta, V0, rci, NI)
        if s.status != 0 or s.y.shape[1] != len(ZS): return [10.0, 10.0]
        y = s.y[:, -1]; return [math.log(_Hof(lam, V0, y, 0.0)), math.log(y[2]/(3*Oc))]
    x, _, ier, _ = fsolve(F, [math.log(3*(1 - Om - Or)), math.log(3*Oc*(1 + z_init)**3)], full_output=True, xtol=1e-12)
    if ier != 1 or max(abs(v) for v in F(x)) > 1e-7: return None
    V0, rci = math.exp(x[0]), math.exp(x[1]); s = _integrate(lam, beta, V0, rci, NI); Hm = _Hof(lam, V0, s.y, s.t); z = np.expm1(-s.t)
    w0, wa, rms = _fit_cpl(z, Hm)
    d = _integrate(lam, beta, V0, rci, NI, dense=True); p_end = float(d.y[0, -1])
    N1100 = -math.log(1101.0); p1100, dp1100, rc1100 = d.sol(N1100) if NI < N1100 else (0.0, 0.0, rci)
    H1100 = float(_Hof(lam, V0, np.array([p1100, dp1100, rc1100]), N1100))
    Ode1100 = (H1100**2*dp1100**2/2 + V0*math.exp(-lam*p1100))/(3*H1100**2)   # early dark energy fraction at last scattering
    return dict(w0=w0, wa=wa, proj_rms=rms, dphi=abs(p_end), dm_mass_ratio=math.exp(-beta*(p_end - p1100)), Ode_1100=Ode1100)

def desi(w0, wa):
    out = {}
    for tag, ((m0, ma), (s0, sa), rho) in DESI.items():
        v = np.array([w0 - m0, wa - ma]); C = np.array([[s0*s0, rho*s0*sa], [rho*s0*sa, sa*sa]]); d2 = float(v @ np.linalg.solve(C, v))
        out[tag] = float(_n.isf(_c2.sf(d2, 2)/2))
    worst = max(out[k] for k in ('DESDovekie', 'PantheonP', 'Union3'))
    return out, (0 if worst <= 2 else (1 if worst <= 3 else 2))

def de_string(lam, beta=0.0, route='ode', z_init=1100.0):
    """drop-in: (w0, wa) as a survey reads them, the board's DESI light, and a verdict. route 'ss' (Scherrer-Sen, beta must be 0) or 'ode'."""
    if route == 'ss':
        if beta: raise ValueError("Scherrer-Sen route is uncoupled (beta = 0)")
        w0, wa, rms = ss(lam); extra = dict(proj_rms=rms)
    else:
        r = ode(lam, beta, z_init)
        if r is None: return dict(w0=float('nan'), wa=float('nan'), light_desi=2, verdict='no solution (shooting failed)')
        w0, wa = r.pop('w0'), r.pop('wa'); extra = r
    sig, light = desi(w0, wa)
    notes = []
    if lam >= math.sqrt(2): notes.append('lam >= sqrt2: meets strong dS conjecture')
    if lam > math.sqrt(3) + 0.036: notes.append('lam > ~sqrt3: no acceleration today (2405.09323 eq 3.12)')
    if abs(beta) > 0.066: notes.append('|beta| above Planck 2015 coupled-DE bound 0.066 used as the board anchor')
    if extra.get('Ode_1100', 0) > 0.02: notes.append('early DE at z=1100 = %.3f (CMB-sensitive)' % extra['Ode_1100'])
    verdict = ['IN', 'EDGE', 'OUT'][light] + ' (worst %.2f sigma)' % max(sig['DESDovekie'], sig['PantheonP'], sig['Union3']) + ('; ' + '; '.join(notes) if notes else '')
    return dict(w0=w0, wa=wa, light_desi=light, verdict=verdict, sigma=sig, **extra)

if __name__ == '__main__':
    import sys
    lam_str = 2/math.sqrt(3)   # K3-fibre KK-loop term slope (see report); candidate string lambda
    cases = [('ss', 0.7, 0.0, 1100), ('ode', 0.7, 0.0, 1100), ('ss', 1.0, 0.0, 1100), ('ode', 1.0, 0.0, 1100),
             ('ss', 1.5, 0.0, 1100), ('ode', 1.5, 0.0, 1100), ('ode', 1.5, -0.2, 1100), ('ode', 1.5, -0.2, 1e5),
             ('ss', lam_str, 0.0, 1100), ('ode', lam_str, 0.0, 1100), ('ode', lam_str, -0.066, 1100), ('ode', lam_str, -0.1, 1100), ('ode', lam_str, -0.2, 1100), ('ode', lam_str, -0.2, 1e5),
             ('ode', 1/math.sqrt(3), 0.0, 1100), ('ode', math.sqrt(8/3), 0.0, 1100), ('ode', math.sqrt(8/3), -0.2, 1100)]
    # teeth: the ODE route must reproduce the board's coupled.py exp-shape numbers (C361 teeth point and the natural dials)
    ref = {(1.5, -0.2): (-0.7149, -0.8029), (0.77, -0.066): (-0.9214, -0.2042), (1.5, 0.0): (-0.6179, -0.5009)}
    for (l, b), (w0r, war) in ref.items():
        r = de_string(l, b); ok = abs(r['w0'] - w0r) < 2e-3 and abs(r['wa'] - war) < 5e-3
        print('TEETH board match', (l, b), round(r['w0'], 4), round(r['wa'], 4), 'PASS' if ok else 'FAIL')
    for route, l, b, zi in cases:
        r = de_string(l, b, route=route, z_init=zi)
        print(f"{route:3s} lam={l:.4f} beta={b:+.3f} z_init={zi:g}: w0={r['w0']:.3f} wa={r['wa']:.3f} light={r['light_desi']} | "
              + ' '.join(f"{k}={v:.2f}" for k, v in r['sigma'].items()) + ' | ' + ' '.join(f"{k}={v:.3g}" for k, v in r.items() if k in ('dphi', 'dm_mass_ratio', 'Ode_1100')) + ' | ' + r['verdict'])
