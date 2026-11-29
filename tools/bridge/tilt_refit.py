"""D2452: refit the tilt C with the copy + racetrack in (two fields, a kappa = 3), so that n_s at N* = 50 returns to the v5 target 0.97065;
compare with the same refit on the single-field control. V = F_S(u) [1 + C (E(y) - E_rho)] + copy + racetrack (D2437's model otherwise).
Reported: C_fit, n_s, r, running (alpha = d n_s / d ln k = -d n_s / dN*) at N* = 50 and 55, for both cases. FITTED, not predicted."""
import numpy as np, json, time
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
src = open('tools/bridge/two_object_handover.py').read().split("\nout={'path'")[0]
ns = {}; exec(src, ns)
Fline, E2, FT, dFT, SSTAR, K0, Nsg, usg, X = ns['Fline'], ns['E2'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0'], ns['Ns'], ns['us'], ns['X']
ug = np.linspace(usg[0] - 0.3, np.log(80.0), 3000)
FSu = CubicSpline(ug, [Fline(X, np.exp(v)) for v in ug]); ERHO = float(E2(0.5, np.sqrt(3) / 2))
EU = CubicSpline(ug, [float(E2(X, np.exp(v))) - ERHO for v in ug])
YE = float(np.exp(usg[0])); U62 = float(np.interp(min(62.0, Nsg[-1]), Nsg, usg)); R2, R3 = np.sqrt(2.0), np.sqrt(1.5)
TARGET = 0.97065
def run(C, copy, rt, ak=3.0, h=0.1, K=K0, Ustart=None):
    hh = h if copy else 0.0; pc = 1.0 if copy else 0.0
    R = (lambda u: float(np.exp(-ak * (np.exp(u) - YE)))) if rt else (lambda u: 0.0)
    dR = (lambda u: -ak * np.exp(u) * R(u)) if rt else (lambda u: 0.0)
    T = lambda u: 1.0 + C * float(EU(u)); dT = lambda u: C * float(EU(u, 1))
    def V(u, s): f = float(FSu(u)) * T(u); return f + pc * f * s**-3 + hh * FT(s) + R(u) * K * (s - SSTAR)**2
    def grad(u, s):
        f = float(FSu(u)) * T(u); fp = float(FSu(u, 1)) * T(u) + float(FSu(u)) * dT(u)
        Vu = fp * (1 + pc * s**-3) + dR(u) * K * (s - SSTAR)**2
        Vs = -3 * pc * f * s**-4 + hh * dFT(s) + 2 * R(u) * K * (s - SSTAR)
        return Vu * R2, Vs * s / R3
    u0 = Ustart or U62
    if copy or rt:
        f0 = float(FSu(u0)) * T(u0); s0 = minimize_scalar(lambda s: pc * f0 * s**-3 + hh * FT(s) + R(u0) * K * (s - SSTAR)**2, bounds=(1.01, 40), method='bounded').x
    else: s0 = SSTAR
    def rhs(N, Y):
        x, z, px, pz = Y; u, s = R2 * x, np.exp(z / R3); eps = 0.5 * (px * px + pz * pz)
        H2 = V(u, s) / (3 - min(eps, 2.99)); gx, gz = grad(u, s)
        return [px, pz, -(3 - eps) * px - gx / H2, -(3 - eps) * pz - gz / H2]
    def end(N, Y): return 0.5 * (Y[2]**2 + Y[3]**2) - 1.0
    end.terminal = True; end.direction = 1
    gx0, _ = grad(u0, s0); px0 = -gx0 / V(u0, s0)
    sol = solve_ivp(rhs, [0, 300], [u0 / R2, R3 * np.log(s0), px0, 0.0], method='Radau', rtol=1e-9, atol=1e-12, max_step=0.05, dense_output=True, events=[end])
    Ne = sol.t_events[0][0]
    def eps1(N): Y = sol.sol(N); return 0.5 * (Y[2]**2 + Y[3]**2)
    def ns_r(Nst):
        N = Ne - Nst; d = 1e-3; e1 = eps1(N); e2 = (np.log(eps1(N + d)) - np.log(eps1(N - d))) / (2 * d); return 1 - 2 * e1 - e2, 16 * e1
    out = {'C': C, 'efolds_total': float(Ne), 'status': int(sol.status)}
    for Nst in (50.0, 55.0):
        if Ne - Nst < 0.5: out[f'N{int(Nst)}'] = 'not reached'; continue
        n0, r0 = ns_r(Nst); np_, _ = ns_r(Nst + 0.5); nm, _ = ns_r(Nst - 0.5)
        out[f'N{int(Nst)}'] = dict(n_s=float(n0), r=float(r0), running=float(-(np_ - nm) / 1.0))
    return out
def fit(copy, rt):
    lo, hi = 0.0, 6e-6
    for _ in range(26):
        mid = (lo + hi) / 2; o = run(mid, copy, rt, Ustart=np.log(80.0) - 0.05)
        if not isinstance(o.get('N50'), dict): hi = mid; continue
        if o['N50']['n_s'] < TARGET: lo = mid
        else: hi = mid
    return run((lo + hi) / 2, copy, rt, Ustart=np.log(80.0) - 0.05)
res = {'target_ns_at_N50': TARGET}
for name, c, r in (('control_single_field', False, False), ('copy_plus_racetrack_ak3', True, True)):
    t0 = time.time(); o = fit(c, r); o['seconds'] = time.time() - t0; res[name] = o; print(name, o, flush=True)
    json.dump(res, open('field_tests/results/d2452_tilt_refit.json', 'w'), indent=1, default=float)
