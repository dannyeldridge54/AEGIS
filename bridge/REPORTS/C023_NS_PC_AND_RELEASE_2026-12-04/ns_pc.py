"""C441 NS blow-up SEARCH (PREREG_C441_NS_PC) - build here, run on the PC. A numerical signal is not a counterexample; a Clay counterexample needs a rigorous
computer-assisted proof of finite-time blow-up. 3D incompressible Navier-Stokes, 2pi-periodic box, real FFTs, 2/3 dealiasing, RK4, adaptive dt, float64.
Usage:  python ns_pc.py teeth
        python ns_pc.py run --N 256 --nu 0.000625 --ic tg|tubes --tmax 10 [--resume]"""
import os, sys, json, math, time, argparse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
try:
    import pyfftw.interfaces.numpy_fft as FFT; import pyfftw; pyfftw.interfaces.cache.enable(); _THREADS = os.cpu_count()
except Exception:
    FFT = np.fft; _THREADS = None

def rfftn(a): return FFT.rfftn(a, axes=(-3, -2, -1), **({'threads': _THREADS} if _THREADS else {}))
def irfftn(a, N): return FFT.irfftn(a, s=(N, N, N), axes=(-3, -2, -1), **({'threads': _THREADS} if _THREADS else {}))

class Grid:
    def __init__(s, N):
        s.N = N; k = np.fft.fftfreq(N, 1/N); kz = np.fft.rfftfreq(N, 1/N)
        s.K = np.array(np.meshgrid(k, k, kz, indexing='ij')); s.K2 = (s.K**2).sum(0); s.K2i = np.where(s.K2 == 0, 1, s.K2)
        km = N//3; s.mask = (np.abs(s.K[0]) < km) & (np.abs(s.K[1]) < km) & (np.abs(s.K[2]) < km); s.kmax = km
        s.shell = np.sqrt(s.K2).astype(int); s.w = np.where((s.K[2] == 0) | (s.K[2] == N//2), 1.0, 2.0)   # rfft weights
    def proj(s, F): return F - s.K*((s.K*F).sum(0)/s.K2i)
    def curl(s, U): return 1j*np.cross(s.K, U, axis=0)
    def phys(s, U): return irfftn(U, s.N)

def mem_estimate_gb(N): return 10*3*N*N*(N//2 + 1)*16/1e9 + 4*3*N**3*8/1e9

def initial(g, ic='tg', d=0.8, r=0.35, delta=0.2):
    N = g.N; x = np.arange(N)*2*np.pi/N; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
    if ic == 'tg':
        u = np.array([np.sin(X)*np.cos(Y)*np.cos(Z), -np.cos(X)*np.sin(Y)*np.cos(Z), 0*X]); return g.proj(rfftn(u))
    # antiparallel vortex tubes along x at y = pi +- d (perturbed by delta cos x), z = pi; vorticity -> velocity by Biot-Savart in Fourier space
    yc = np.pi + d + delta*np.cos(X); yc2 = np.pi - d - delta*np.cos(X)
    wx = np.exp(-((Y - yc)**2 + (Z - np.pi)**2)/r**2) - np.exp(-((Y - yc2)**2 + (Z - np.pi)**2)/r**2)
    W = g.proj(rfftn(np.array([wx, 0*X, 0*X]))); U = 1j*np.cross(g.K, W, axis=0)/g.K2i; U[:, 0, 0, 0] = 0
    return g.proj(U)

def rhs(g, U, nu):
    u = g.phys(U); w = g.phys(g.curl(U)); N_ = rfftn(np.cross(u, w, axis=0))*g.mask
    return g.proj(N_) - nu*g.K2*U, u, w

def diagnostics(g, U, u=None, w=None):
    u = g.phys(U) if u is None else u; w = g.phys(g.curl(U)) if w is None else w
    E = 0.5*float((u**2).sum(0).mean()); Om = 0.5*float((w**2).sum(0).mean()); wmax = float(np.sqrt((w**2).sum(0)).max())
    Ek = np.bincount(g.shell.ravel(), weights=(g.w*(np.abs(U)**2).sum(0)).ravel())[:g.kmax + 1]; Ok = Ek*np.arange(len(Ek))**2
    return dict(E=E, Omega=Om, w_max=wmax, tail=float(Ok[-1]/max(Ok.max(), 1e-300)), umax=float(np.sqrt((u**2).sum(0)).max()))

def step(g, U, nu, dt):
    a, _, _ = rhs(g, U, nu); b, _, _ = rhs(g, U + 0.5*dt*a, nu); c, _, _ = rhs(g, U + 0.5*dt*b, nu); d, _, _ = rhs(g, U + dt*c, nu)
    return U + dt/6*(a + 2*b + 2*c + d)

def run(N=128, nu=1/1600, ic='tg', tmax=10.0, cfl=0.5, tag=None, resume=False):
    tag = tag or f'C441_ns_{ic}_N{N}_nu{nu:.2e}'; P = os.path.join(HERE, 'cloud_runs', tag + '_progress.json'); CK = os.path.join(HERE, 'cloud_runs', tag + '_ckpt.npz')
    try:
        import psutil; free = psutil.virtual_memory().available/1e9
    except Exception: free = None
    need = mem_estimate_gb(N)
    if free is not None and need > 0.8*free: raise SystemExit(f'refused: needs ~{need:.1f} GB, free {free:.1f} GB')
    g = Grid(N); dx = 2*np.pi/N
    if resume and os.path.exists(CK): z = np.load(CK); U = z['U']; t = float(z['t']); log = json.load(open(P))['log']
    else: U = initial(g, ic); t = 0.0; log = []
    nxt = t; nck = t + 0.5; t0 = time.time()
    while t < tmax:
        D = diagnostics(g, U)
        if t >= nxt - 1e-12:
            log.append(dict(t=t, **D)); nxt += 0.05
            json.dump(dict(N=N, nu=nu, ic=ic, t=t, wall_s=round(time.time() - t0), resolved=D['tail'] < 1e-6, last=D, log=log), open(P, 'w'))
        dt = min(cfl*dx/max(D['umax'], 1e-12), 2.5/(nu*g.K2.max()), nxt - t + 1e-12, tmax - t)
        U = step(g, U, nu, dt); t += dt
        if not np.isfinite(U).all(): log.append(dict(t=t, event='non-finite: numerical breakdown (not a blow-up proof)')); break
        if t >= nck: np.savez(CK, U=U, t=t); nck += 0.5
    json.dump(dict(N=N, nu=nu, ic=ic, t=t, wall_s=round(time.time() - t0), done=True, log=log, verdict=signal(log)), open(P, 'w'), indent=1)
    return P

def signal(log):
    """the locked rule: inside the resolved window, A/(T*-t) vs A e^{bt} vs cubic (BIC > 2); T* reported (stability across N is checked by comparing runs)"""
    from scipy.optimize import least_squares
    pts = [(r['t'], r['w_max']) for r in log if 'w_max' in r and r['tail'] < 1e-6 and r['t'] > 0.5]
    if len(pts) < 12: return dict(verdict='too few resolved points', n=len(pts))
    t = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts]); n = len(t)
    def bic(r, k): return n*math.log(max(float(r @ r)/n, 1e-300)) + k*math.log(n)
    X = np.column_stack([t**i for i in range(4)]); c, *_ = np.linalg.lstsq(X, y, rcond=None); bc = bic(y - X @ c, 4)
    R1 = least_squares(lambda p: p[0]/np.maximum(p[1] - t, 1e-6) - y, [y[-1]*0.5, t[-1] + 0.5]); b1 = bic(R1.fun, 2)
    R2 = least_squares(lambda p: p[0]*np.exp(p[1]*t) - y, [y[0], 0.5]); b2 = bic(R2.fun, 2)
    pref = 'blowup' if b1 < min(b2, bc) - 2 else ('exponential' if b2 < min(b1, bc) - 2 else 'none')
    return dict(n=n, bic=dict(blowup=b1, exponential=b2, cubic=bc), preferred=pref, T_star=float(R1.x[1]) if pref == 'blowup' else None,
                verdict='blow-up SIGNAL (needs N-doubling stability, then a rigorous proof)' if pref == 'blowup' else 'no signal')

def teeth(N=32, nu=1/1600):
    g = Grid(N); U = initial(g, 'tg'); div = float(np.abs((g.K*U).sum(0)).max())
    r, u, w = rhs(g, U, nu); dEdt = float((u*g.phys(r)).sum(0).mean()); t_dE = abs(dEdt/(-0.75*nu) - 1) < 1e-6
    D0 = diagnostics(g, U); t_E = abs(D0['E'] - 0.125) < 1e-12 and abs(D0['Omega'] - 0.375) < 1e-12
    def adv(dt, T=0.1):
        V = U.copy()
        for _ in range(int(round(T/dt))): V = step(g, V, nu, dt)
        return V
    a, b, c = adv(0.02), adv(0.01), adv(0.005); ratio = float(np.abs(a - c).max()/max(np.abs(b - c).max(), 1e-300))
    t_rk = 10 < ratio < 25   # (e(dt) - e(dt/4)) / (e(dt/2) - e(dt/4)) -> (16 - 1)/(1 - 1/16)... ~ 16 for 4th order
    Es = [diagnostics(g, V)['E'] for V in (U, b)]; t_mono = Es[1] <= Es[0]
    Ut = initial(g, 'tubes'); t_tubes = float(np.abs((g.K*Ut).sum(0)).max()) < 1e-10 and np.isfinite(Ut).all()
    res = dict(div=(div < 1e-12, div), dEdt=(t_dE, dEdt), E_Omega=(t_E, D0['E'], D0['Omega']), rk4_order=(t_rk, ratio), energy_down=(t_mono, Es), tubes=(t_tubes,), fft='pyfftw' if _THREADS else 'numpy')
    return all(v[0] for k, v in res.items() if k != 'fft'), res

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--N', type=int, default=128); ap.add_argument('--nu', type=float, default=1/1600)
    ap.add_argument('--ic', default='tg'); ap.add_argument('--tmax', type=float, default=10.0); ap.add_argument('--resume', action='store_true'); A = ap.parse_args()
    if A.cmd == 'teeth': print(teeth())
    else: print(run(A.N, A.nu, A.ic, A.tmax, resume=A.resume))
