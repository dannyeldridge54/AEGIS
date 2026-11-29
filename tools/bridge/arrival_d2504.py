"""D2504: hold switched on at the wall (arrival at rho), followed past the end of inflation (PREREG_D2504)."""
import json, math, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
src = open('tools/bridge/two_field_ns_r.py').read().split("\nres = {}")[0]
ns = {'__name__': 'm'}; exec(src, ns)
Fline, X, FT, dFT, SSTAR, K, U62 = ns['Fline'], ns['X'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0'], ns['U62']
ug = np.linspace(math.log(0.75), math.log(80.0), 4000); FSu = CubicSpline(ug, [Fline(X, math.exp(v)) for v in ug])
R2, R3 = math.sqrt(2.0), math.sqrt(1.5); h = 0.1; YW, WW = 1.0, 0.05
W = lambda y: 0.5*(1 + math.tanh((YW - y)/WW)); dW = lambda y: 0.0 if abs((YW - y)/WW) > 300 else -0.5/WW/math.cosh((YW - y)/WW)**2
def V(u, s): y = math.exp(u); f = float(FSu(u)); return f + f*s**-3 + h*FT(s) + W(y)*K*(s - SSTAR)**2
def grad(u, s):
    y = math.exp(u); f, fp = float(FSu(u)), float(FSu(u, 1))
    Vu = fp*(1 + s**-3) + dW(y)*y*K*(s - SSTAR)**2
    Vs = -3*f*s**-4 + h*dFT(s) + 2*W(y)*K*(s - SSTAR)
    return Vu*R2, Vs*s/R3
from scipy.optimize import minimize_scalar
f0 = float(FSu(U62)); s0 = minimize_scalar(lambda s: f0*s**-3 + h*FT(s), bounds=(1.01, 40), method='bounded').x
def rhs(N, Y):
    x, z, px, pz = Y; u, s = R2*x, math.exp(z/R3); eps = 0.5*(px*px + pz*pz)
    H2 = max(V(u, s), 1e-300)/(3 - min(eps, 2.99)); gx, gz = grad(u, s)
    return [px, pz, -(3 - eps)*px - gx/H2, -(3 - eps)*pz - gz/H2]
gx0, _ = grad(U62, s0); px0 = -gx0/V(U62, s0)
def end(N, Y): return 0.5*(Y[2]**2 + Y[3]**2) - 1.0
end.direction = 1
t0 = time.time(); out = {}
try:
    sol = solve_ivp(rhs, [0, 300], [U62/R2, R3*math.log(s0), px0, 0.0], method='Radau', rtol=1e-8, atol=1e-11, max_step=0.05, dense_output=True, events=[end])
    Ne = float(sol.t_events[0][0]) if len(sol.t_events[0]) else None
    out = dict(status=int(sol.status), N_end=Ne, t_last=float(sol.t[-1]), seconds=time.time() - t0)
    if Ne is not None and sol.t[-1] >= Ne + 6:
        yv = lambda N: math.exp(R2*sol.sol(N)[0]); sv = lambda N: math.exp(sol.sol(N)[1]/R3)
        out['track'] = {f'+{k}': dict(y=yv(Ne + k), s=sv(Ne + k)) for k in (0, 2, 4, 6)}
        grid = np.linspace(Ne, Ne + 6, 2000); ys = [yv(N) for N in grid]
        out['min_y'] = float(min(ys)); last = [yv(N) for N in np.linspace(Ne + 5, Ne + 6, 200)]
        out['settles'] = bool(all(abs(y/0.8660254 - 1) < 0.05 for y in last)); out['miss'] = sv(Ne + 6)/SSTAR - 1
        out['verdict'] = ('PASS' if abs(out['miss']) < 0.01 else 'DRIFT') if out['settles'] else 'NO-SETTLE'
    else: out['verdict'] = 'VOID'
except Exception as e:
    out = dict(verdict='VOID', error=str(e)[:300])
json.dump(out, open('field_tests/results/d2504_arrival.json', 'w'), indent=1, default=float); print(json.dumps(out, default=float, indent=1))
