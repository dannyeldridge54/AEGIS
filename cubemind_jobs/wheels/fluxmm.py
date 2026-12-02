"""C351 (PREREG_C351_MULTIMODULI_FLUX): flux vacua with every toric complex-structure modulus at once, at large complex structure.
F = -(1/6) k_abc z^a z^b z^c + (1/2) a_ab z^a z^b + b_a z^a + xi; Pi = (1, z^a, 2F - z^a F_a, F_a); S = [[0, I], [-I, 0]]; tau eliminated (tau-bar = f.S.Pi / h.S.Pi).
Batched Newton: B samples at once, real 2n x 2n Jacobian by finite differences, numpy only. Approximations (labelled): toric moduli only, no instanton terms."""
import math, json, time, os
import numpy as np
Z3 = 1.2020569031595942

class MM:
    def __init__(self, kap, c2, chi):
        self.k = np.asarray(kap, float); self.n = self.k.shape[0]; self.c2 = np.asarray(c2, float)
        d = np.array([self.k[a, a, b] for a in range(self.n) for b in range(self.n)]).reshape(self.n, self.n)
        self.A = (np.mod(d, 2)/2); self.A = (self.A + self.A.T)/2; self.b = self.c2/24; self.xi = -Z3*chi/(2*(2j*math.pi)**3)
        N = self.n + 1; self.S = np.block([[np.zeros((N, N)), np.eye(N)], [-np.eye(N), np.zeros((N, N))]]); self.N = N
        self.Kmat = self.k.reshape(self.n*self.n, self.n)   # C351 speed: kappa contraction as one BLAS matmul (z @ Kmat.T) instead of einsum
    def parts(self, z):
        """z (B, n) complex -> Pi (B, 2n+2), dPi (B, n, 2n+2)"""
        B_ = len(z); kz = (z @ self.Kmat.T).reshape(B_, self.n, self.n); kzz = (kz @ z[..., None])[..., 0]; kzzz = np.einsum('ia,ia->i', kzz, z)
        Az = z @ self.A.T; F = -kzzz/6 + 0.5*np.einsum('ia,ia->i', Az, z) + z @ self.b + self.xi
        Fa = -kzz/2 + Az + self.b; F0 = 2*F - np.einsum('ia,ia->i', z, Fa)
        Pi = np.concatenate([np.ones((len(z), 1)), z, F0[:, None], Fa], 1)
        dFab = -kz + self.A[None]                                    # d_a F_b
        dF0 = Fa - (dFab @ z[..., None])[..., 0]                    # d_a F_0 = F_a - z^b d_a F_b (dFab symmetric)
        B, n = z.shape; dPi = np.zeros((B, n, 2*n + 2), complex)
        dPi[:, :, 1:n + 1] = np.eye(n)[None]; dPi[:, :, n + 1] = dF0; dPi[:, :, n + 2:] = dFab
        return Pi, dPi
    def _S(self, X):   # X @ S.T for the block pairing S = [[0, I], [-I, 0]]: a signed swap, no matmul
        N = self.N; return np.concatenate([X[..., N:], -X[..., :N]], -1)
    def eqs(self, z, f, h):
        Pi, dPi = self.parts(z); SP = self._S(Pi); fP, hP = np.einsum('ij,ij->i', f, SP), np.einsum('ij,ij->i', h, SP)
        tau = np.conj(fP/hP); G = f - tau[:, None]*h; w = np.einsum('ij,ij->i', G, SP)
        em = 1j*np.einsum('ij,ij->i', np.conj(Pi), SP)
        SdP = self._S(dPi); Ka = -(1j*(SdP @ np.conj(Pi)[..., None])[..., 0])/em[:, None]
        Da = (SdP @ G[..., None])[..., 0] + w[:, None]*Ka
        Dt = -hP - w/(tau - np.conj(tau)); return Da, Dt, tau, w, em.real

STALL = 15
def newton(m, f, h, z0, iters=40, eps=1e-7, cap=0.3, tol=1e-10):
    """batched Newton; the 2n finite-difference columns of every sample are evaluated in ONE call (C351 speed); converged rows stop early"""
    z = z0.astype(complex).copy(); B, n = z.shape; E = np.concatenate([np.eye(n), 1j*np.eye(n)])*eps   # (2n, n) perturbations
    act = np.ones(B, bool); best = np.full(B, np.inf); since = np.zeros(B, int)
    for it in range(iters):
        idx = np.nonzero(act)[0]
        if not len(idx): break
        za, fa, ha = z[idx], f[idx], h[idx]; b = len(idx)
        D = m.eqs(za, fa, ha)[0]; g = np.concatenate([D.real, D.imag], 1)
        done = np.abs(g).max(1) < tol; act[idx[done]] = False
        r = np.abs(g).max(1); imp = r < 0.9*best[idx]; best[idx] = np.where(imp, r, best[idx]); since[idx] = np.where(imp, 0, since[idx] + 1)
        stuck = (since[idx] >= STALL) & ~done; act[idx[stuck]] = False   # C377 speed: a row that has not improved by 10% in STALL steps is dropped (it was not converging)
        zz = (za[:, None, :] + E[None]).reshape(b*2*n, n)
        Dp = m.eqs(zz, np.repeat(fa, 2*n, 0), np.repeat(ha, 2*n, 0))[0].reshape(b, 2*n, n)
        J = (np.concatenate([Dp.real, Dp.imag], 2) - g[:, None, :]).transpose(0, 2, 1)/eps
        bad = ~(np.isfinite(J).all((1, 2)) & np.isfinite(g).all(1))   # C375: a row that ran out of the region (instanton series diverging) is dropped, never crashes the batch
        if bad.any(): act[idx[bad]] = False; J[bad] = np.eye(2*n); g[bad] = 0.0
        try: step = np.linalg.solve(J, g[..., None])[..., 0]
        except np.linalg.LinAlgError:
            step = np.zeros_like(g)
            for i in range(b):
                try: step[i] = np.linalg.lstsq(J[i], g[i], rcond=None)[0]
                except np.linalg.LinAlgError: act[idx[i]] = False
        capb = cap*np.maximum(1.0, np.abs(za).max(1, keepdims=True))   # C351 D1: the step cap scales with |z| (data: |Im z| ~ 150 at the cone tip, a fixed 0.3 cap could not move)
        nr = np.linalg.norm(step, axis=1, keepdims=True); step = np.where(nr > capb, step*capb/np.maximum(nr, 1e-300), step)
        step[done] = 0; z[idx] = za - (step[:, :n] + 1j*step[:, n:])
    Da, Dt, tau, w, em = m.eqs(z, f, h); res = np.maximum(np.abs(Da).max(1), np.abs(Dt))
    return z, tau, np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf)), res, em

def teeth():
    import fluxvac as FV
    m1 = FV.Model(5, 50, -200); mm = MM(np.full((1, 1, 1), 5.0), [50.0], -200); rng = np.random.default_rng(351); worst = 0.0
    for _ in range(5):
        f, h = rng.integers(-5, 6, 4).astype(float), rng.integers(-5, 6, 4).astype(float); z = complex(rng.uniform(-.5, .5), rng.uniform(1, 2))
        fP = f @ FV.S @ m1.Pi(z); hP = h @ FV.S @ m1.Pi(z); tau = np.conj(fP/hP); a = m1.DW(z, tau, f, h)[0]
        b = mm.eqs(np.array([[z]]), f[None], h[None])[0][0, 0]; worst = max(worst, abs(a - b)/max(abs(a), 1e-12))
    f = rng.integers(-8, 9, (3000, 4)).astype(float); h = rng.integers(-8, 9, (3000, 4)).astype(float); tp = np.einsum('ij,ij->i', h, f @ mm.S.T); k = (tp > 0) & (tp <= 60)
    z, tau, W0, res, em = newton(mm, f[k], h[k], (rng.uniform(-.5, .5, k.sum()) + 1j*rng.uniform(.8, 2.5, k.sum()))[:, None])
    found = int(((res < 1e-8) & (tau.imag > 0) & (em > 0)).sum())
    return worst < 1e-10 and found > 0, dict(match_fluxvac=worst, quintic_vacua=found)

# ---- C375: worldsheet-instanton corrections (Gopakumar-Vafa) - below the LCS limit
class MMI(MM):
    """MM + F_inst = -(1/(2 pi i)^3) sum_q n_q Li3(x_q), x_q = exp(2 pi i q.z); polylogs by series (|x| < 1). Q: (nq, n) curve charges, NQ: (nq,) invariants."""
    KMAX = 30
    def __init__(self, kap, c2, chi, Q, NQ):
        super().__init__(kap, c2, chi); self.Q = np.asarray(Q, float); self.NQ = np.asarray(NQ, float); self.kk = np.arange(1, self.KMAX + 1)
        self.QQ = np.einsum('qa,qb->qab', self.Q, self.Q).reshape(len(self.NQ), -1) if len(self.NQ) else None   # C377 speed: d_a d_b F_inst as one matmul
    def _li(self, x, s):   # x: (B, nq) complex; the series needs |x| < 1 - outside it the value is set to NaN so the row is dropped (never silently wrong)
        ax = float(np.nanmax(np.abs(x))) if x.size else 0.0
        K = self.KMAX if ax >= 0.95 or ax == 0 else int(min(self.KMAX, max(2, math.ceil(math.log(1e-17)/math.log(ax)) + 1)))   # C377 speed: only the terms that matter
        kk = self.kk[:K]; r = np.sum(x[..., None]**kk/kk**s, -1); return np.where(np.abs(x) < 0.95, r, np.nan)
    def inst_size(self, z):
        x = np.exp(2j*np.pi*(z @ self.Q.T)); return np.abs(x).max(1) if x.size else np.zeros(len(z))
    def parts(self, z):
        Pi, dPi = super().parts(z)
        if not len(self.NQ): return Pi, dPi
        x = np.exp(2j*np.pi*(z @ self.Q.T)); n = self.n; c3 = -1/(2j*np.pi)**3
        F3 = c3*(self._li(x, 3) @ self.NQ)                                      # F_inst
        Fa = c3*(2j*np.pi)*((self._li(x, 2)*self.NQ) @ self.Q)                  # d_a F_inst
        Fab = (c3*(2j*np.pi)**2*((self._li(x, 1)*self.NQ) @ self.QQ)).reshape(len(z), self.n, self.n)   # d_a d_b F_inst
        Pi = Pi.copy(); dPi = dPi.copy()
        F0add = 2*F3 - np.einsum('ia,ia->i', z, Fa)                             # F_0 = 2F - z^a F_a
        Pi[:, n + 1] += F0add; Pi[:, n + 2:] += Fa
        dPi[:, :, n + 1] += Fa - (Fab @ z[..., None])[..., 0]                    # d_a F_0 = F_a - z^b d_a F_b (with the instanton parts; symmetric)
        dPi[:, :, n + 2:] += Fab
        return Pi, dPi

def teeth_inst():
    """(1) with no invariants MMI = MM exactly; (2) the instanton-corrected D_a W agrees with a direct numerical derivative (3 moduli, random GV data)"""
    rng = np.random.default_rng(375); n = 3; k = rng.integers(0, 6, (n, n, n)).astype(float); k = sum(np.transpose(k, p) for p in __import__('itertools').permutations(range(3)))
    Q = rng.integers(0, 3, (4, n)); Q[Q.sum(1) == 0] = 1; NQ = rng.integers(-50, 300, 4)
    m0, m1 = MM(k, [10, 20, 30], -72), MMI(k, [10, 20, 30], -72, Q, NQ); mE = MMI(k, [10, 20, 30], -72, np.zeros((0, n)), [])
    z = rng.uniform(-.3, .3, (1, n)) + 1j*rng.uniform(.8, 1.5, (1, n)); f = rng.integers(-3, 4, (1, 2*n + 2)).astype(float); h = rng.integers(-3, 4, (1, 2*n + 2)).astype(float)
    same = np.allclose(m0.eqs(z, f, h)[0], mE.eqs(z, f, h)[0], atol=1e-14)
    Da, Dt, tau, w, em = m1.eqs(z, f, h); G = f - tau[:, None]*h
    W = lambda zz: np.einsum('ij,ij->i', G, m1._S(m1.parts(zz)[0]))[0]
    Km = lambda zz: -np.log((1j*np.einsum('ij,ij->i', np.conj(m1.parts(zz)[0]), m1._S(m1.parts(zz)[0]))).real[0])
    e = 1e-6; num = []
    for a in range(n):
        dz = np.zeros((1, n), complex); dz[0, a] = e
        dW = (W(z + dz) - W(z - dz))/(2*e); dK = ((Km(z + dz) - Km(z - dz)) - 1j*(Km(z + 1j*dz) - Km(z - 1j*dz)))/(4*e); num.append(dW + dK*W(z))
    rel = float(np.max(np.abs(np.array(num) - Da[0]))/np.max(np.abs(Da[0])))
    return same and rel < 1e-6, dict(no_gv_equals_LCS=bool(same), derivative_check=rel)

# ---- C376 for every modulus at once: the opposite turn z -> -conj z on the multi-moduli periods (integer map found from the periods themselves)
def cp_map_mm(m, seed=376, im_base=None):
    rng = np.random.default_rng(seed); L = 2*m.n + 2
    im = (im_base[None]*rng.uniform(1.0, 2.0, (L + 6, 1))) if im_base is not None else rng.uniform(0.8, 2.0, (L + 6, m.n))   # inside the cone when instantons are on
    zs = rng.uniform(-.4, .4, (L + 6, m.n)) + 1j*im
    A = np.conj(m.parts(zs)[0]); B = m.parts(-np.conj(zs))[0]; P = np.linalg.lstsq(A, B, rcond=None)[0].T.real
    return np.round(P) if np.allclose(P, np.round(P), atol=1e-6) else None
def cp_partner_mm(m, P, f, h, z, tau):
    SP = m.S @ P; return np.linalg.solve(SP.T, m.S.T @ f), np.linalg.solve(SP.T, -(m.S.T @ h)), -np.conj(z), -np.conj(tau)

# ---- C378 D11: MMI with the instanton sum continued THROUGH flop walls (polylog_c: exact Li_s(e^mu) on both sides; no 30-term truncation, no NaN at |x| -> 1).
# Inside the cone it equals MMI (teeth); beyond a wall it is the analytic continuation, which carries the flop's change of kappa and c2 automatically.
class MMIC(MMI):
    def parts(self, z):
        Pi, dPi = MM.parts(self, z)
        if not len(self.NQ): return Pi, dPi
        import polylog_c as PL
        mu = 2j*np.pi*(z @ self.Q.T); n = self.n; c3 = -1/(2j*np.pi)**3
        F3 = c3*(PL.li(mu, 3) @ self.NQ); Fa = c3*(2j*np.pi)*((PL.li(mu, 2)*self.NQ) @ self.Q)
        Fab = (c3*(2j*np.pi)**2*((PL.li(mu, 1)*self.NQ) @ self.QQ)).reshape(len(z), n, n)
        Pi = Pi.copy(); dPi = dPi.copy(); Pi[:, n + 1] += 2*F3 - np.einsum('ia,ia->i', z, Fa); Pi[:, n + 2:] += Fa
        dPi[:, :, n + 1] += Fa - (Fab @ z[..., None])[..., 0]; dPi[:, :, n + 2:] += Fab; return Pi, dPi
    def control(self, z):   # how close any line is to shrinking, on either side of its wall: max_q min(|x|, 1/|x|)
        a = np.abs(np.exp(2j*np.pi*(z @ self.Q.T))); return np.minimum(a, 1/a).max(1)

def teeth_mmic():
    import json as _j; D = np.load('cloud_runs/C375_mirror.npz'); G = _j.load(open('cloud_runs/C375_gv.json'))
    a = MMI(D['kap'], D['c2'], -72, np.array(G['Q'], float), np.array(G['N'], float)); b = MMIC(D['kap'], D['c2'], -72, np.array(G['Q'], float), np.array(G['N'], float))
    rng = np.random.default_rng(5); z = rng.uniform(-.5, .5, (6, a.n)) + 1j*D['tip'][None]*rng.uniform(1.0, 2.0, (6, 1))
    P1, d1 = a.parts(z); P2, d2 = b.parts(z); rel = float(max(np.abs(P1 - P2).max()/np.abs(P1).max(), np.abs(d1 - d2).max()/np.abs(d1).max()))
    zw = 0.3 + 1j*D['tip']*0.05; ok_w = bool(np.isfinite(b.parts(zw[None])[0]).all())   # deep near/through walls: finite
    return rel < 1e-12 and ok_w, dict(inside_cone_equal=rel, finite_beyond_walls=ok_w)
