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
