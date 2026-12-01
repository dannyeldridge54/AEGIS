"""C136 the reverse thread as a field (D1626/D1638 model, not a CPL point): V = V_L (1 - 7.30 e^(-beta phi)), beta = 2 sqrt 2 (10D), M_P = 1, H0 = 1.
Frozen at a = 1e-3 at height amp = 7.30 e^(-beta phi_i); V_L shot so Omega_phi(today) closes the universe. Klein-Gordon in N = ln a:
  phi'' + (3 + dlnH/dN) phi' + V'(phi)/H^2 = 0,  H^2 = (rho_m + rho_r + V)/(3 - phi'^2/2),  dlnH/dN = -(rho_m + 4/3 rho_r + H^2 phi'^2)/(2 H^2).
Nonviable if V < 0 before today (the shortcut curve; the exact SERAPIS curve floors at rho instead, D1638).
Control: amp -> 0 must give LCDM (w = -1 to 1e-6)."""
import math, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
A_, BETA = 7.30, 2*math.sqrt(2)
def run(amp, Om, Or, VL, beta=BETA, n=400):
    phi0 = math.log(A_/amp)/beta
    V = lambda p: VL*(1 - A_*math.exp(-beta*p)); dV = lambda p: VL*A_*beta*math.exp(-beta*p)
    def rhs(N, y):
        p, dp = y; a = math.exp(N); rm, rr = 3*Om*a**-3, 3*Or*a**-4; H2 = (rm + rr + V(p))/(3 - dp*dp/2)
        dlnH = -(rm + 4/3*rr + H2*dp*dp)/(2*H2); return [dp, -(3 + dlnH)*dp - dV(p)/H2]
    Ns = np.linspace(math.log(1e-3), 0, n); s = solve_ivp(rhs, (Ns[0], 0), [phi0, 0.0], t_eval=Ns, rtol=1e-8, atol=1e-10, method='LSODA')
    if s.status != 0 or s.y.shape[1] != n: return dict(H20=float('nan'), viable=False, failed=True)
    p, dp = s.y; a = np.exp(Ns); rm, rr = 3*Om*a**-3, 3*Or*a**-4; Vv = np.array([V(x) for x in p]); H2 = (rm + rr + Vv)/(3 - dp*dp/2)
    rho_phi = H2*dp*dp/2 + Vv; w = (H2*dp*dp/2 - Vv)/rho_phi
    return dict(N=Ns, a=a, H2=H2, w=w, Ophi0=rho_phi[-1]/(3*H2[-1]), H20=H2[-1], viable=bool(Vv.min() > 0), VL=VL, amp=amp)
def solve(amp, Om, Or, beta=BETA):
    """shoot V_L so that H(today) = H0 (= 1) -> flat universe with Omega_phi = 1 - Om - Or."""
    f = lambda VL: run(amp, Om, Or, VL, beta, n=120)['H20'] - 1.0
    base = 3*(1 - Om - Or)
    lo, hi = base, base*1.15; flo, fhi = f(lo), f(hi)   # C249 speed: bracket the root next to its LCDM value first (same brentq tolerance); fall back to the full scan
    f05 = f(0.5*base)   # C253 (referee on C249): the old scan takes the LOWEST root from 0.5 base up; a sign change below the bracket sends us to that scan
    for _ in range(12):
        if not (flo == flo and fhi == fhi): break
        if flo*fhi < 0:
            if lo > 0.5*base and f05 == f05 and f05*flo < 0: break   # a lower root exists - let the full scan find the lowest one
            return run(amp, Om, Or, brentq(f, lo, hi, xtol=1e-10), beta)
        if abs(flo) < abs(fhi): lo = max(lo/1.3, 0.5*base); flo = f(lo)   # C253: widen toward the smaller |f| whatever the sign (was: only when f > 0)
        else: hi = hi*1.3; fhi = f(hi)
    grid = [base*x for x in np.geomspace(0.5, 20, 40)]; vals = []
    for g in grid:
        v = f(g); vals.append(v)
        if len(vals) > 1 and vals[-2] == vals[-2] and v == v and vals[-2]*v < 0:
            VL = brentq(f, grid[len(vals) - 2], g, xtol=1e-10); return run(amp, Om, Or, VL, beta)
    raise ValueError('no flat solution')
import functools as _ft
@_ft.lru_cache(maxsize=4096)
def _E_cached(amp, om, orad):
    return _E_of_raw(amp, om, orad)
def E_of(amp, om, orad):   # C163 speed: same inputs, same answer - cached
    return _E_cached(float('%.12g' % amp), float('%.12g' % om), float('%.12g' % orad))
def _E_of_raw(amp, Om, Or, beta=BETA):
    r = solve(amp, Om, Or, beta); z = 1/r['a'][::-1] - 1; E = np.sqrt(r['H2'][::-1])
    ODE0 = 1 - Om - Or
    def E_fn(zz):
        zz = np.asarray(zz, float); inside = np.interp(zz, z, E)
        # above z = 999 the field is frozen at V = V_L (1 - amp), a constant tiny next to matter/radiation
        frozen = np.sqrt(Om*(1 + zz)**3 + Or*(1 + zz)**4 + r['VL']*(1 - r['amp'])/3)
        return np.where(zz <= z[-1], inside, frozen)
    w0 = r['w'][-1]; i = np.argmin(abs(r['a'] - 0.5)); wa = (r['w'][i] - w0)/(1 - 0.5)   # CPL-equivalent read at a = 0.5
    return E_fn, dict(w0=float(w0), wa_eff=float(wa), viable=r['viable'])
if __name__ == '__main__':
    Om, Or = 0.1430/0.6736**2, 4.18e-5/0.6736**2*1.0
    E, info = E_of(1e-8, Om, Or); print('control amp -> 0:', info, ' PASS' if abs(info['w0'] + 1) < 1e-5 else ' FAIL')
    for amp in (0.05, 0.1, 0.2, 0.3, 0.35):
        try: E, info = E_of(amp, Om, Or); print(f'amp {amp}: w0 {info["w0"]:+.3f}  wa_eff {info["wa_eff"]:+.3f}  viable {info["viable"]}')
        except Exception as e: print(amp, 'fails', e)
