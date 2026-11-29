"""Numeric tools. Each tool = a fitter (the answer) + a tester (a second, independent way) + a tolerance. Code decides; no model is involved.
Standard library only, so the packaged program needs nothing else."""
import math

# Numerical settings the tuner may change (never the testers, never the tolerances).
SETTINGS = {"K1_n": 400, "E32_nmax": 60}
SHIPPED = dict(SETTINGS)     # the reference is always made with these

def _K1(z, n=None, T=12.0):
    n = n or SETTINGS['K1_n']
    """Modified Bessel K1 by its integral: K1(z) = int_0^inf exp(-z cosh t) cosh t dt (trapezoid)."""
    h = T / n; s = 0.5 * math.exp(-z)
    for k in range(1, n + 1):
        c = math.cosh(k * h); e = -z * c
        if e < -700: break
        s += math.exp(e) * c
    return s * h

_Z3, _Z2 = 1.2020569031595942, math.pi ** 2 / 6
def _sig(N): return sum(d ** -2.0 for d in range(1, N + 1) if N % d == 0)

def E32(x, y, nmax=None):
    nmax = nmax or SETTINGS['E32_nmax']
    """E(S,3/2), S = x + iy, by its Fourier series (the UFE's function)."""
    s = 2 * _Z3 * y ** 1.5 + 4 * _Z2 * y ** -0.5
    for N in range(1, nmax + 1):
        a = 2 * math.pi * N * y
        if a > 700: break
        s += 16 * math.pi * math.sqrt(y) * N * _sig(N) * _K1(a) * math.cos(2 * math.pi * N * x)
    return s

def _inv(x, y): d = x * x + y * y; return -x / d, y / d   # S -> -1/S

def _F(x, y, h=1e-4):
    l = lambda a, b: math.log(E32(a, b)); u = math.log(y)
    dx = (l(x + h, y) - l(x - h, y)) / (2 * h); du = (l(x, math.exp(u + h)) - l(x, math.exp(u - h))) / (2 * h)
    return 4 / 9 * (y * y * dx * dx + du * du)

TOOLS = {}
def tool(name, tol, sweep):
    def deco(pair): TOOLS[name] = {'fit': pair()[0], 'test': pair()[1], 'tol': tol, 'sweep': sweep}; return pair
    return deco

@tool('e32_invariance', 1e-9, lambda k: {'x': round(0.05 + 0.09 * (k % 10), 4), 'y': round(0.7 + 0.13 * (k % 17), 4)})
def _e32():   # fitter: the function; tester: the same function at the mirrored point (must agree exactly: the lattice's symmetry)
    return (lambda x, y: E32(x, y)), (lambda x, y: E32(*_inv(x, y)))

@tool('plateau_coefficient', 2e-3, lambda k: {'y': 12.0 + (k % 9)})
def _plateau():   # fitter: read the coefficient off the potential far out; tester: the closed form 16 zeta(2) / (3 zeta(3))
    c = lambda y: (1 - _F(0.0, y)) * y * y          # approaches the coefficient like 1/y^2, so two distances remove the leading error
    return (lambda y: (4 * c(2 * y) - c(y)) / 3), (lambda y: 16 * _Z2 / (3 * _Z3))

@tool('zero_at_knots', 1e-10, lambda k: {'knot': 'rho' if k % 2 else 'i'})
def _knots():     # fitter: the potential at the knot; tester: zero
    P = {'rho': (0.5, math.sqrt(3) / 2), 'i': (0.0, 1.0)}
    return (lambda knot: 1.0 + _F(*P[knot])), (lambda knot: 1.0)

@tool('koide', 1e-4, lambda k: {'me': 0.51099895, 'mmu': 105.6583755, 'mtau': 1776.93})
def _koide():     # fitter: Q from the three masses; tester: 2/3
    return (lambda me, mmu, mtau: (me + mmu + mtau) / (math.sqrt(me) + math.sqrt(mmu) + math.sqrt(mtau)) ** 2), (lambda me, mmu, mtau: 2 / 3)

def _lattice(x, y, R=120):
    """E(S,3/2) as a plain sum over single strings (m, n) inside radius R, plus the smooth tail beyond it."""
    tot = 0.0; R2 = R * R; nmax = int(R / y) + 1
    for n in range(-nmax, nmax + 1):
        ny2 = (n * y) ** 2
        if ny2 > R2: continue
        w = math.sqrt(R2 - ny2); lo = math.ceil(-w - n * x); hi = math.floor(w - n * x)
        for m in range(lo, hi + 1):
            q = (m + n * x) ** 2 + ny2
            if q > 0: tot += q ** -1.5
    return y ** 1.5 * (tot + 2 * math.pi / (y * R))      # tail: integral of r^-3 over the plane outside R, per unit cell area y

@tool('e32_single_strings', 2e-4, lambda k: {'x': [0.0, 0.5, 0.3, 0.15][k % 4], 'y': [1.0, 0.8660254037844386, 1.4, 2.2][k % 4]})
def _strings():   # fitter: the Fourier series; tester: the direct sum over single strings (D2378)
    return (lambda x, y: E32(x, y)), (lambda x, y: _lattice(x, y))

def _eta_abs(x, y, nmax=200):
    """|eta(S)| by its product: q^(1/24) prod (1 - q^n), q = exp(2 pi i S)."""
    import cmath
    q = cmath.exp(2j * math.pi * complex(x, y)); p = cmath.exp(2j * math.pi * complex(x, y) / 24)
    for n in range(1, nmax + 1):
        p *= (1 - q ** n)
    return abs(p)

def _L_closed(knot):
    """-ln(y |eta|^4) at the knots from the exact Gamma-function values of |eta|."""
    if knot == 'i':
        eta = math.gamma(0.25) / (2 * math.pi ** 0.75); y = 1.0
    else:
        eta = 3 ** 0.125 * math.gamma(1 / 3) ** 1.5 / (2 * math.pi); y = math.sqrt(3) / 2
    return -math.log(y * eta ** 4)

@tool('threshold_weight', 1e-10, lambda k: {'knot': 'i' if k % 2 else 'rho'})
def _thr():       # fitter: the q-product for eta; tester: the closed Gamma-function values (term 11's weights E_i, E_rho)
    P = {'rho': (0.5, math.sqrt(3) / 2), 'i': (0.0, 1.0)}
    return (lambda knot: -math.log(P[knot][1] * _eta_abs(*P[knot]) ** 4)), (lambda knot: _L_closed(knot))

@tool('laplace_eigenvalue', 2e-5, lambda k: {'x': round(0.07 + 0.11 * (k % 8), 3), 'y': round(0.9 + 0.17 * (k % 11), 3)})
def _lap():       # fitter: y^2 (E_xx + E_yy) / E by finite differences; tester: 3/4 exactly (s(s-1) at s = 3/2)
    def f(x, y, h=1e-3):
        e = E32(x, y)
        return y * y * (E32(x + h, y) + E32(x - h, y) + E32(x, y + h) + E32(x, y - h) - 4 * e) / (h * h) / e
    return f, (lambda x, y: 0.75)

@tool('knot_is_critical', 1e-7, lambda k: {'knot': 'rho' if k % 2 else 'i'})
def _crit():      # fitter: 1 + |grad ln E| at the knot; tester: 1 (the gradient vanishes there by the lattice's symmetry)
    P = {'rho': (0.5, math.sqrt(3) / 2), 'i': (0.0, 1.0)}
    def f(knot, h=1e-5):
        x, y = P[knot]; l = lambda a, b: math.log(E32(a, b))
        gx = (l(x + h, y) - l(x - h, y)) / (2 * h); gy = (l(x, y + h) - l(x, y - h)) / (2 * h)
        return 1.0 + y * math.hypot(gx, gy)
    return f, (lambda knot: 1.0)

def run(name, args):
    """Returns (fit, test, verdict). PASS = fitter and tester agree within tolerance; VOID = they disagree (nothing may build on it)."""
    t = TOOLS[name]; f = float(t['fit'](**args)); c = float(t['test'](**args))
    ok = math.isfinite(f) and math.isfinite(c) and abs(f - c) <= t['tol'] * max(1.0, abs(c))
    return f, c, 'PASS' if ok else 'VOID'


# ---- the earlier Field Engine's UFE pack (tools/field_engine/ufe_pack.py), reused as-is: fitter + an independent tester per relation,
# each with its status, the model it belongs to, and what it must NOT be read as. The tester there is a yes/no check, so a failed
# check returns NaN here and the run is VOID.
import random as _random
from . import ufe_pack as _up
META = {}
def _adopt(name, fit, chk, tol, sampler):
    def f(**a): return float(fit(a))
    def t(**a):
        v = float(fit(a)); return v if chk(a, v) else float('nan')
    TOOLS[name] = {'fit': f, 'test': t, 'tol': tol, 'sweep': lambda k: sampler(_random.Random(1000 + k), k % 3)}
for _n, (_sec, _q, _fit, _chk, _tol, _smp) in _up.TOOLS.items():
    if _up.META.get(_n, {}).get('status') in ('DERIVED', 'CONDITIONAL'):
        _adopt(_n, _fit, _chk, _tol, _smp); META[_n] = _up.META[_n]
