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
        B_ = len(z); kz = (z @ self.Kmat.T).reshape(B_, self.n, self.n); kzz = np.einsum('iab,ib->ia', kz, z); kzzz = np.einsum('ia,ia->i', kzz, z)
        Az = z @ self.A.T; F = -kzzz/6 + 0.5*np.einsum('ia,ia->i', Az, z) + z @ self.b + self.xi
        Fa = -kzz/2 + Az + self.b; F0 = 2*F - np.einsum('ia,ia->i', z, Fa)
        Pi = np.concatenate([np.ones((len(z), 1)), z, F0[:, None], Fa], 1)
        dFab = -kz + self.A[None]                                    # d_a F_b
        dF0 = Fa - np.einsum('ib,iab->ia', z, dFab)                  # d_a F_0 = F_a - z^b d_a F_b
        B, n = z.shape; dPi = np.zeros((B, n, 2*n + 2), complex)
        dPi[:, :, 1:n + 1] = np.eye(n)[None]; dPi[:, :, n + 1] = dF0; dPi[:, :, n + 2:] = dFab
        return Pi, dPi
    def _S(self, X):   # X @ S.T for the block pairing S = [[0, I], [-I, 0]]: a signed swap, no matmul
        N = self.N; return np.concatenate([X[..., N:], -X[..., :N]], -1)
    def eqs(self, z, f, h):
        Pi, dPi = self.parts(z); SP = self._S(Pi); fP, hP = np.einsum('ij,ij->i', f, SP), np.einsum('ij,ij->i', h, SP)
        tau = np.conj(fP/hP); G = f - tau[:, None]*h; w = np.einsum('ij,ij->i', G, SP)
        em = 1j*np.einsum('ij,ij->i', np.conj(Pi), SP)
        SdP = self._S(dPi); Ka = -(1j*np.einsum('ij,iaj->ia', np.conj(Pi), SdP))/em[:, None]
        Da = np.einsum('ij,iaj->ia', G, SdP) + w[:, None]*Ka
        Dt = -hP - w/(tau - np.conj(tau)); return Da, Dt, tau, w, em.real

def newton(m, f, h, z0, iters=40, eps=1e-7, cap=0.3, tol=1e-10):
    """batched Newton; the 2n finite-difference columns of every sample are evaluated in ONE call (C351 speed); converged rows stop early"""
    z = z0.astype(complex).copy(); B, n = z.shape; E = np.concatenate([np.eye(n), 1j*np.eye(n)])*eps   # (2n, n) perturbations
    act = np.ones(B, bool)
    for it in range(iters):
        idx = np.nonzero(act)[0]
        if not len(idx): break
        za, fa, ha = z[idx], f[idx], h[idx]; b = len(idx)
        D = m.eqs(za, fa, ha)[0]; g = np.concatenate([D.real, D.imag], 1)
        done = np.abs(g).max(1) < tol; act[idx[done]] = False
        zz = (za[:, None, :] + E[None]).reshape(b*2*n, n)
        Dp = m.eqs(zz, np.repeat(fa, 2*n, 0), np.repeat(ha, 2*n, 0))[0].reshape(b, 2*n, n)
        J = (np.concatenate([Dp.real, Dp.imag], 2) - g[:, None, :]).transpose(0, 2, 1)/eps
        try: step = np.linalg.solve(J, g[..., None])[..., 0]
        except np.linalg.LinAlgError: step = np.stack([np.linalg.lstsq(J[i], g[i], rcond=None)[0] for i in range(b)])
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
