"""D2437: n_s and r with the copy and the coupling-switched racetrack in (two fields), against the same code without them.
Model = tools/bridge/two_field_feedback.py's (D2433), with switches: push+copy on/off, racetrack on/off. n_s and r from the Hubble-flow parameters
along the ACTUAL trajectory: eps1 = (1/2)|p|^2, eps2 = d ln eps1 / dN, n_s - 1 = -2 eps1 - eps2, r = 16 eps1, at N* = 50 and 55 e-folds before eps = 1.
Adiabatic part only: isocurvature transfer between the two fields is NOT computed (disclosed)."""
import numpy as np, json, time
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
src = open('tools/bridge/two_object_handover.py').read().split("\nout={'path'")[0]
ns = {}; exec(src, ns)
Fline, FT, dFT, SSTAR, K0, Nsg, usg, X = ns['Fline'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0'], ns['Ns'], ns['us'], ns['X']
ug = np.linspace(usg[0] - 0.3, np.log(80.0), 3000); FSu = CubicSpline(ug, [Fline(X, np.exp(v)) for v in ug])
YE = float(np.exp(usg[0])); U62 = float(np.interp(min(62.0, Nsg[-1]), Nsg, usg)); R2, R3 = np.sqrt(2.0), np.sqrt(1.5)
def run(copy, rt, ak=1.0, h=0.1, K=K0):
    hh = h if copy else 0.0; pc = 1.0 if copy else 0.0
    R = (lambda u: float(np.exp(-ak * (np.exp(u) - YE)))) if rt else (lambda u: 0.0)
    dR = (lambda u: -ak * np.exp(u) * R(u)) if rt else (lambda u: 0.0)
    def V(u, s): f = float(FSu(u)); return f + pc * f * s**-3 + hh * FT(s) + R(u) * K * (s - SSTAR)**2
    def grad(u, s):
        f, fp = float(FSu(u)), float(FSu(u, 1))
        Vu = fp * (1 + pc * s**-3) + dR(u) * K * (s - SSTAR)**2
        Vs = -3 * pc * f * s**-4 + hh * dFT(s) + 2 * R(u) * K * (s - SSTAR)
        return Vu * R2, Vs * s / R3
    if copy or rt:
        f0 = float(FSu(U62)); s0 = minimize_scalar(lambda s: pc * f0 * s**-3 + hh * FT(s) + R(U62) * K * (s - SSTAR)**2, bounds=(1.01, 40), method='bounded').x
    else: s0 = SSTAR
    def rhs(N, Y):
        x, z, px, pz = Y; u, s = R2 * x, np.exp(z / R3); eps = 0.5 * (px * px + pz * pz)
        H2 = V(u, s) / (3 - min(eps, 2.99)); gx, gz = grad(u, s)
        return [px, pz, -(3 - eps) * px - gx / H2, -(3 - eps) * pz - gz / H2]
    def end(N, Y): return 0.5 * (Y[2]**2 + Y[3]**2) - 1.0
    end.terminal = True; end.direction = 1
    gx0, _ = grad(U62, s0); px0 = -gx0 / V(U62, s0)
    sol = solve_ivp(rhs, [0, 200], [U62 / R2, R3 * np.log(s0), px0, 0.0], method='Radau', rtol=1e-9, atol=1e-12, max_step=0.05, dense_output=True, events=[end])
    Ne = sol.t_events[0][0]; out = dict(copy=copy, racetrack=rt, a_kappa=ak if rt else None, efolds_total=float(Ne), status=int(sol.status))
    def eps1(N): Y = sol.sol(N); return 0.5 * (Y[2]**2 + Y[3]**2)
    for Nst in (50.0, 55.0):
        N = Ne - Nst
        if N < 0.5: out[f'N{int(Nst)}'] = 'not reached (run shorter than N*)'; continue
        d = 1e-3; e1 = eps1(N); e2 = (np.log(eps1(N + d)) - np.log(eps1(N - d))) / (2 * d)
        Y = sol.sol(N); out[f'N{int(Nst)}'] = dict(n_s=float(1 - 2 * e1 - e2), r=float(16 * e1), y=float(np.exp(R2 * Y[0])), s=float(np.exp(Y[1] / R3)),
                                                   size_share_of_motion=float(Y[3]**2 / (Y[2]**2 + Y[3]**2)))
    return out
res = {}
for name, c, r in (('control', False, False), ('copy_only', True, False), ('copy_plus_racetrack_ak1', True, True)):
    t0 = time.time(); o = run(c, r); o['seconds'] = time.time() - t0; res[name] = o; print(name, o, flush=True)
    json.dump(res, open('field_tests/results/d2437_two_field_ns_r.json', 'w'), indent=1, default=float)
