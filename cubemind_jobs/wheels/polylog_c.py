"""C378 D11: Li_s(e^mu) for s = 0..3 on BOTH sides of a flop wall (Re mu = 0), from mu = 2 pi i q.z directly (no principal log of x).
   Re mu < -ln2      : series sum x^k/k^s (60 terms, error < 1e-18)
   |Re mu| <= ln2    : the expansion in mu (Bernoulli/zeta), valid |mu| < 2 pi, after shifting Im mu into [-pi, pi]
   Re mu > ln2       : inversion  Li2(x) = -Li2(1/x) - pi^2/6 - (log(-x))^2/2,  Li3(x) = Li3(1/x) - (log(-x))^3/6 - pi^2/6 log(-x), log(-x) = mu - i pi sgn(Im mu)
 Li1 = -log(1 - x), Li0 = x/(1 - x) exactly. Teeth: against mpmath on both sides and continuity across the wall."""
import math, numpy as np
from scipy.special import zeta as _zeta, bernoulli as _bern
KS = 40; _B = _bern(KS + 4)
def _zeta_int(n):   # zeta at an integer n != 1
    if n >= 2: return float(_zeta(n))
    if n == 0: return -0.5
    m = 1 - n; return -_B[m]/m   # zeta(1 - m) = -B_m/m  (m >= 2); odd negative zeros come out 0
def _series(x, s, K=60):
    k = np.arange(1, K + 1); return np.sum(x[..., None]**k/k**s, -1)
def _mu_exp(mu, s):
    H = sum(1.0/j for j in range(1, s)); out = mu**(s - 1)/math.factorial(s - 1)*(H - np.log(-mu))
    for k in range(KS):
        if k == s - 1: continue
        out = out + _zeta_int(s - k)*mu**k/math.factorial(k)
    return out
def li(mu, s):
    mu = np.asarray(mu, complex); mu = mu - 2j*np.pi*np.round(mu.imag/(2*np.pi)); x = np.exp(np.minimum(mu.real, 700) + 1j*mu.imag); out = np.empty_like(mu)   # 21:58 fix: no overflow deep past a wall
    if s == 1: return np.where(mu.real > math.log(2), -(mu - 1j*np.pi*np.where(mu.imag >= 0, 1, -1)) - np.log1p(-np.exp(-mu)), -np.log1p(-x))   # Li1(x) = -log(1-x) = -log(-x) - log(1 - 1/x)
    if s == 0: return np.where(mu.real > math.log(2), -1/(1 - np.exp(-mu)), x/(1 - x))
    a = mu.real < -math.log(2); b = np.abs(mu.real) <= math.log(2); c = mu.real > math.log(2)
    out[a] = _series(x[a], s); out[b] = _mu_exp(mu[b], s)
    if c.any():
        lmx = mu[c] - 1j*np.pi*np.where(mu[c].imag >= 0, 1, -1); xi = np.exp(-mu[c])
        out[c] = (-_series(xi, 2) - np.pi**2/6 - lmx**2/2) if s == 2 else (_series(xi, 3) - lmx**3/6 - np.pi**2/6*lmx)
    return out
def teeth():
    import mpmath as mp; rng = np.random.default_rng(11); worst = 0.0
    for s in (1, 2, 3):
        for re in (-3.0, -0.8, -0.3, 0.2, 0.5, 0.9, 2.5):   # both sides of the wall
            mu = re + 1j*rng.uniform(-3, 3, 6); v = li(mu, s)
            ref = np.array([complex(mp.polylog(s, mp.exp(complex(m)))) for m in mu]); worst = max(worst, float(np.max(np.abs(v - ref)/np.maximum(np.abs(ref), 1))))
    # continuity across the wall along a path with Im mu = 0.7 (B-field on): no jump between the three formulas
    mu = np.linspace(-1.2, 1.2, 4001) + 0.7j; jump = max(float(np.max(np.abs(np.diff(li(mu, s))))) for s in (2, 3))
    return worst < 1e-12 and jump < 1e-2, dict(max_rel_err_vs_mpmath=worst, max_step_jump=jump)
if __name__ == '__main__': print(teeth())
