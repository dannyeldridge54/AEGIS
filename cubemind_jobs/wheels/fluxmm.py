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
        N = self.n + 1; self.S = np.block([[np.zeros((N, N)), np.eye(N)], [-np.eye(N), np.zeros((N, N))]])
    def parts(self, z):
        """z (B, n) complex -> Pi (B, 2n+2), dPi (B, n, 2n+2)"""
        kz = np.einsum('abc,ic->iab', self.k, z); kzz = np.einsum('iab,ib->ia', kz, z); kzzz = np.einsum('ia,ia->i', kzz, z)
        Az = z @ self.A.T; F = -kzzz/6 + 0.5*np.einsum('ia,ia->i', Az, z) + z @ self.b + self.xi
        Fa = -kzz/2 + Az + self.b; F0 = 2*F - np.einsum('ia,ia->i', z, Fa)
        Pi = np.concatenate([np.ones((len(z), 1)), z, F0[:, None], Fa], 1)
        dFab = -kz + self.A[None]                                    # d_a F_b
        dF0 = Fa - np.einsum('ib,iab->ia', z, dFab)                  # d_a F_0 = F_a - z^b d_a F_b
        B, n = z.shape; dPi = np.zeros((B, n, 2*n + 2), complex)
        dPi[:, :, 1:n + 1] = np.eye(n)[None]; dPi[:, :, n + 1] = dF0; dPi[:, :, n + 2:] = dFab
        return Pi, dPi
    def eqs(self, z, f, h):
        Pi, dPi = self.parts(z); SP = Pi @ self.S.T; fP, hP = np.einsum('ij,ij->i', f, SP), np.einsum('ij,ij->i', h, SP)
        tau = np.conj(fP/hP); G = f - tau[:, None]*h; w = np.einsum('ij,ij->i', G, SP)
        em = 1j*np.einsum('ij,ij->i', np.conj(Pi), SP)
        SdP = np.einsum('iak,lk->ial', dPi, self.S); Ka = -(1j*np.einsum('ij,iaj->ia', np.conj(Pi), SdP))/em[:, None]
        Da = np.einsum('ij,iaj->ia', G, SdP) + w[:, None]*Ka
        Dt = -hP - w/(tau - np.conj(tau)); return Da, Dt, tau, w, em.real

def newton(m, f, h, z0, iters=40, eps=1e-7, cap=0.3):
    z = z0.astype(complex).copy(); B, n = z.shape
    for it in range(iters):
        D = m.eqs(z, f, h)[0]; g = np.concatenate([D.real, D.imag], 1)
        J = np.zeros((B, 2*n, 2*n))
        for a in range(n):
            for part, dz in ((a, eps), (n + a, 1j*eps)):
                zz = z.copy(); zz[:, a] += dz; Dp = m.eqs(zz, f, h)[0]; J[:, :, part] = (np.concatenate([Dp.real, Dp.imag], 1) - g)/eps
        try: step = np.linalg.solve(J, g[..., None])[..., 0]
        except np.linalg.LinAlgError: step = np.linalg.lstsq(J[0], g[0], rcond=None)[0][None]*0
        nr = np.linalg.norm(step, axis=1, keepdims=True); step = np.where(nr > cap, step*cap/np.maximum(nr, 1e-300), step)
        z = z - (step[:, :n] + 1j*step[:, n:])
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
