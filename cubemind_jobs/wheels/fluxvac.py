"""C324 (R2 build, Danny 14:14): explicit flux vacua at large complex structure (LCS).
Prepotential (mirror data): F = -k/6 z^3 + a/2 z^2 + b z + xi,  a = k/2 (mod 1), b = c2/24,  xi = -zeta(3) chi / (2 (2 pi i)^3)   [chi of the CY whose
complex structure is fixed]. Periods Pi = (1, z, F_z, 2F - z F_z); W = (F - tau H) . Sigma . Pi; e^{-K} = i Pi^dag Sigma Pi * (-i (tau - taubar)).
Vacua: D_z W = D_tau W = 0, solved as 4 real equations (scipy root, hybr) from several starts. W0 := e^{K_cs/2} |W| (LVS normalisation).
One-modulus model here; the host a723 enters along one ray v of its mirror's Kahler cone (aligned-flux approximation, LABELLED: the other 48
directions are assumed stabilised by fluxes aligned with v; exact only if their F-terms vanish along the ray).
Teeth: monodromy z -> z+1 is an integer symplectic matrix (quintic: k = 5, c2 = 50, chi = -200); vacua satisfy |DW| < 1e-9."""
import math, cmath, numpy as np
from scipy.optimize import root
Z3 = 1.2020569031595942
S = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]], float)   # pairing (X^0, X^1 | F_0, F_1) reordered below

class Model:
    def __init__(self, k, c2, chi):
        self.k, self.a, self.b = k, (k % 2)/2.0, c2/24.0; self.xi = -Z3*chi/(2*(2j*math.pi)**3)
    def F(self, z): return -self.k/6*z**3 + self.a/2*z**2 + self.b*z + self.xi
    def Fz(self, z): return -self.k/2*z**2 + self.a*z + self.b
    def Pi(self, z): return np.array([1.0 + 0j, z, 2*self.F(z) - z*self.Fz(z), self.Fz(z)])   # (X^0, X^1, F_0, F_1)
    def dPi(self, z): return np.array([0j, 1.0 + 0j, self.Fz(z) - z*(-self.k*z + self.a), -self.k*z + self.a])
    def eK(self, z): P = self.Pi(z); return (1j*(np.conj(P) @ S @ P)).real   # e^{-K_cs}
    def W(self, z, tau, f, h): return (f - tau*h) @ S @ self.Pi(z)
    def DW(self, z, tau, f, h):
        P, dP = self.Pi(z), self.dPi(z); w = (f - tau*h) @ S @ P; em = 1j*(np.conj(P) @ S @ P)
        Kz = -(1j*(np.conj(P) @ S @ dP))/em; Dz = (f - tau*h) @ S @ dP + w*Kz
        Dt = -(h @ S @ P) - w/(tau - np.conj(tau)); return Dz, Dt
    def solve(self, f, h, starts):
        out = []
        for z0, t0 in starts:
            fun = lambda x: (lambda d: [d[0].real, d[0].imag, d[1].real, d[1].imag])(self.DW(x[0] + 1j*x[1], x[2] + 1j*x[3], f, h))
            r = root(fun, [z0.real, z0.imag, t0.real, t0.imag], method='hybr', options=dict(xtol=1e-13))
            if not r.success: continue
            z, tau = r.x[0] + 1j*r.x[1], r.x[2] + 1j*r.x[3]; e = self.eK(z)
            if tau.imag <= 0 or e <= 0: continue
            d = self.DW(z, tau, f, h); res = max(abs(d[0]), abs(d[1]))
            if res < 1e-9: out.append(dict(z=z, tau=tau, W0=abs(self.W(z, tau, f, h))/math.sqrt(e), gs=1/tau.imag, res=res))
        return out

def tadpole(f, h): return float(h @ S @ f)   # N_flux = int F3 ^ H3 > 0 for physical (ISD) vacua in this basis (checked on the quintic: all solutions have h.S.f > 0)

def monodromy(m):
    zs = [0.3 + 1.7j, -0.4 + 2.2j, 0.9 + 1.1j, 0.1 + 3.0j]
    A = np.array([m.Pi(z) for z in zs]).T; B = np.array([m.Pi(z + 1) for z in zs]).T; T = B @ np.linalg.inv(A); return T

def teeth():
    m = Model(5, 50, -200); T = monodromy(m)
    integer = np.allclose(T.imag, 0, atol=1e-9) and np.allclose(T.real, np.round(T.real), atol=1e-9)
    sympl = np.allclose(T.real.T @ S @ T.real, S, atol=1e-9)
    rng = np.random.default_rng(324); found = []
    starts = [(x + 1j*y, u + 1j*v) for x in (-0.4, 0.2) for y in (1.2, 2.5) for u in (0.0, 0.5) for v in (3, 8)]
    for _ in range(3000):
        f, h = rng.integers(-8, 9, 4).astype(float), rng.integers(-8, 9, 4).astype(float)
        if not 0 < tadpole(f, h) <= 60: continue
        found += m.solve(f, h, starts)
        if len(found) >= 3: break
    ok = integer and sympl and len(found) > 0 and all(v['res'] < 1e-9 for v in found)
    return ok, dict(monodromy_integer=integer, symplectic=sympl, quintic_vacua=len(found), worst_res=max([v['res'] for v in found] or [None]))

if __name__ == '__main__':
    import json, time, sys
    t = time.time(); ok, d = teeth(); print('teeth', ok, d, round(time.time() - t, 1), 's', flush=True)

# ---- fast design (Danny 14:40): tau eliminated exactly, vectorised Newton over every (flux, start) pair at once ----
# D_tau W = 0  <=>  taubar = (F.S.Pi)/(H.S.Pi)  (the G3 flux is imaginary self-dual along tau); what is left is one complex equation in z.
def _batch(m, z, f, h):
    """z: (N,) complex; f, h: (N, 4). Returns tau, DzW, W for every row (numpy, no python loop)."""
    P = np.stack([np.ones_like(z), z, 2*m.F(z) - z*m.Fz(z), m.Fz(z)], 1); dP = np.stack([np.zeros_like(z), np.ones_like(z), m.Fz(z) - z*(-m.k*z + m.a), -m.k*z + m.a], 1)
    SP, SdP = P @ S.T, dP @ S.T
    fP, hP = np.einsum('ij,ij->i', f, SP), np.einsum('ij,ij->i', h, SP)
    tau = np.conj(fP/hP); w = fP - tau*hP
    em = 1j*np.einsum('ij,ij->i', np.conj(P), SP); Kz = -(1j*np.einsum('ij,ij->i', np.conj(P), SdP))/em
    Dz = (np.einsum('ij,ij->i', f, SdP) - tau*np.einsum('ij,ij->i', h, SdP)) + w*Kz
    return tau, Dz, w, em.real

def solve_batch(m, f, h, z0, iters=40, eps=1e-7):
    """Newton in (Re z, Im z) with a 2x2 finite-difference Jacobian, all rows together."""
    z = z0.astype(complex).copy()
    for _ in range(iters):
        _, g, _, _ = _batch(m, z, f, h); gx = _batch(m, z + eps, f, h)[1]; gy = _batch(m, z + 1j*eps, f, h)[1]
        a, b, c, d = (gx - g).real/eps, (gy - g).real/eps, (gx - g).imag/eps, (gy - g).imag/eps; det = a*d - b*c
        det = np.where(np.abs(det) < 1e-300, 1e-300, det); dx = (d*g.real - b*g.imag)/det; dy = (-c*g.real + a*g.imag)/det
        step = dx + 1j*dy; step = np.where(np.abs(step) > 0.5, 0.5*step/np.abs(step), step); z = z - step
    tau, g, w, em = _batch(m, z, f, h); Dt = -np.einsum('ij,ij->i', h, P_(m, z) @ S.T) - w/(tau - np.conj(tau))
    res = np.maximum(np.abs(g), np.abs(Dt)); ok = (res < 1e-8) & (tau.imag > 0) & (em > 0)
    return z, tau, np.abs(w)/np.sqrt(np.where(em > 0, em, np.inf)), res, ok

def P_(m, z): return np.stack([np.ones_like(z), z, 2*m.F(z) - z*m.Fz(z), m.Fz(z)], 1)

def teeth_fast():
    """the fast solver must find vacua that the slow one confirms (same model, |DW| < 1e-8 checked by the slow DW)"""
    m = Model(5, 50, -200); rng = np.random.default_rng(7); f = rng.integers(-8, 9, (4000, 4)).astype(float); h = rng.integers(-8, 9, (4000, 4)).astype(float)
    tp = np.einsum('ij,ij->i', h, f @ S.T); keep = (tp > 0) & (tp <= 60); f, h = f[keep], h[keep]
    z0 = rng.uniform(-0.5, 0.5, len(f)) + 1j*rng.uniform(0.8, 2.5, len(f)); z, tau, W0, res, ok = solve_batch(m, f, h, z0)
    chk = [max(abs(x) for x in m.DW(z[i], tau[i], f[i], h[i])) for i in np.nonzero(ok)[0][:20]]
    return bool(ok.sum() > 0 and max(chk or [1]) < 1e-8), dict(rows=len(f), vacua=int(ok.sum()), slow_check_worst=max(chk or [None]))

# ---- C376: the opposite turn (z -> -conj z, tau -> -conj tau): find the integer period map P with Pi(-conj z) = P conj(Pi(z)) and carry the fluxes across
def cp_map(m):
    zs = [0.3 + 1.7j, -0.4 + 2.2j, 0.9 + 1.1j, 0.1 + 3.0j, 0.7 + 2.6j]
    A = np.array([np.conj(m.Pi(z)) for z in zs]); B = np.array([m.Pi(-np.conj(z)) for z in zs]); P = np.linalg.lstsq(A, B, rcond=None)[0].T.real
    return np.round(P) if np.allclose(P, np.round(P), atol=1e-9) else None
def cp_partner(m, f, h, z, tau):
    """W'(z') = conj W(z) needs f'^T S P = f^T S and h'^T S P = -h^T S (tau' = -conj tau)"""
    P = cp_map(m); SP = S @ P
    f2 = np.linalg.solve(SP.T, S.T @ f); h2 = np.linalg.solve(SP.T, -(S.T @ h))
    return f2, h2, -np.conj(z), -np.conj(tau)
def cp_teeth():
    m = Model(5, 50, -200); rng = np.random.default_rng(376); starts = [(x + 1j*y, u + 1j*v) for x in (-0.4, 0.2) for y in (1.2, 2.5) for u in (0.0, 0.5) for v in (3, 8)]
    for _ in range(4000):
        f, h = rng.integers(-8, 9, 4).astype(float), rng.integers(-8, 9, 4).astype(float)
        if not 0 < tadpole(f, h) <= 60: continue
        sol = m.solve(f, h, starts)
        if sol: break
    v = sol[0]; f2, h2, z2, t2 = cp_partner(m, f, h, v['z'], v['tau'])
    integral = np.allclose(f2, np.round(f2)) and np.allclose(h2, np.round(h2)); d = m.DW(z2, t2, f2, h2)
    W2 = abs(m.W(z2, t2, f2, h2))/math.sqrt(m.eK(z2))
    ok = integral and max(abs(d[0]), abs(d[1])) < 1e-8 and abs(W2 - v['W0']) < 1e-9*max(1, v['W0']) and abs(tadpole(f2, h2) - tadpole(f, h)) < 1e-9
    return ok, dict(integral_fluxes=integral, residual=max(abs(d[0]), abs(d[1])), W0=(v['W0'], W2), tadpole=(tadpole(f, h), tadpole(f2, h2)))
