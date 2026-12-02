"""C362 (PREREG_C362_COUPLED_SHAPES): coupled quintessence with several potential shapes and a constant or growing coupling; same units and shooting as coupled.py."""
import math, functools, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, minimize
import coupled as Q
SHAPES = {
    'exp':     (lambda p, s: math.exp(-s*p), lambda p, s: -s*math.exp(-s*p), lambda s: 0.0),
    'hilltop': (lambda p, s: 1 - (p*s)**2/2, lambda p, s: -p*s*s, lambda s: 1e-3/s),
    'pngb':    (lambda p, s: 1 + math.cos(p*s), lambda p, s: -s*math.sin(p*s), lambda s: 0.1/s),
    'power':   (lambda p, s: max(p, 1e-6)**-s, lambda p, s: -s*max(p, 1e-6)**(-s - 1), lambda s: 1.0),
}

def integrate(shape, s, beta, growing, V0, rci, dense=False):
    v, dv, p0 = SHAPES[shape]; cnt = [0]
    def rhs(N, y):
        cnt[0] += 1
        if cnt[0] > 200000: raise RuntimeError('stiff: gave up')   # C362 guard: a pathological point is dropped, never hangs the search
        p, dp, rc = y; b = beta*math.exp(3*N) if growing else beta; V = V0*v(p, s); rb, rr = 3*Q.Ob*math.exp(-3*N), 3*Q.Or*math.exp(-4*N)
        H2 = (rr + rb + rc + V)/(3 - dp*dp/2); dlnH = -(rc + rb + 4/3*rr + H2*dp*dp)/(2*H2)
        return [dp, -(3 + dlnH)*dp - V0*dv(p, s)/H2 + b*rc/H2, -3*rc - b*rc*dp]
    return solve_ivp(rhs, (Q.NI, 0.0), [p0(s), 0.0, rci], rtol=1e-9, atol=1e-12, method='LSODA', dense_output=dense, t_eval=None if dense else Q.NS)

def _H(shape, s, V0, y, N):
    v = SHAPES[shape][0]; p, dp, rc = y; V = V0*np.array([v(x, s) for x in np.atleast_1d(p)]); rb, rr = 3*Q.Ob*np.exp(-3*N), 3*Q.Or*np.exp(-4*N)
    return np.sqrt((rr + rb + rc + V)/(3 - dp*dp/2))

@functools.lru_cache(maxsize=4096)
def project(shape, s, beta, growing):
    v = SHAPES[shape][0]
    def F(x):
        V0, rci = math.exp(x[0]), math.exp(x[1])
        try: r = integrate(shape, s, beta, growing, V0, rci)
        except RuntimeError: return [10.0, 10.0]
        if r.status != 0 or r.y.shape[1] != len(Q.NS): return [10.0, 10.0]
        y = r.y[:, -1]; return [math.log(_H(shape, s, V0, y[:, None], np.array([0.0]))[0]), math.log(y[2]/(3*Q.Oc))]
    x0 = [math.log(3*(1 - Q.Om - Q.Or)/max(v(SHAPES[shape][2](s), s), 1e-6)), math.log(3*Q.Oc*1101**3)]
    try: x, info, ier, msg = fsolve(F, x0, full_output=True, xtol=1e-12, maxfev=200)
    except Exception: return None
    if ier != 1 or max(abs(t) for t in F(x)) > 1e-8: return None
    V0, rci = math.exp(x[0]), math.exp(x[1])
    try: r = integrate(shape, s, beta, growing, V0, rci)
    except RuntimeError: return None
    Hm = _H(shape, s, V0, r.y, r.t); z = np.expm1(-r.t)
    f = lambda q: float(np.sum((Q.H_cpl(z, q[0], q[1])/Hm - 1)**2)); m = minimize(f, [-0.9, -0.3], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-14, maxfev=600))
    p, dp, rc = r.y; V = V0*np.array([v(t, s) for t in p]); K = Hm**2*dp*dp/2; w = (K - V)/(K + V)
    return dict(w0e=float(m.x[0]), wae=float(m.x[1]), proj_rms=math.sqrt(m.fun/len(z)), dphi=abs(float(p[-1] - SHAPES[shape][2](s))), w_field_min=float(w.min()), beta_today=beta)

def teeth():
    a = project('exp', 0.7707, -0.066, False); b = Q.project(0.7707, -0.066)   # the exp shape must reproduce coupled.py
    ok = a is not None and abs(a['w0e'] - b['w0e']) < 1e-6 and abs(a['wae'] - b['wae']) < 1e-6
    return ok, dict(exp_matches_C361=ok)

# ---- C363 the negative space tied through time: the dark proton's mass along the field's history (centre = today, out = earlier epochs)
SHAPE_CODE = {0: 'exp', 1: 'hilltop', 2: 'pngb', 3: 'power'}
@functools.lru_cache(maxsize=256)
def mass_history(shape, s, beta, growing):
    """returns (N grid from z = 1100 to today, ln m(N) - ln m(today)) for the coupled dark matter; before z = 1100 the field is frozen, so m is constant"""
    v = SHAPES[shape][0]
    def F(x):
        V0, rci = math.exp(x[0]), math.exp(x[1]); r = integrate(shape, s, beta, growing, V0, rci)
        if r.status != 0 or r.y.shape[1] != len(Q.NS): return [10.0, 10.0]
        y = r.y[:, -1]; return [math.log(_H(shape, s, V0, y[:, None], np.array([0.0]))[0]), math.log(y[2]/(3*Q.Oc))]
    x0 = [math.log(3*(1 - Q.Om - Q.Or)/max(v(SHAPES[shape][2](s), s), 1e-6)), math.log(3*Q.Oc*1101**3)]
    x = fsolve(F, x0, xtol=1e-12); r = integrate(shape, s, beta, growing, math.exp(x[0]), math.exp(x[1]), dense=True)
    N = np.linspace(Q.NI, 0.0, 600); p, dp, rc = r.sol(N); b = beta*np.exp(3*N) if growing else np.full_like(N, beta)
    lnm = -np.concatenate([[0.0], np.cumsum(0.5*(b[1:]*dp[1:] + b[:-1]*dp[:-1])*np.diff(N))])   # d ln m / dN = -beta(N) phi'
    return N, lnm - lnm[-1]

def drift_factor(shape, s, beta, growing, T_GeV):
    """m(epoch at temperature T) / m(today); T >= T(z = 1100) -> the frozen early value"""
    N, lnm = mass_history(shape, s, beta, growing); Nu = math.log(2.35e-13/max(T_GeV, 2.35e-13))
    return float(math.exp(np.interp(max(Nu, N[0]), N, lnm)))
