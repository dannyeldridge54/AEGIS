"""C313 the braid (Danny 13:20-13:21): the dark-energy thread as a two-axis field - left-right (x) and up-down (y) breathing from the centre - so its
path in field space can wind (a helix in time). Built on thread.py's potential (C136): V(r) = V_L (1 - A e^(-beta r)), beta = 2 sqrt 2, plus an
optional Z3 vortex term V -> V (1 + eps cos 3 theta). Toggles: kick (angular velocity at the start), theta0, eps (vortex), strands (1 = plain thread).
Control: kick = 0, eps = 0 must reproduce thread.run exactly (the braid collapses to the single strand).
  python braid.py   -> teeth + scan -> cloud_runs/C313_braid.json"""
import math, json, functools, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
A_, BETA = 7.30, 2*math.sqrt(2)

def run(amp, Om, Or, VL, kick=0.0, theta0=0.0, eps=0.0, beta=BETA, n=300):
    r0 = math.log(A_/amp)/beta; x0, y0 = r0*math.cos(theta0), r0*math.sin(theta0)
    def V(x, y):
        r = math.hypot(x, y); th = math.atan2(y, x); return VL*(1 - A_*math.exp(-beta*r))*(1 + eps*math.cos(3*th))
    def dV(x, y):
        r = max(math.hypot(x, y), 1e-12); th = math.atan2(y, x); Vr = VL*(1 - A_*math.exp(-beta*r)); dVr = VL*A_*beta*math.exp(-beta*r)
        ang = 1 + eps*math.cos(3*th); dang = -3*eps*math.sin(3*th)   # d/dtheta
        gx = dVr*ang*x/r - Vr*dang*y/r**2; gy = dVr*ang*y/r + Vr*dang*x/r**2; return gx, gy
    def rhs(N, s):
        x, y, dx, dy = s; a = math.exp(N); rm, rr = 3*Om*a**-3, 3*Or*a**-4; k2 = dx*dx + dy*dy; H2 = (rm + rr + V(x, y))/(3 - k2/2)
        dlnH = -(rm + 4/3*rr + H2*k2)/(2*H2); gx, gy = dV(x, y); return [dx, dy, -(3 + dlnH)*dx - gx/H2, -(3 + dlnH)*dy - gy/H2]
    Ns = np.linspace(math.log(1e-3), 0, n)
    s = solve_ivp(rhs, (Ns[0], 0), [x0, y0, -kick*math.sin(theta0), kick*math.cos(theta0)], t_eval=Ns, rtol=1e-8, atol=1e-10, method='LSODA')
    if s.status != 0 or s.y.shape[1] != n: return dict(H20=float('nan'), failed=True)
    x, y, dx, dy = s.y; a = np.exp(Ns); rm, rr = 3*Om*a**-3, 3*Or*a**-4; Vv = np.array([V(p, q) for p, q in zip(x, y)]); k2 = dx*dx + dy*dy
    H2 = (rm + rr + Vv)/(3 - k2/2); rho = H2*k2/2 + Vv; w = (H2*k2/2 - Vv)/rho
    turns = float(np.sum(np.abs(np.diff(np.unwrap(np.arctan2(y, x)))))/(2*math.pi))
    return dict(a=a, w=w, H20=H2[-1], viable=bool(Vv.min() > 0), turns=turns)

@functools.lru_cache(maxsize=4096)
def solve(amp, Om, Or, kick=0.0, theta0=0.0, eps=0.0):
    """shoot V_L for a flat universe today (H0 = 1); returns (w0, wa) read like thread.E_of (CPL-equivalent at a = 0.5), viability and windings"""
    f = lambda VL: run(amp, Om, Or, VL, kick, theta0, eps, n=120)['H20'] - 1.0
    base = 3*(1 - Om - Or); grid = [base*x for x in np.geomspace(0.6, 6, 24)]; prev = None
    for g in grid:
        v = f(g)
        if prev is not None and prev[1] == prev[1] and v == v and prev[1]*v < 0:
            VL = brentq(f, prev[0], g, xtol=1e-9); r = run(amp, Om, Or, VL, kick, theta0, eps); i = int(np.argmin(abs(r['a'] - 0.5)))
            return dict(w0=float(r['w'][-1]), wa=float((r['w'][i] - r['w'][-1])/0.5), viable=r['viable'], turns=r['turns'])
        prev = (g, v)
    return None

def teeth(Om=0.1402/0.688**2, Or=2.469e-5*(1 + 0.2271*3.046)/0.688**2):
    import thread as T
    _, ref = T.E_of(0.15, Om, Or); b = solve(0.15, Om, Or)
    ok1 = abs(b['w0'] - ref['w0']) < 2e-3 and abs(b['wa'] - ref['wa_eff']) < 5e-3   # braid with no kick and no vortex = the single thread
    c = solve(0.15, Om, Or, 0.0, 1.1, 0.0); ok2 = abs(c['w0'] - b['w0']) < 2e-3          # rotating the start angle changes nothing without a vortex (symmetry)
    l = solve(1e-8, Om, Or); ok3 = abs(l['w0'] + 1) < 1e-4                              # amp -> 0: LCDM
    return ok1 and ok2 and ok3, dict(single=(round(b['w0'], 4), round(b['wa'], 4)), thread=(round(ref['w0'], 4), round(ref['wa_eff'], 4)), rotated=round(c['w0'], 4), lcdm=round(l['w0'], 6))

if __name__ == '__main__':
    import time; t = time.time(); Om, Or = 0.1402/0.688**2, 2.469e-5*(1 + 0.2271*3.046)/0.688**2
    ok, d = teeth(); print('teeth', ok, d, round(time.time() - t, 1), 's', flush=True)
    rows = []
    for amp in (0.15, 0.17, 0.18, 0.19, 0.2):
        for kick in (0.0, 0.3, 1.0, 3.0):
            for eps in (0.0, 0.3, 0.6):
                try: r = solve(amp, Om, Or, kick, 0.5, eps)
                except Exception: r = None
                if r: rows.append(dict(amp=amp, kick=kick, eps=eps, **r, d=math.hypot((r['w0'] + 0.794)/0.06, (r['wa'] + 0.792)/0.25)))
    best = min(rows, key=lambda r: r['d']) if rows else None
    json.dump(dict(teeth=dict(ok=ok, **d), rows=rows, best=best, seconds=round(time.time() - t, 1)), open('cloud_runs/C313_braid.json', 'w'), indent=1)
    print('best', best); print('kick effect at amp 0.3, eps 0:', [(r['kick'], round(r['w0'], 3), round(r['wa'], 3), round(r['turns'], 3)) for r in rows if r['amp'] == 0.18 and r['eps'] == 0.0])
    print('seconds', round(time.time() - t, 1))
