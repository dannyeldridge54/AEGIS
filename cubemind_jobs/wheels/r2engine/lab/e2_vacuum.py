"""C407 E2 vacuum solver on the lead a723:x2 (P1 = y1^4 y2 + y2^15 + y3^2 y4 + y4^5 + y5^10, O7 y3 -> -y3).
Symmetric-sector method: fluxes in Lsym (G_SL-invariant, sigma-odd; rank 10), moduli = G_SL- and sigma-invariant deformations x^K (deg 1);
non-invariant F-terms vanish by symmetry. Omega(t) = sum_n prod (-t_m)^n_m / n_m! * x^{K(n)} periods (E1 engine, homogeneity: no Gamma factors).
W = c_G Qs z(t), e^{-K_cs} = i z Qs zbar (sign fixed by teeth), K_tau = -log(-i (tau - taubar)). SUSY: G = F - tau H in H^{2,1} + H^{0,3}."""
import os, sys, itertools, math, json, time, pickle
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
from fractions import Fraction as Fr
import numpy as np, sympy as sp, flint
from lattice import Block, int_kernel
from periods import PBlock, e as E_
from r2sys.checkpoint import stage
import p1_lattice
from mpmath import mpf
EXPS = [(4, 15), (2, 5), (10,)]; NVAR = [2, 2, 1]; SIGVAR = 2          # variable index (0..4) flipped by the O7: y3

def blocks(): return [PBlock(e) for e in EXPS]

def sym_lattice():
    def compute():
        L = p1_lattice.get(); F, Q = L['F'], L['Q']; r = F.shape[0]
        bl = [Block(e, q) for e, q in p1_lattice.SPEC]
        for b in bl: b.set_phi(b.phi_varolin())
        mus = [b.mu for b in bl]
        def apply_right(M, mats):
            T = M.reshape([M.shape[0]] + mus)
            for ax, A in enumerate(mats): T = np.moveaxis(np.tensordot(T, A, axes=([1 + ax], [0])), -1, 1 + ax)
            return T.reshape(M.shape[0], -1)
        Ff = np.array(F, dtype=float); piv, cur = [], np.zeros((r, 0))
        for j in range(F.shape[1]):
            t = np.hstack([cur, Ff[:, j:j + 1]])
            if np.linalg.matrix_rank(t) > cur.shape[1]: cur = t; piv.append(j)
            if len(piv) == r: break
        Fs_inv = flint.fmpq_mat(flint.fmpz_mat([[int(F[i, j]) for j in piv] for i in range(r)])).inv()
        to_sp = lambda M: sp.Matrix([[sp.Rational(int(M[i, j].p), int(M[i, j].q)) for j in range(M.ncols())] for i in range(M.nrows())])
        def R_of(qv):
            FA = apply_right(F, [b.act(q) for b, q in zip(bl, qv)]); return to_sp(flint.fmpq_mat(flint.fmpz_mat([[int(FA[i, j]) for j in piv] for i in range(r)])) * Fs_inv)
        def elem(ks): return [tuple((k * x) % 1 for x in b.g) for k, b in zip(ks, bl)]
        def sumq(ks): return sum(sum(q) for q in elem(ks)) % 1
        orders = [b.order for b in bl]
        gsl = [ks for ks in itertools.product(*[range(o) for o in orders]) if sumq(ks) == 0]
        gens, span = [], {tuple(0 for _ in bl)}
        for ks in gsl:
            if ks in span: continue
            gens.append(ks); fr = list(span)
            while fr:
                nx = []
                for a in fr:
                    for c in gens:
                        t_ = tuple((x + y) % o for x, y, o in zip(a, c, orders))
                        if t_ not in span: span.add(t_); nx.append(t_)
                fr = nx
            if len(span) == len(gsl): break
        sig = next(ks for ks in itertools.product(*[range(o) for o in orders]) if elem(ks) == [(Fr(0), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(0),)])
        rows = [(R_of(elem(ks)) - sp.eye(r)).T for ks in gens] + [(R_of(elem(sig)) + sp.eye(r)).T]
        Ms = sp.Matrix.vstack(*rows); den = sp.ilcm(*[x.q for x in Ms if x != 0])
        Ls = int_kernel(np.array((Ms * den).tolist(), dtype=object))
        Qm = sp.Matrix(Q.tolist()) / 30; Lsm = sp.Matrix(Ls.tolist()); Qs = Lsm * Qm * Lsm.T
        return dict(Ls=Ls, Qs=[[str(x) for x in row] for row in Qs.tolist()], gsl=[elem(k) for k in gsl], sig=elem(sig))
    import lattice as _l; compute.deps = (_l, p1_lattice)
    return stage('P1_symsector', dict(v=2), compute)

def deformations(S):
    """deg-1 monomials x^K (K in the product of block bases) invariant under G_SL and the O7 (y3 exponent even)"""
    bl = blocks(); out = []
    qs = [q for b in bl for q in b.q]
    for Ks in itertools.product(*[b.basis for b in bl]):
        K = [k for blk in Ks for k in blk]
        if sum(Fr(k) * q for k, q in zip(K, qs)) != 1 or K[SIGVAR] % 2: continue
        if all(sum(Fr(k) * g for k, g in zip(K, [x for blk in el for x in blk])) % 1 == 0 for el in S['gsl']): out.append(tuple(K))
    return out

def split(K):
    o, i = [], 0
    for n in NVAR: o.append(tuple(K[i:i + n])); i += n
    return o

class Periods:
    def __init__(self, order=10):
        self.S = sym_lattice(); self.bl = blocks(); self.defs = deformations(self.S); self.order = order
        L = p1_lattice.get(); F = L['F']; Ls = np.array(self.S['Ls'], dtype=object); LF = Ls.dot(F)     # 10 x 2484 integer
        self.LF = np.array(LF, dtype=float); r = LF.shape[0]
        piv, cur = [], np.zeros((r, 0))
        for j in range(LF.shape[1]):
            t = np.hstack([cur, self.LF[:, j:j + 1]])
            if np.linalg.matrix_rank(t) > cur.shape[1]: cur = t; piv.append(j)
            if len(piv) == r: break
        self.piv = piv; self.Minv = np.linalg.inv(self.LF[:, piv])
        self.Qs = np.array([[float(sp.Rational(x)) for x in row] for row in self.S['Qs']])
        self._cache = {}
        nm = len(self.defs)
        self.multi = [n for tot in range(order + 1) for n in itertools.product(range(tot + 1), repeat=nm) if sum(n) == tot]
        self.Z, self.res = self._series()
    def block_vec(self, bi, K):
        key = (bi, K)
        if key not in self._cache:
            self._cache[key] = np.array([complex(x) for x in self.bl[bi].vec(K)])
        return self._cache[key]
    def Pi_term(self, K):
        v = None
        for bi, Kb in enumerate(split(K)):
            p = self.block_vec(bi, Kb); v = p if v is None else np.kron(v, p)
        return v
    def _series(self):
        def compute():
            Z, worst = [], 0.0
            for n in self.multi:
                K = tuple(sum(nm * Km[i] for nm, Km in zip(n, self.defs)) for i in range(5))
                c = np.prod([(-1) ** a / math.factorial(a) for a in n]); Pi = self.Pi_term(K) * c
                z = Pi[self.piv] @ self.Minv
                worst = max(worst, float(np.linalg.norm(z @ self.LF - Pi) / max(np.linalg.norm(Pi), 1e-300)))
                Z.append(z)
            return dict(Z=np.array(Z), worst=worst)
        import periods as _p; compute.deps = (_p,)
        r = stage('P1_period_series', dict(order=self.order, defs=self.defs), compute)
        return r['Z'], r['worst']
    def z(self, t, d=None):
        """z(t) and dz/dt_m (array m x 10), vectorised over the series terms"""
        if not hasattr(self, 'Narr'): self.Narr = np.array(self.multi, dtype=int)
        t = np.asarray(t, dtype=complex); N = self.Narr
        pw = np.ones((len(N), len(t)), dtype=complex)
        for m in range(len(t)): pw[:, m] = t[m] ** N[:, m]
        z = np.prod(pw, axis=1) @ self.Z
        if d is None: return z
        dz = []
        for m in range(len(t)):
            pm = pw.copy(); nm = N[:, m]
            pm[:, m] = np.where(nm > 0, nm * t[m] ** np.maximum(nm - 1, 0), 0)
            dz.append(np.prod(pm, axis=1) @ self.Z)
        return z, np.array(dz)

def teeth(P, ntest=6, seed=7, radius=0.05):
    """CY-level teeth on the series (Omega wedge Omega vanishes identically for an antisymmetric form, so it is NOT a test):
    Griffiths transversality <d_i Omega, Omega> = 0 and <d_i d_j Omega, Omega> = 0 (relative to |.||.||Q|), Hodge sign of i<Omega, Omegabar>,
    span residual (Omega(t) inside the symmetric sector)."""
    rng = np.random.default_rng(seed); Qs = P.Qs; nQ = np.linalg.norm(Qs, 2); out = dict(span_residual=P.res, order=P.order)
    t1, t2, hs = 0.0, 0.0, []; h = 1e-4
    for _ in range(ntest):
        t = (rng.normal(size=len(P.defs)) + 1j * rng.normal(size=len(P.defs))) * radius
        z, dz = P.z(t, d=True)
        t1 = max(t1, max(abs(d @ Qs @ z) / (np.linalg.norm(d) * np.linalg.norm(z) * nQ) for d in dz))
        for m in range(len(P.defs)):
            e_ = np.zeros(len(P.defs)); e_[m] = h
            d2 = (P.z(t + e_, d=True)[1] - P.z(t - e_, d=True)[1]) / (2 * h)       # d_m d_j z
            t2 = max(t2, max(abs(d @ Qs @ z) / (np.linalg.norm(d) * np.linalg.norm(z) * nQ) for d in d2))
        hs.append(complex(1j * z @ Qs @ z.conj()))
    out.update(transversality_1=float(t1), transversality_2=float(t2), hodge=[round(x.real, 6) for x in hs], hodge_imag=max(abs(x.imag) for x in hs))
    out['PASS'] = bool(P.res < 1e-12 and t1 < 1e-9 and t2 < 1e-7 and out['hodge_imag'] < 1e-9 * min(abs(x.real) for x in hs) and (all(x.real > 0 for x in hs) or all(x.real < 0 for x in hs)))
    return out

# ---------------- solver (C407) ----------------
class Vacuum:
    def __init__(self, P, P_lo=None):
        self.P, self.P_lo = P, P_lo; self.Q = P.Qs; self.m = len(P.defs)
    def frame(self, t):
        z, dz = self.P.z(t, d=True); Q = self.Q
        eK = (1j * z @ Q @ z.conj()).real; Km = np.array([-(1j * d @ Q @ z.conj()) / (1j * z @ Q @ z.conj()) for d in dz])
        Dz = dz + Km[:, None] * z[None, :]
        return z, Dz, eK, Km
    def star(self, t):
        """Hodge star on real 10-vectors (rows): eigen-decomposition over Omega (-i), D_m Omega (+i) and conjugates"""
        z, Dz, _, _ = self.frame(t)
        V = np.vstack([z, Dz, z.conj(), Dz.conj()]); s = np.array([-1j] + [1j] * self.m + [1j] + [-1j] * self.m)
        S = np.linalg.solve(V, np.diag(s) @ V)             # row c -> c S  (c = alpha V, *c = alpha s V)
        return S.real if np.abs(S.imag).max() < 1e-8 * np.abs(S).max() else S
    def hodge_norm_form(self, t):
        S = self.star(t); M = self.Q @ S.T if False else S @ self.Q.T      # ||c||^2 = c Q (c S)^T = c Q S^T c^T
        M = self.Q @ S.T; return (M + M.T) / 2
    def eqs(self, x, F, H):
        t = x[:self.m] + 1j * x[self.m:2 * self.m]; tau = x[-2] + 1j * x[-1]
        z, Dz, _, _ = self.frame(t); G = F - tau * H; Gb = F - np.conj(tau) * H
        r = [Gb @ self.Q @ z] + [G @ self.Q @ d for d in Dz]
        nz = np.linalg.norm(z)
        return np.concatenate([np.real(r), np.imag(r)]) / (nz * (np.linalg.norm(F) + np.linalg.norm(H)))
    def solve(self, F, H, t0, tau0, tmax=0.3, gs=(0.08, 0.2)):
        """bounded solve inside the validated series region |Re t|,|Im t| <= tmax and Im tau in 1/gs"""
        from scipy.optimize import least_squares
        x0 = np.concatenate([np.real(t0), np.imag(t0), [tau0.real, tau0.imag]])
        lo = np.concatenate([np.full(2 * self.m, -tmax), [-1.0, 1 / gs[1]]]); hi = np.concatenate([np.full(2 * self.m, tmax), [2.0, 1 / gs[0]]])
        x0 = np.clip(x0, lo + 1e-9, hi - 1e-9)
        r = least_squares(self.eqs, x0, args=(F, H), bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=300)
        x = r.x; t = x[:self.m] + 1j * x[self.m:2 * self.m]; tau = x[-2] + 1j * x[-1]
        res = float(np.abs(self.eqs(x, F, H)).max())
        return dict(ok=bool(res < 1e-11), resid=res, t=t, tau=tau)

    def describe(self, F, H, sol):
        t, tau = sol['t'], sol['tau']; z, Dz, eK, _ = self.frame(t)
        W = (F - tau * H) @ self.Q @ z
        W0 = abs(W) / np.sqrt(eK * 2 * tau.imag)                       # |W| e^{K/2} with K_tau = -log(2 Im tau), K_cs = -log(eK)
        N = float(F @ self.Q @ H)
        trunc = None
        if self.P_lo is not None:
            zl = self.P_lo.z(t); trunc = float(np.linalg.norm(zl - z) / np.linalg.norm(z))
        return dict(tau=[tau.real, tau.imag], g_s=1 / tau.imag if tau.imag > 0 else None, t=[[x.real, x.imag] for x in t], t_abs=float(np.abs(t).max()),
                    N=N, W0=float(W0), resid=sol['resid'], trunc=trunc)

def short_vectors(M, bound):
    """all nonzero integer x with x M x <= bound (M positive definite), Fincke-Pohst on the Cholesky factor; one of each +-x pair"""
    n = M.shape[0]; R = np.linalg.cholesky(M).T            # M = R^T R, R upper
    out = []; x = np.zeros(n)
    def rec(i, rem):
        # sum_{j>=i} (R x)_j^2 <= rem ; coordinate i given x_{i+1..}
        c = -sum(R[i, j] * x[j] for j in range(i + 1, n)) / R[i, i]; w = math.sqrt(max(rem, 0)) / abs(R[i, i])
        for v in range(math.ceil(c - w - 1e-12), math.floor(c + w + 1e-12) + 1):
            x[i] = v; r_ = rem - (R[i, i] * (v - c)) ** 2
            if r_ < -1e-9: continue
            if i == 0:
                if np.any(x): out.append(x.copy())
            else: rec(i - 1, r_)
        x[i] = 0
    rec(n - 1, bound)
    keep, seen = [], set()
    for v in out:
        k = tuple(v.astype(int)); mk = tuple(-a for a in k)
        if mk in seen: continue
        seen.add(k); keep.append(v)
    return keep

def gather(targets, Nmax=128, order=24):
    """aim: every short H at every target, ISD F rounded; unique (F, H) pairs (mod overall sign) with their best seed"""
    P = Periods(order=order); V = Vacuum(P); cand = {}
    for t0, tau0 in targets:
        t0 = np.array(t0, dtype=complex); tau0 = complex(*tau0); a, b = tau0.real, tau0.imag
        M = V.hodge_norm_form(t0); S = V.star(t0)
        for H in short_vectors(M, Nmax / b * 1.3):
            F = np.round(a * H - b * (H @ S)); N = F @ V.Q @ H
            if not (0 < N <= Nmax * 1.5): continue
            miss = float(np.linalg.norm(F - (a * H - b * (H @ S))))
            k = tuple(F.astype(int)) + tuple(H.astype(int)); km = tuple(-x for x in k)
            if km in cand: k = km
            if k not in cand or miss < cand[k][2]: cand[k] = (t0, tau0, miss)
    return cand

def press_pair(args):
    k, t0, tau0, order, order_lo = args
    P = Periods(order=order); Pl = Periods(order=order_lo); V = Vacuum(P, Pl)
    F, H = np.array(k[:10], float), np.array(k[10:], float)
    s = V.solve(F, H, t0, tau0, tmax=3.0, gs=(0.05, 0.5))
    if not s['ok']: return None
    d = V.describe(F, H, s); d.update(F=list(k[:10]), H=list(k[10:])); return d

_PC = {}
def periods_cached(order):
    if order not in _PC: _PC[order] = Periods(order=order)
    return _PC[order]

def screen_pair(args):
    """cheap screen: order-12 series, unbounded LM-type solve (0.1 s); keep solutions with g_s 0.08-0.2, |t| < 0.95, residual < 1e-12"""
    k, t0, tau0 = args
    P = periods_cached(12); V = Vacuum(P)
    F, H = np.array(k[:10], float), np.array(k[10:], float)
    from scipy.optimize import least_squares
    m = V.m; x0 = np.concatenate([np.real(t0), np.imag(t0), [tau0.real, tau0.imag]])
    try: r = least_squares(V.eqs, x0, args=(F, H), max_nfev=200, xtol=1e-14, ftol=1e-15, gtol=1e-15)
    except Exception: return None
    res = float(np.abs(r.fun).max()); x = r.x; t = x[:m] + 1j * x[m:2 * m]; tau = complex(x[-2], x[-1])
    if res > 1e-12 or tau.imag <= 0 or not (0.08 <= 1 / tau.imag <= 0.2) or np.abs(t).max() > 0.95: return None
    return (k, t, tau, res)

def press_hit(args):
    """press a screened hit on the order-36 series; truncation vs order 30 at the solution"""
    k, t0, tau0, _ = args
    P = periods_cached(36); Pl = periods_cached(30); V = Vacuum(P, Pl)
    F, H = np.array(k[:10], float), np.array(k[10:], float)
    from scipy.optimize import least_squares
    m = V.m; x0 = np.concatenate([np.real(t0), np.imag(t0), [tau0.real, tau0.imag]])
    r = least_squares(V.eqs, x0, args=(F, H), max_nfev=400, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    x = r.x; s = dict(ok=True, resid=float(np.abs(r.fun).max()), t=x[:m] + 1j * x[m:2 * m], tau=complex(x[-2], x[-1]))
    d = V.describe(F, H, s); d.update(F=list(k[:10]), H=list(k[10:])); return d

# ---------------- C410: non-invariant moduli (0.2b) ----------------
def all_deformations(S):
    """every deg-1 monomial x^K in the product of block bases that keeps the O7 (y3 exponent even): polynomial (untwisted) complex-structure moduli"""
    bl = blocks(); qs = [q for b in bl for q in b.q]; out = []
    for Ks in itertools.product(*[b.basis for b in bl]):
        K = [k for blk in Ks for k in blk]
        if sum(Fr(k) * q for k, q in zip(K, qs)) == 1 and K[SIGVAR] % 2 == 0: out.append(tuple(K))
    return out

def char_key(K, S):
    return tuple(sum(Fr(k) * g for k, g in zip(K, [x for blk in el for x in blk])) % 1 for el in S['gsl'])

def offsector_mass(sol, order=24):
    """holomorphic mass matrix D_a D_b W for the non-invariant moduli at a symmetric-sector vacuum: only conjugate-character pairs couple.
    d_a d_b Omega = sum_n coef_n x^{K(n) + K_a + K_b} (second-order term of exp(-sum s x^K)), projected to the symmetric sector."""
    P = periods_cached(order); V = Vacuum(P); S = P.S
    inv = set(P.defs); allD = all_deformations(S); non = [K for K in allD if K not in inv]
    t = np.array([complex(*x) for x in sol['t']]); tau = complex(*sol['tau'])
    F, H = np.array(sol['F'], float), np.array(sol['H'], float); G = F - tau * H
    z, Dz, eK, Km = V.frame(t)
    mono = np.array([np.prod(t ** np.array(n)) for n in P.multi])
    coefs = [np.prod([(-1) ** a / math.factorial(a) for a in n]) for n in P.multi]
    Kn = [tuple(sum(nm * Km_[i] for nm, Km_ in zip(n, P.defs)) for i in range(5)) for n in P.multi]
    zero = tuple(0 for _ in S['gsl']); n = len(non); Mh = np.zeros((n, n), complex); Kab = np.zeros((n, n), complex)
    keys = [char_key(K, S) for K in non]
    for i in range(n):
        for j in range(i, n):
            if tuple((a + b) % 1 for a, b in zip(keys[i], keys[j])) != zero: continue
            zab = np.zeros(10, complex)
            for c, m_, K0 in zip(coefs, mono, Kn):
                if m_ == 0: continue
                Kt = tuple(a + b + c_ for a, b, c_ in zip(K0, non[i], non[j]))
                Pi = P.Pi_term(Kt) * c
                zab += m_ * (Pi[P.piv] @ P.Minv)
            Mh[i, j] = Mh[j, i] = G @ V.Q @ zab
            Kab[i, j] = Kab[j, i] = -(1j * zab @ V.Q @ z.conj()) / (1j * z @ V.Q @ z.conj())
    W = G @ V.Q @ z; DD = Mh + Kab * W                         # D_a D_b W at W_a = K_a = 0 (symmetry)
    sv = np.linalg.svd(DD, compute_uv=False)
    return dict(n_polynomial_moduli=len(allD), n_invariant=len(inv), n_noninvariant=n, takagi=sorted(sv.tolist()),
                min_over_max=float(sv.min() / sv.max()) if n else None, all_massive=bool(n and sv.min() > 1e-6 * sv.max()))

# ---------------- C411 search upgrades (2501.03984 linear prefilter + exhaustive resampling; SL(2,Z) canonical fluxes) ----------------
def canon_sl2z(F, H):
    """tau -> tau + n maps (F, H) -> (F + n H, H): canonical representative = smallest |F + n H| (ties: lexicographic), then overall sign"""
    F, H = np.asarray(F, float), np.asarray(H, float)
    hh = H @ H
    n0 = -round(float(F @ H / hh)) if hh else 0
    best = min((tuple((F + n * H).astype(int)) for n in (n0 - 1, n0, n0 + 1)), key=lambda f: (sum(x * x for x in f), f))
    k = best + tuple(H.astype(int)); km = tuple(-x for x in k)
    return min(k, km)

def linear_predict(V, F, H, t0, tau0, h=1e-6):
    """one Newton step from the seed (finite-difference Jacobian, 11 evaluations): predicted (t, tau) and the residual at the seed"""
    m = V.m; x0 = np.concatenate([np.real(t0), np.imag(t0), [tau0.real, tau0.imag]])
    r0 = V.eqs(x0, F, H); J = np.array([(V.eqs(x0 + e, F, H) - r0) / h for e in np.eye(len(x0)) * h]).T
    dx = np.linalg.lstsq(J, -r0, rcond=None)[0]; x = x0 + dx
    return x[:m] + 1j * x[m:2 * m], complex(x[-2], x[-1]), float(np.abs(r0).max())

def prefilter_pair(args):
    """drop a candidate whose predicted vacuum is far outside the window (generous margins: |t| < 1.3, g_s 0.05-0.3)"""
    k, t0, tau0 = args
    V = Vacuum(periods_cached(12)); F, H = np.array(k[:10], float), np.array(k[10:], float)
    t, tau, r0 = linear_predict(V, F, H, np.asarray(t0, complex), complex(tau0))
    if tau.imag <= 0: return None
    gs = 1 / tau.imag
    return (k, t0, tau0) if (np.abs(t).max() < 1.3 and 0.05 <= gs <= 0.3) else None

def _n_targets(n):
    if n: return n
    try:
        import fleet; return fleet.budget()['targets_per_round']      # C424: breadth from the RAM budget
    except Exception: return 30

def new_targets(seed, n=None):
    n = _n_targets(n)
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        rad = rng.uniform(0, 0.9); t0 = rng.normal(size=4) + 1j * rng.normal(size=4); t0 = t0 / np.abs(t0).max() * rad
        out.append((t0, (rng.uniform(0, 1), 1 / rng.uniform(0.10, 0.15))))
    return out

# ---------------- C412 tandem layer: one series (slices for lower orders), one vectorised Newton for prefilter / screen / press ----------------
class Series:
    """the order-36 series loaded once; lower orders are slices of the same arrays (no separate builds)"""
    def __init__(self, order=36):
        P = periods_cached(order); self.P = P; self.Q = P.Qs; self.m = len(P.defs)
        self.N = np.array(P.multi, dtype=int); self.tot = self.N.sum(1); self.Z = P.Z; self._sl = {}
    def sl(self, k):
        if k not in self._sl:
            idx = np.nonzero(self.tot <= k)[0]; self._sl[k] = (self.N[idx], self.Z[idx])
        return self._sl[k]
    def zb(self, T, k, d=True):
        """batched z (B x 10) and dz (B x m x 10) at points T (B x m), order-k slice; powers from tables t^n (n <= k), gathered by index"""
        N, Z = self.sl(k); B, m = T.shape
        pt = T[:, :, None] ** np.arange(k + 1)[None, None, :]                       # B x m x (k+1)
        g = [pt[:, a, N[:, a]] for a in range(m)]                                   # each B x terms
        mono = g[0].copy()
        for a in range(1, m): mono *= g[a]
        z = mono @ Z
        if not d: return z, None
        dpt = np.zeros_like(pt); dpt[:, :, 1:] = np.arange(1, k + 1)[None, None, :] * pt[:, :, :-1]
        dz = np.empty((B, m, Z.shape[1]), complex)
        for a in range(m):
            prod = dpt[:, a, N[:, a]]
            for c in range(m):
                if c != a: prod = prod * g[c]
            dz[:, a, :] = prod @ Z
        return z, dz

    def resid(self, X, FH, k):
        """batched real residuals (B x 2(m+1)), normalised as Vacuum.eqs"""
        m = self.m; T = X[:, :m] + 1j * X[:, m:2 * m]; tau = X[:, -2] + 1j * X[:, -1]
        F, H = FH[:, :10], FH[:, 10:]; z, dz = self.zb(T, k); Q = self.Q
        Qzc = np.einsum('ij,bj->bi', Q, z.conj()); nrm = 1j * np.einsum('bi,bi->b', z, Qzc)
        Km = -(1j * np.einsum('bai,bi->ba', dz, Qzc)) / nrm[:, None]
        Dz = dz + Km[:, :, None] * z[:, None, :]
        Qz = np.einsum('ij,bj->bi', Q, z); QDz = np.einsum('ij,baj->bai', Q, Dz)
        Gb = F - np.conj(tau)[:, None] * H; G = F - tau[:, None] * H
        e = np.concatenate([np.einsum('bi,bi->b', Gb, Qz)[:, None], np.einsum('bi,bai->ba', G, QDz)], axis=1)
        sc = np.linalg.norm(z, axis=1) * (np.linalg.norm(F, axis=1) + np.linalg.norm(H, axis=1))
        return np.concatenate([e.real, e.imag], axis=1) / sc[:, None]
    def newton(self, X, FH, k, iters=30, h=1e-7, tol=1e-13, max_step=None):
        """batched damped Newton (finite-difference Jacobian, one batched 10x10 solve per iteration); rows stop when converged"""
        X = X.copy(); r = self.resid(X, FH, k); nr = np.abs(r).max(1); act = nr > tol
        for _ in range(iters):
            ia = np.nonzero(act)[0]
            if not len(ia): break
            Xa, FHa, ra = X[ia], FH[ia], r[ia]
            J = np.stack([(self.resid(Xa + h * e, FHa, k) - ra) / h for e in np.eye(X.shape[1])], axis=2)
            try: dx = np.linalg.solve(J, -ra[:, :, None])[:, :, 0]
            except np.linalg.LinAlgError: dx = np.stack([np.linalg.lstsq(Jb, -rb, rcond=None)[0] for Jb, rb in zip(J, ra)])
            if max_step:                                                      # trust cap: stay on the nearest branch
                nd = np.linalg.norm(dx, axis=1); dx *= np.minimum(1, max_step / np.maximum(nd, 1e-300))[:, None]
            lam = np.ones(len(ia)); best = Xa.copy(); bestr = ra.copy()
            for _ in range(4):                                                # backtracking per row
                Xn = Xa + lam[:, None] * dx; rn = self.resid(Xn, FHa, k)
                imp = np.abs(rn).max(1) < np.abs(bestr).max(1)
                best[imp], bestr[imp] = Xn[imp], rn[imp]
                lam = np.where(imp, 0, lam / 2)
                if not lam.any(): break
            stall = np.abs(bestr).max(1) >= np.abs(ra).max(1) * 0.999
            X[ia], r[ia] = best, bestr; nr = np.abs(r).max(1)
            act[ia] = (nr[ia] > tol) & ~stall
        return X, np.abs(r).max(1)

_SER = {}
def series(): 
    if 'S' not in _SER: _SER['S'] = Series(36)
    return _SER['S']

def batch_pipeline(chunk):
    """one chunk of candidates (keys, X0) through prefilter (1 Newton step, order 12), screen (order 12), press (order 36), truncation (36 vs 30)"""
    keys, X0 = chunk; S = series(); m = S.m
    FH = np.array(keys, float)
    Xp, _ = S.newton(X0, FH, 12, iters=1, tol=0)                                     # prefilter = one step prediction (2501.03984)
    T = Xp[:, :m] + 1j * Xp[:, m:2 * m]; gs = np.where(Xp[:, -1] > 0, 1 / np.maximum(Xp[:, -1], 1e-9), -1)
    keep = (np.abs(T).max(1) < 1.3) & (gs >= 0.05) & (gs <= 0.3)
    out = dict(n=len(keys), pre=int(keep.sum()))
    idx = np.nonzero(keep)[0]
    if not len(idx): return dict(out, hits=0, sols=[])
    Xs, rs = S.newton(X0[idx], FH[idx], 12, iters=40)
    T = Xs[:, :m] + 1j * Xs[:, m:2 * m]; gs = np.where(Xs[:, -1] > 0, 1 / np.maximum(Xs[:, -1], 1e-9), -1)
    ok = (rs < 1e-12) & (gs >= 0.08) & (gs <= 0.2) & (np.abs(T).max(1) < 0.95)
    if (~ok).any():                                                                   # C412: rejected rows retried on the nearest branch (capped steps)
        bad = np.nonzero(~ok)[0]
        Xb, rb = S.newton(X0[idx[bad]], FH[idx[bad]], 12, iters=80, max_step=0.1)
        Tb = Xb[:, :m] + 1j * Xb[:, m:2 * m]; gb = np.where(Xb[:, -1] > 0, 1 / np.maximum(Xb[:, -1], 1e-9), -1)
        okb = (rb < 1e-12) & (gb >= 0.08) & (gb <= 0.2) & (np.abs(Tb).max(1) < 0.95)
        Xs[bad[okb]] = Xb[okb]; ok[bad[okb]] = True
    idx2 = idx[ok]; out['hits'] = len(idx2)
    if not len(idx2): return dict(out, sols=[])
    return _window_press(S, FH, idx2, Xs[ok], out)

def _window_press(S, FH, idx2, Xs_sel, out):
    """C420: shared second half (window filter -> FP64 press at order 24, escalation to 36 -> describe); used by the CPU pipeline and the fleet"""
    m = S.m
    if not len(idx2): return dict(out, sols=[])
    # C419 speed: only vacua that can pass the window are pressed (g_s 0.10-0.15 after the screen, N <= 128 from the fluxes)
    Nf = np.einsum('bi,ij,bj->b', FH[idx2, :10], S.Q, FH[idx2, 10:])
    gsx = 1 / np.maximum(Xs_sel[:, -1], 1e-9)
    keepw = (gsx >= 0.098) & (gsx <= 0.152) & (Nf > 0) & (Nf <= 128.5)
    Xs_ok = Xs_sel[keepw]; idx2 = idx2[keepw]; out['pressed'] = len(idx2)
    if not len(idx2): return dict(out, sols=[])
    # press at order 24 (truncation 24 vs 18); escalate to 36 (vs 30) only rows not converged at 24
    Xq, rq, trunc = [], [], []
    for a in range(0, len(idx2), 40):
        xq, r_ = S.newton(Xs_ok[a:a + 40], FH[idx2[a:a + 40]], 24, iters=15, tol=1e-14)
        Tq = xq[:, :m] + 1j * xq[:, m:2 * m]; z24, _ = S.zb(Tq, 24, d=False); z18, _ = S.zb(Tq, 18, d=False)
        tr = np.linalg.norm(z24 - z18, axis=1) / np.linalg.norm(z24, axis=1)
        hard = np.nonzero(tr > 1e-9)[0]
        for b in range(0, len(hard), 20):
            hb = hard[b:b + 20]
            x36, r36 = S.newton(xq[hb], FH[idx2[a:a + 40]][hb], 36, iters=15, tol=1e-14)
            T36 = x36[:, :m] + 1j * x36[:, m:2 * m]; z36, _ = S.zb(T36, 36, d=False); z30, _ = S.zb(T36, 30, d=False)
            xq[hb], r_[hb], tr[hb] = x36, r36, np.linalg.norm(z36 - z30, axis=1) / np.linalg.norm(z36, axis=1)
        Xq.append(xq); rq.append(r_); trunc.append(tr)
    Xq, rq, trunc = np.vstack(Xq), np.concatenate(rq), np.concatenate(trunc)
    T = Xq[:, :m] + 1j * Xq[:, m:2 * m]
    V = Vacuum(S.P); sols = []
    for j, i in enumerate(idx2):
        F, H = FH[i, :10], FH[i, 10:]
        d = V.describe(F, H, dict(t=T[j], tau=complex(Xq[j, -2], Xq[j, -1]), resid=float(rq[j]))); d['trunc'] = float(trunc[j])
        d.update(F=[int(x) for x in F], H=[int(x) for x in H]); sols.append(d)
    return dict(out, sols=sols)


def press_seeds(chunk):
    """C420 press worker (CPU, FP64): seeds from the reach (card or CPU) -> polish at order 12 -> window -> press. chunk = (keys, Xseed)"""
    keys, Xs0 = chunk; S = series(); m = S.m
    FH = np.array(keys, float)
    Xs, rs = S.newton(np.asarray(Xs0, float), FH, 12, iters=25)
    T = Xs[:, :m] + 1j * Xs[:, m:2 * m]; gs = np.where(Xs[:, -1] > 0, 1 / np.maximum(Xs[:, -1], 1e-9), -1)
    ok = (rs < 1e-12) & (gs >= 0.08) & (gs <= 0.2) & (np.abs(T).max(1) < 0.95)
    out = dict(n=len(keys), pre=len(keys), hits=int(ok.sum()))
    return _window_press(S, FH, np.nonzero(ok)[0], Xs[ok], out)

def run_batched(C, chunk=150, procs=None):
    """C: {key: (t0, tau0, miss)} -> merged pipeline result; chunks split over the cores"""
    from multiprocessing import Pool
    ks = list(C); m = 4
    X0 = np.array([np.concatenate([np.real(C[k][0]), np.imag(C[k][0]), [complex(C[k][1]).real, complex(C[k][1]).imag]]) for k in ks])
    chunks = [(ks[i:i + chunk], X0[i:i + chunk]) for i in range(0, len(ks), chunk)]
    with Pool(procs or os.cpu_count()) as pool: R = pool.map(batch_pipeline, chunks)
    return dict(n=sum(r['n'] for r in R), pre=sum(r['pre'] for r in R), hits=sum(r['hits'] for r in R), sols=[s for r in R for s in r['sols']])

def targets_band(seed, gs_lo, gs_hi, n=None, rad_max=0.9):
    n = _n_targets(n)
    """C416 focused targets: seeds spread over the moduli ball with Im tau in the band the board prefers"""
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        rad = rng.uniform(0, rad_max); t0 = rng.normal(size=4) + 1j * rng.normal(size=4); t0 = t0 / np.abs(t0).max() * rad
        out.append((t0, (rng.uniform(0, 1), 1 / rng.uniform(gs_lo, gs_hi))))
    return out

# ---------------- C419 speed: parallel gather (targets split over the cores, merged by smallest rounding miss) ----------------
def _gather_one(args):
    t0, tau0, Nmax, order = args
    return gather([(t0, tau0)], Nmax=Nmax, order=order)

def gather_parallel(targets, Nmax=128, order=24, procs=None):
    from multiprocessing import Pool
    with Pool(procs or os.cpu_count()) as pool: parts = pool.map(_gather_one, [(t, tau, Nmax, order) for t, tau in targets], chunksize=1)
    out = {}
    for P in parts:
        for k, v in P.items():
            km = tuple(-x for x in k); kk = km if km in out else k
            if kk not in out or v[2] < out[kk][2]: out[kk] = v
    return out

def _mass_one(args):
    c, order = args
    return offsector_mass(c, order=order)

def run_search(C):
    """C420: the engine's search entry - the fleet (card reach + CPU press) when a card is usable, else the CPU pipeline"""
    try:
        import fleet
        return fleet.run_fleet(C)
    except Exception as ex:
        R = run_batched(C); R['fleet'] = dict(mode=f'cpu (fleet unavailable: {type(ex).__name__})'); return R

# ---------------- C421 volume law (pattern from the board: it accepts a vacuum iff its LVS volume is in a band) ----------------
CHI_LEAD = 72                                       # a723:x2 chi used by the board's LVS closure (field.py C146); checked against the board's Vol (tooth T15)
def lvs_vol(W0, gs, chi=CHI_LEAD):
    a = 2 * math.pi; xi = abs(chi) * 1.2020569 / (2 * (2 * math.pi) ** 3)
    ts = (xi / (2 * np.asarray(gs, float) ** 1.5)) ** (2 / 3); return 3 * np.asarray(W0, float) * np.sqrt(ts) / (4 * a) * np.exp(a * ts)

def predict_vol(C, order=12, chunk=400):
    """aim-point prediction: W0 = |W| e^{K/2} evaluated at each candidate's own (t0, tau0) with its rounded flux, then the LVS volume - before any solve"""
    S = series(); m = S.m; ks = list(C); out = {}
    for a in range(0, len(ks), chunk):
        kk = ks[a:a + chunk]; FH = np.array(kk, float)
        T = np.array([np.asarray(C[k][0], complex) for k in kk]); tau = np.array([complex(C[k][1]) for k in kk])
        z, _ = S.zb(T, order, d=False)
        W = np.einsum('bi,ij,bj->b', FH[:, :10] - tau[:, None] * FH[:, 10:], S.Q, z)
        eK = np.real(1j * np.einsum('bi,ij,bj->b', z, S.Q, z.conj()))
        W0 = np.abs(W) / np.sqrt(np.abs(eK) * 2 * tau.imag)
        V = lvs_vol(W0, 1 / tau.imag)
        for k, v, w in zip(kk, V, W0): out[k] = (float(v), float(w))
    return out

def vol_aim(C, lo=10 ** 3.8, hi=10 ** 5.4):
    """keep only candidates whose aim-point volume lands near the board's band (generous edges), best-centred first"""
    pv = predict_vol(C); c = 0.5 * (math.log10(lo) + math.log10(hi))
    keep = sorted((k for k in C if lo <= pv[k][0] <= hi), key=lambda k: abs(math.log10(pv[k][0]) - c))
    return {k: C[k] for k in keep}, pv

# ---------------- C425 higher-order stabilisation of the quadratic-flat moduli (2406.03435 method, holomorphic W Taylor coefficients) ----------------
def _zsum(P, t, extra, order_mono):
    """sum_n coef_n t^n * period-vector of x^{K(n) + sum(extra)} projected to the symmetric sector (z coordinates)"""
    mono, coefs, Kn = order_mono; z = np.zeros(10, complex)
    for c, m_, K0 in zip(coefs, mono, Kn):
        if m_ == 0: continue
        Kt = tuple(K0[i] + sum(e[i] for e in extra) for i in range(5))
        z += m_ * c * (P.Pi_term(Kt)[P.piv] @ P.Minv)
    return z

def higher_order_test(sol, order=14, tol=1e-7, max_order=4, return_store=False):
    """null directions of D_a D_b W among the non-invariant moduli, then the cubic (and quartic) superpotential coefficients along them.
    A non-zero coefficient = the direction is fixed at that order (massless but stabilised). Kahler-connection terms beyond quadratic order are
    neglected (labelled); selection rules (characters) decide which products can be non-zero."""
    P = periods_cached(order); V = Vacuum(P); S = P.S
    inv = set(P.defs); allD = all_deformations(S); non = [K for K in allD if K not in inv]
    t = np.array([complex(*x) for x in sol['t']]); tau = complex(*sol['tau'])
    F, H = np.array(sol['F'], float), np.array(sol['H'], float); G = F - tau * H
    z, Dz, eK, Km = V.frame(t)
    om = (np.array([np.prod(t ** np.array(n)) for n in P.multi]), [np.prod([(-1) ** a / math.factorial(a) for a in n]) for n in P.multi],
          [tuple(sum(nm * Km_[i] for nm, Km_ in zip(n, P.defs)) for i in range(5)) for n in P.multi])
    keys = [char_key(K, S) for K in non]; zero = tuple(0 for _ in S['gsl']); n = len(non)
    def addk(*ix): return tuple(sum(keys[i][j] for i in ix) % 1 for j in range(len(zero)))
    W = G @ V.Q @ z
    DD = np.zeros((n, n), complex)
    for i in range(n):
        for j in range(i, n):
            if addk(i, j) != zero: continue
            zab = _zsum(P, t, (non[i], non[j]), om)
            Kab = -(1j * zab @ V.Q @ z.conj()) / (1j * z @ V.Q @ z.conj())
            DD[i, j] = DD[j, i] = G @ V.Q @ zab + Kab * W
    U, s, Vh = np.linalg.svd(DD); smax = s.max(); null = [Vh[k].conj() for k in range(n) if s[k] < 1e-6 * smax]
    out = dict(n_noninvariant=n, n_flat=len(null), s_max=float(smax), null_residual=float(max((np.linalg.norm(DD @ v) for v in null), default=0.0)))
    if not null: out.update(stabilised_order=2); return out
    # support of the flat directions
    sup = sorted({i for v in null for i in range(n) if abs(v[i]) > 1e-6})
    out['support'] = [list(map(int, non[i])) for i in sup]
    found = None; coef = {}; store = {}
    for k in range(3, max_order + 1):
        Ck = 0.0; terms = 0
        for combo in itertools.combinations_with_replacement(sup, k):
            if addk(*combo) != zero: continue
            zk = _zsum(P, t, tuple(non[i] for i in combo), om); gk = G @ V.Q @ zk; terms += 1
            # symmetrised contraction along each flat vector (multinomial weight)
            from collections import Counter
            mult = math.factorial(k) / np.prod([math.factorial(c) for c in Counter(combo).values()])
            for vi, v in enumerate(null):
                coef.setdefault((k, vi), 0j); coef[(k, vi)] += mult * gk * np.prod([v[i] for i in combo])
            store.setdefault(k, []).append((combo, mult * gk))
        mags = [abs(coef.get((k, vi), 0)) for vi in range(len(null))]
        out[f'order{k}'] = dict(allowed_products=terms, coef_abs=[float(x) for x in mags], rel=[float(x / smax) for x in mags])
        # C425b basis-free test on the flat plane: Q_k(v) = sum mult*g*prod v_i; isolated iff min over |v| = 1 of |grad Q_k| > 0
        Nb = np.array(null)                                                # (n_flat x n)
        def Qk(c):                                                         # c = coordinates in the flat plane
            v = c @ Nb; return sum(w * np.prod([v[i] for i in combo]) for combo, w in store.get(k, []))
        def grad(c, h=1e-6):
            return np.array([(Qk(c + h * e) - Qk(c - h * e)) / (2 * h) for e in np.eye(len(c))])
        if store.get(k):
            gmin, qmax = np.inf, 0.0
            if len(null) == 1: pts = [np.array([1.0 + 0j])]
            else:
                pts = [np.array([np.cos(th), np.exp(1j * ph) * np.sin(th)]) for th in np.linspace(0, np.pi / 2, 25) for ph in np.linspace(0, 2 * np.pi, 48, endpoint=False)] if len(null) == 2 else []
            for c in pts:
                gmin = min(gmin, float(np.linalg.norm(grad(c)))); qmax = max(qmax, float(abs(Qk(c))))
            out[f'order{k}'].update(grad_min_rel=gmin / smax, Q_max_rel=qmax / smax)
            if len(null) == 2:                                             # C425c exact: binary form Q(1,t); isolated iff no repeated root on P^1
                ts = np.exp(2j * np.pi * np.arange(12) / 12) * 0.9
                A = np.array([[t ** j for j in range(k + 1)] for t in ts]); y = np.array([Qk(np.array([1.0 + 0j, t])) for t in ts])
                cf = np.linalg.lstsq(A, y, rcond=None)[0]                  # cf[j] t^j, j = 0..k
                rts = list(np.roots(cf[::-1])) if abs(cf[-1]) > 1e-9 * np.abs(cf).max() else list(np.roots(cf[::-1][1:])) + [np.inf]
                def chord(a, b):
                    if np.isinf(a) and np.isinf(b): return 0.0
                    if np.isinf(a): return 1 / np.sqrt(1 + abs(b) ** 2)
                    if np.isinf(b): return 1 / np.sqrt(1 + abs(a) ** 2)
                    return abs(a - b) / np.sqrt((1 + abs(a) ** 2) * (1 + abs(b) ** 2))
                sep = min(chord(rts[i], rts[j]) for i in range(len(rts)) for j in range(i + 1, len(rts))) if len(rts) > 1 else 1.0
                out[f'order{k}'].update(root_sep=float(sep), roots=[str(complex(r)) if not np.isinf(r) else 'inf' for r in rts])
            ok = (out[f'order{k}'].get('root_sep', 1.0) > 1e-3) if len(null) == 2 else (gmin / smax > tol)   # C425c: a repeated root = a direction still flat
            if ok: found = k; break
    out['stabilised_order'] = found
    if return_store: out['_store'] = store; out['_null'] = null; out['_smax'] = smax
    return out
