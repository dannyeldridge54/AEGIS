"""Epstein zeta of the torus tau = x + i y (the UFE's E(tau,s)), three independent ways.
E(tau,s) = sum' y^s / |m + n tau|^(2s).  Completed: Lam(s) = pi^-s Gamma(s) E(tau,s) = Lam(1-s); real on Re s = 1/2.
V1 theta/Ewald split (uses the functional equation): Lam = sum' [G(s,piQ)(piQ)^-s + G(1-s,piQ)(piQ)^(s-1)] - 1/s - 1/(1-s), Q = |m+n tau|^2/y.
V2 Chowla-Selberg Fourier series in x (Bessel K).
V3 knots only: tau = rho -> 6 (sqrt3/2)^s zeta(s) L(s,chi_-3); tau = i -> 4 zeta(s) L(s,chi_-4)."""
import mpmath as mp
mp.mp.dps = 20
def _pts(tau, R, Qmax=14):
    x, y = mp.re(tau), mp.im(tau); out = []          # D2631: Q in mpmath (float tau cost 1e-7 at t >= 14)
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            if m == 0 and n == 0: continue
            Q = ((m + n*x)**2 + (n*y)**2)/y
            if Q < Qmax: out.append(Q)
    return out
_cache = {}
def lam_v1(tau, s, R=None):
    with mp.workdps(20 + int(abs(float(mp.im(s))))):      # D2633 D1: Lambda ~ e^(-pi t/4) cancels O(1) terms; digits must grow with t
        return _lam_v1(tau, s, R)
def _lam_v1(tau, s, R=None):
    T = abs(float(mp.im(s))); Qmax = 14 + T; R = R or 12 + int(T)          # D2631 D2: cutoff grows with |t| (1/|Gamma| ~ e^(pi|t|/2))
    key = (complex(tau), R, Qmax)
    if key not in _cache: _cache[key] = _pts(tau, R, Qmax)
    tot = -1/s - 1/(1 - s)
    for Q in _cache[key]:
        a = mp.pi*Q; tot += mp.gammainc(s, a)*a**(-s) + mp.gammainc(1 - s, a)*a**(s - 1)
    return tot
def E_v1(tau, s): return lam_v1(tau, s)*mp.pi**s/mp.gamma(s)
def E_v2(tau, s, K=40):
    x, y = mp.re(tau), mp.im(tau)
    t = 2*mp.zeta(2*s)*y**s + 2*mp.sqrt(mp.pi)*mp.gamma(s - 0.5)*mp.zeta(2*s - 1)*y**(1 - s)/mp.gamma(s)
    acc = 0
    for k in range(1, K + 1):
        sig = mp.fsum(d**(1 - 2*s) for d in range(1, k + 1) if k % d == 0)
        acc += k**(s - 0.5)*sig*mp.besselk(s - 0.5, 2*mp.pi*k*y)*mp.cos(2*mp.pi*k*x)
    return t + 8*mp.pi**s*mp.sqrt(y)/mp.gamma(s)*acc
chi3 = lambda n: [0, 1, -1][n % 3]; chi4 = lambda n: [0, 1, 0, -1][n % 4]
def E_v3(tau, s):
    if abs(complex(tau) - complex(-0.5, 3**0.5/2)) < 1e-12 or abs(complex(tau) - complex(0.5, 3**0.5/2)) < 1e-12:
        return 6*(mp.sqrt(3)/2)**s*mp.zeta(s)*mp.dirichlet(s, [0, 1, -1])
    if abs(complex(tau) - 1j) < 1e-12: return 4*mp.zeta(s)*mp.dirichlet(s, [0, 1, 0, -1])
    return None
def Z_line(tau, t):
    """Real function on the critical line whose sign changes are zeros of E(tau,1/2+it): Lam(1/2+it) (real by the functional equation)."""
    v = lam_v1(tau, mp.mpc(0.5, t)); return float(mp.re(v)), float(abs(mp.im(v)))
