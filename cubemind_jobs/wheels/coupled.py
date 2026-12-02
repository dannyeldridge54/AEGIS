"""C360 (PREREG_C360_COUPLED_QUINTESSENCE): canonical quintessence V0 e^(-lam phi) coupled to cold dark matter (constant beta), from z = 1100,
fitted to the board's expansion history (uncoupled matter + the record's CPL dark energy) on z in [0, 2.33]. M_P = 1, H0 = 1 (rho_crit0 = 3)."""
import math, json, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, minimize
h = 0.688; Oc, Ob = 0.12/h**2, 0.0224/h**2; Or = 2.469e-5*(1 + 0.2271*3.044)/h**2; Om = Oc + Ob; W0, WA = -0.7942708333333335, -0.791666666666667
NI = -math.log(1101.0); ZS = np.linspace(0, 2.33, 120); NS = -np.log1p(ZS)[::-1]

def H_board(z):
    a = 1/(1 + z); ODE = 1 - Om - Or
    return np.sqrt(Or*a**-4 + Om*a**-3 + ODE*a**(-3*(1 + W0 + WA))*np.exp(-3*WA*(1 - a)))

def integrate(lam, beta, V0, rci, dense=False):
    def rhs(N, y):
        p, dp, rc = y; V = V0*math.exp(-lam*p); rb, rr = 3*Ob*math.exp(-3*N), 3*Or*math.exp(-4*N)
        H2 = (rr + rb + rc + V)/(3 - dp*dp/2); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
        return [dp, -(3 + dlnH)*dp + lam*V/H2 + beta*rc/H2, -3*rc - beta*rc*dp]
    s = solve_ivp(rhs, (NI, 0.0), [0.0, 0.0, rci], rtol=1e-9, atol=1e-12, method='LSODA', dense_output=dense, t_eval=None if dense else NS)
    return s

def _H(lam, V0, y, N):
    p, dp, rc = y; V = V0*np.exp(-lam*p); rb, rr = 3*Ob*np.exp(-3*N), 3*Or*np.exp(-4*N)
    return np.sqrt((rr + rb + rc + V)/(3 - dp*dp/2))

def shoot(lam, beta):
    """V0 and rho_c(z=1100) so that H(today) = 1 and rho_c(today) = 3 Oc"""
    def F(x):
        V0, rci = math.exp(x[0]), math.exp(x[1]); s = integrate(lam, beta, V0, rci)
        if s.status != 0: return [10.0, 10.0]
        y = s.y[:, -1]; return [math.log(_H(lam, V0, y, 0.0)), math.log(y[2]/(3*Oc))]
    x0 = [math.log(3*(1 - Om - Or)), math.log(3*Oc*1101**3)]; x, info, ier, msg = fsolve(F, x0, full_output=True, xtol=1e-12)
    return math.exp(x[0]), math.exp(x[1]), ier == 1 and max(abs(v) for v in F(x)) < 1e-8

def deviation(lam, beta):
    V0, rci, ok = shoot(lam, beta)
    if not ok: return 1.0, None
    s = integrate(lam, beta, V0, rci); Hm = _H(lam, V0, s.y, s.t); z = np.expm1(-s.t)
    dev = float(np.max(np.abs(Hm/H_board(z) - 1)))
    p, dp, rc = s.y; V = V0*np.exp(-lam*p); H2 = Hm**2; rho_phi = H2*dp*dp/2 + V; w = (H2*dp*dp/2 - V)/rho_phi
    full = integrate(lam, beta, V0, rci, dense=True); mass = math.exp(-beta*full.y[0, -1])   # m_c(today)/m_c(z=1100) = e^{-beta (phi0 - 0)}
    return dev, dict(lam=lam, beta=beta, V0=V0, max_dev=dev, w0_field=float(w[-1]), w_min=float(w.min()), dphi=float(full.y[0, -1]), dm_mass_ratio=mass, fifth_force=2*beta**2)

def fit(beta_fixed=None):
    best = (1.0, None)
    for lam in np.linspace(0.2, 2.6, 13):
        for beta in ([beta_fixed] if beta_fixed is not None else np.linspace(-0.12, 0.12, 13)):
            d, info = deviation(lam, beta)
            if d < best[0]: best = (d, info)
    if best[1] is None: return best
    x0 = [best[1]['lam']] + ([] if beta_fixed is not None else [best[1]['beta']])
    f = lambda x: deviation(x[0], beta_fixed if beta_fixed is not None else x[1])[0]
    r = minimize(f, x0, method='Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-6, maxfev=200))
    return deviation(r.x[0], beta_fixed if beta_fixed is not None else r.x[1])

def teeth():
    # lam -> 0, beta = 0: a cosmological constant -> LCDM with the same Omega_m
    V0, rci, ok = shoot(1e-6, 0.0); s = integrate(1e-6, 0.0, V0, rci); Hm = _H(1e-6, V0, s.y, s.t); z = np.expm1(-s.t)
    Hl = np.sqrt(Or*(1 + z)**4 + Om*(1 + z)**3 + 1 - Om - Or); ok1 = ok and float(np.max(np.abs(Hm/Hl - 1))) < 1e-4
    # total energy conservation with a coupling: d(rho_c + rho_phi)/dN + 3 (rho_c + rho_phi + p_phi) = 0
    lam, beta = 1.0, 0.05; V0, rci, ok = shoot(lam, beta); s = integrate(lam, beta, V0, rci, dense=True); N = np.linspace(-3, 0, 400); y = s.sol(N)
    p, dp, rc = y; V = V0*np.exp(-lam*p); H2 = _H(lam, V0, y, N)**2; rph = H2*dp*dp/2 + V; pph = H2*dp*dp/2 - V; tot = rc + rph
    res = np.gradient(tot, N) + 3*(rc + rph + pph); ok2 = ok and float(np.max(np.abs(res[5:-5]/tot[5:-5]))) < 1e-3
    return ok1 and ok2, dict(lcdm_limit=ok1, energy_conservation=ok2)

if __name__ == '__main__':
    import time; t = time.time(); tt = teeth(); print('teeth', tt, flush=True)
    unc = fit(0.0); print('uncoupled', unc[1], flush=True)
    cpl = fit(); print('coupled', cpl[1], flush=True)
    passed = bool(tt[0] and cpl[1] and cpl[0] <= 0.01 and abs(cpl[1]['beta']) <= 0.066 and cpl[0] < unc[0])
    out = dict(teeth=tt, uncoupled=unc[1], coupled=cpl[1], verdict='PASS' if passed else 'MISS', seconds=round(time.time() - t, 1))
    json.dump(out, open('cloud_runs/C360_coupled.json', 'w'), indent=1, default=float); print('VERDICT', out['verdict'], out['seconds'], 's')

# ---- C361: the coupled field's expansion history projected onto (w0, wa), as the surveys read it (matter treated as uncoupled)
def H_cpl(z, w0, wa):
    a = 1/(1 + z); ODE = 1 - Om - Or
    return np.sqrt(Or*a**-4 + Om*a**-3 + ODE*a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a)))

import functools
@functools.lru_cache(maxsize=512)
def project(lam, beta):
    V0, rci, ok = shoot(lam, beta)
    if not ok: return None
    s = integrate(lam, beta, V0, rci); Hm = _H(lam, V0, s.y, s.t); z = np.expm1(-s.t)
    f = lambda x: float(np.sum((H_cpl(z, x[0], x[1])/Hm - 1)**2))
    r = minimize(f, [-0.9, -0.3], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-14, maxfev=600))
    full = integrate(lam, beta, V0, rci, dense=True); p, dp, rc = s.y; V = V0*np.exp(-lam*p); H2 = Hm**2; w = (H2*dp*dp/2 - V)/(H2*dp*dp/2 + V)
    return dict(w0e=float(r.x[0]), wae=float(r.x[1]), proj_rms=math.sqrt(r.fun/len(z)), dphi=abs(float(full.y[0, -1])), w_field_min=float(w.min()), dm_mass_ratio=math.exp(-beta*float(full.y[0, -1])))
