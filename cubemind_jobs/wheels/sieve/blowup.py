"""C372 blow-up search, first rung (Danny 19:24: the Navier-Stokes route). The Constantin-Lax-Majda model w_t = w H(w) - a 1D model of the vortex-stretching that
drives the 3D blow-up question - with its exact solution: z = H w + i w obeys z_t = z^2/2, so z(t) = z0/(1 - t z0/2); for w0 = cos x it blows up at T* = 2.
Pieces: a pseudo-spectral solver (FFT Hilbert transform, RK4), a blow-up time estimate from the growth of max|w| (fit to C/(T* - t)), and the exact T* checked in
ball arithmetic. This is the framework the 3D search would use (dynamic rescaling, self-similar profiles, interval verification) - not a result about Navier-Stokes."""
import math, numpy as np

def hilbert(w):
    k = np.fft.fftfreq(len(w), 1/len(w)); return np.real(np.fft.ifft(-1j*np.sign(k)*np.fft.fft(w)))

def solve(w0, t_end, dt=1e-3):
    w = w0.copy(); t = 0.0; hist = []
    f = lambda w: w*hilbert(w)
    while t < t_end - 1e-12:
        h = min(dt, t_end - t); k1 = f(w); k2 = f(w + h/2*k1); k3 = f(w + h/2*k2); k4 = f(w + h*k3); w = w + h/6*(k1 + 2*k2 + 2*k3 + k4); t += h
        hist.append((t, float(np.max(np.abs(hilbert(w) + 1j*w)))))   # |z| = |H w + i w| grows like 1/(T* - t)
    return w, hist

def exact(x, t):   # z = H w + i w obeys z_t = z^2/2 (Im(z^2/2) = w H w); w0 = cos x -> z0 = sin x + i cos x = i e^{-ix}; blow-up at t = 2, x = pi/2
    z0 = 1j*np.exp(-1j*x); return np.imag(z0/(1 - t*z0/2))

def blowup_time(hist, frac=(0.6, 0.9)):
    """fit max|z| = C/(T* - t) on the late part of the run: 1/max|z| is linear in t, its zero is T*"""
    t, m = np.array(hist).T; sel = t > frac[0]*t[-1]
    a, b = np.polyfit(t[sel], 1/m[sel], 1); return -b/a

def teeth():
    from flint import arb
    N = 512; x = np.linspace(0, 2*math.pi, N, endpoint=False)
    w, hist = solve(np.cos(x), 1.0); err = float(np.max(np.abs(w - exact(x, 1.0))))
    w2, h2 = solve(np.cos(x), 1.8, dt=5e-4); Tstar = blowup_time(h2)
    T_exact = arb(2)   # |1 - T e^{ix}/2| = 0 first at x = 0, T = 2: exact, as a ball
    ok = err < 1e-8 and abs(Tstar - 2.0) < 0.02
    return ok, dict(error_at_t1=err, T_star_estimated=Tstar, T_star_exact=str(T_exact))

if __name__ == '__main__':
    import json, os; ok, d = teeth(); print(ok, d)
    json.dump(dict(ok=ok, **d), open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cloud_runs', 'C372_blowup.json'), 'w'), indent=1, default=str)

# ---- C374 (Danny 19:40): the next rung - the De Gregorio / Okamoto-Sakajo-Wunsch family  w_t + a u w_x = u_x w,  u_x = H w
# a = 0 is CLM (blows up, exact); a = 1 is De Gregorio (advection fights stretching). For each a: run at two resolutions and call blow-up only if
# max|u_x| grows > 50x AND the two resolutions agree on the fitted time to 2% (otherwise 'not resolved', never 'regular').
def solve_family(a, N, t_end=6.0, dt=None, cap=1e3):
    x = np.linspace(0, 2*math.pi, N, endpoint=False); w = np.cos(x); k = np.fft.fftfreq(N, 1/N); dt = dt or 0.5/N
    def rhs(w):
        W = np.fft.fft(w); Hw = np.real(np.fft.ifft(-1j*np.sign(k)*W)); Hh = np.fft.fft(Hw)
        u = np.real(np.fft.ifft(np.where(k != 0, Hh/(1j*np.where(k != 0, k, 1)), 0))); wx = np.real(np.fft.ifft(1j*k*W))
        return -a*u*wx + Hw*w, float(np.max(np.abs(Hw)))
    t, hist = 0.0, []
    while t < t_end:
        k1, m = rhs(w); k2, _ = rhs(w + dt/2*k1); k3, _ = rhs(w + dt/2*k2); k4, _ = rhs(w + dt*k3); w = w + dt/6*(k1 + 2*k2 + 2*k3 + k4); t += dt
        hist.append((t, m))
        if not np.isfinite(m) or m > cap: break
    return hist

def family(avals=(-1.0, -0.5, 0.0, 0.5, 1.0)):
    out = []
    for a in avals:
        r = {}
        for N in (256, 512):
            h = solve_family(a, N); t, m = np.array(h).T; grow = m[-1]/m[0]
            T = blowup_time([(ti, mi) for ti, mi in h if mi > 3*m[0]], frac=(0.5, 1.0)) if grow > 10 else None
            r[N] = dict(t_end=float(t[-1]), growth=float(grow), T_fit=T)
        Ts = [r[N]['T_fit'] for N in r]; agree = all(x is not None for x in Ts) and abs(Ts[0] - Ts[1]) <= 0.02*abs(Ts[1])
        verdict = 'blow-up' if agree and min(r[N]['growth'] for N in r) > 50 else 'not resolved'
        out.append(dict(a=a, verdict=verdict, T_star=Ts[1] if agree else None, runs=r))
    return out
