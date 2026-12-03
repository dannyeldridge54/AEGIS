"""C406 E1 period engine. Periods of x^K e^{-W} over the Varolin cycle basis phi^i v of a Fermat (x^d) or 2-chain (x^a y + y^b) block:
    P_K(phi^i v) = lam_K^i f(K) I(K),  lam_K = e[sum (K+1).phi],  I = orthant integral (Gamma functions, y regulated by y^EPS),
    f(K) = 1 - e[(A+1)/a - (B+1) - EPS]   (chain; derived C406: regular monomials need 1 - e[(A+1)/a]; the invariant monomial x^(a-1),
                                           which sits on the Gamma pole, needs the same rule's limit, i.e. an extra factor b - found on 2 chains, teeth on more)
    f(K) = 1 - e[(K+1)/d]                (Fermat)
Validation (teeth): twisted Riemann bilinear relation  P S^{-T} (P^*)^T = -(2 pi)^2/|G| * Res,  P^*_K = P_K e[-deg(K)/2],
Res = Grothendieck residue pairing (normal form modulo the Jacobian ideal, normalised by res(Hess) = mu).
Basis: x^A y^B, A <= a-2, B <= b-1, plus x^(a-1) (all orthant integrals finite except that one, which is regulated)."""
import os, sys, functools
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from mpmath import mp, mpf, gamma, exp, pi
from lattice import Block
mp.dps = 90; EPS = mpf('1e-45')
def e(x): return exp(2j * pi * x)

class PBlock:
    def __init__(self, exps):
        self.exps = exps
        if len(exps) == 1:
            d = exps[0]; self.q = (Fr(1, d),); self.basis = [(k,) for k in range(d - 1)]
        else:
            a, b = exps; self.q = (Fr(b - 1, a * b), Fr(1, b)); self.basis = [(A, B) for A in range(a - 1) for B in range(b)] + [(a - 1, 0)]
        self.blk = Block(exps, self.q); self.blk.set_phi(self.blk.phi_varolin()); self.mu = self.blk.mu
        assert len(self.basis) == self.mu
        self.x = sp.symbols('x1:%d' % (len(exps) + 1))
        x = self.x; self.W = x[0] ** exps[0] if len(exps) == 1 else x[0] ** exps[0] * x[1] + x[1] ** exps[1]
        self.G = sp.groebner([sp.diff(self.W, v) for v in x], *x, order='grevlex')
        H = sp.Matrix([[sp.diff(self.W, u, v) for v in x] for u in x]).det()
        nf = sp.Poly(self.G.reduce(sp.expand(H))[1], *x); assert len(nf.terms()) == 1, nf
        self.socle, c = nf.terms()[0]; self.hcoef = sp.Rational(c)
    @functools.lru_cache(None)
    def res(self, K):
        """Grothendieck residue of x^K, normalised so res(Hess) = mu"""
        m = sp.Mul(*[v ** k for v, k in zip(self.x, K)]); nf = sp.Poly(self.G.reduce(m)[1], *self.x)
        c = dict(nf.terms()).get(self.socle, 0)
        return sp.Rational(c) * self.mu / self.hcoef
    def lam(self, K): return e(sum(Fr(k + 1) * g for k, g in zip(K, self.blk.phi)) % 1)
    def f(self, K):
        if len(self.exps) == 1: return 1 - e(Fr(K[0] + 1, self.exps[0]))
        a, b = self.exps; return 1 - e(mpf(K[0] + 1) / a - (K[1] + 1) - EPS)
    def I(self, K):
        if len(self.exps) == 1: return gamma(mpf(K[0] + 1) / self.exps[0]) / self.exps[0]
        a, b = self.exps; A, B = K
        return gamma(mpf(A + 1) / a) / a * gamma((mpf(B + 1) + EPS - mpf(A + 1) / a) / b) / b
    def deg(self, K): return sum(Fr(k + 1) * q for k, q in zip(K, self.q))
    def P(self):
        return np.array([[self.lam(K) ** i * self.f(K) * self.I(K) for i in range(self.mu)] for K in self.basis], dtype=object)

def bilinear_teeth(exps):
    pb = PBlock(exps); P = pb.P(); mu = pb.mu
    Pd = np.array([[P[r, i] * e(-pb.deg(K) / 2) for i in range(mu)] for r, K in enumerate(pb.basis)], dtype=object)
    S = sp.Matrix(pb.blk.S.tolist()); M = np.array(S.inv().T.tolist(), dtype=object)
    A = P.dot(M).dot(Pd.T)
    Res = [[(lambda r: mpf(r.p) / r.q)(pb.res(tuple(u + v for u, v in zip(K, K2)))) for K2 in pb.basis] for K in pb.basis]
    i0, j0 = max(((i, j) for i in range(mu) for j in range(mu)), key=lambda t: abs(Res[t[0]][t[1]]))
    c = A[i0, j0] / Res[i0][j0]
    dev = max(abs(A[i, j] - c * Res[i][j]) for i in range(mu) for j in range(mu)) / abs(c)
    return dict(exps=exps, mu=mu, const=complex(c), max_dev=float(dev), PASS=bool(dev < 1e-20))

if __name__ == '__main__':
    for ex in [tuple(map(int, s.split(','))) for s in sys.argv[1:]] or [(5,), (7,), (2, 3), (3, 4), (2, 5), (3, 5), (5, 2), (4, 15)]:
        print(bilinear_teeth(ex), flush=True)

# ---- C407: arbitrary monomials by exact Jacobian reduction to the validated basis (integration by parts, d(g e^{-W}) exact)
def _vec(self, K):
    """period vector over the mu cycles of x^K e^{-W} for any K >= 0 (mpc list)"""
    K = tuple(K)
    if not hasattr(self, '_vc'): self._vc = {}
    if K in self._vc: return self._vc[K]
    mu = self.mu
    if K in self.basis:
        lam, f, I = self.lam(K), self.f(K), self.I(K); v = [lam ** i * f * I for i in range(mu)]
    elif len(self.exps) == 1:
        d = self.exps[0]; k = K[0]                                   # k >= d-1: int x^k = (k-d+1)/d int x^(k-d)
        c = Fr(k - d + 1, d); v = [0] * mu if c == 0 else [mpf(c.numerator) / c.denominator * x for x in _vec(self, (k - d,))]
    else:
        a, b = self.exps; A, B = K
        if A >= a - 1 and B >= 1:
            c = Fr(A - a + 1, a); v = [0] * mu if c == 0 else [mpf(c.numerator) / c.denominator * x for x in _vec(self, (A - a, B - 1))]
        elif A >= a and B == 0:
            v = [-b * x for x in _vec(self, (A - a, b - 1))]
        elif A <= a - 2 and B >= b:
            c = Fr(B - b + 1, b) - Fr(A + 1, a * b); v = [mpf(c.numerator) / c.denominator * x for x in _vec(self, (A, B - b))]
        else: raise ValueError(K)
    self._vc[K] = v; return v
PBlock.vec = _vec

def ibp_teeth(exps, n=10):
    """the reduced periods must satisfy every integration-by-parts identity (also ones not used in the reduction)"""
    pb = PBlock(exps); worst = mpf(0)
    def V(K): return pb.vec(K) if min(K) >= 0 else [0] * pb.mu
    def chk(l, r):
        nonlocal worst
        for x, y in zip(l, r):
            s = max(abs(x), abs(y))
            if s > 0: worst = max(worst, abs(x - y) / s)
    if len(exps) == 1:
        d = exps[0]
        for k in range(3 * d): chk([d * x for x in V((k + d - 1,))], [k * x for x in V((k - 1,))])
        return float(worst)
    a, b = exps
    for A in range(n):
        for B in range(n):
            chk([a * x for x in V((A + a - 1, B + 1))], [A * x for x in V((A - 1, B))])
            chk([x + b * y for x, y in zip(V((A + a, B)), V((A, B + b - 1)))], [B * x for x in V((A, B - 1))])
    return float(worst)

# ---- C415: precision guard. Other modules (the live board sets mp.dps = 25) change mpmath's global precision; the regulator EPS = 1e-45 needs
# 90 digits, so every entry point runs inside workdps(90) regardless of what ran before.
import functools as _ft
def _hold90(fn):
    @_ft.wraps(fn)
    def w(*a, **k):
        with mp.workdps(90): return fn(*a, **k)
    return w
for _n in ('lam', 'f', 'I', 'P', 'vec', 'res'):
    _orig = getattr(PBlock, _n)
    if _n == 'res' and hasattr(_orig, '__wrapped__'): continue
    setattr(PBlock, _n, _hold90(_orig))
bilinear_teeth = _hold90(bilinear_teeth); ibp_teeth = _hold90(ibp_teeth)
