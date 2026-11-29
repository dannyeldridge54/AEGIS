"""D2433: D2424 with feedback on the coupling. Two dynamical fields: the coupling u = ln y (canonical u/sqrt2, as in D2418's path) and the size s
(canonical sqrt(3/2) ln s). V(u, s) = F_S(u) + [F_S(u) s^-3 + h F_T(s) + R(u) K (s - s*)^2], R(u) = exp(-a kappa (e^u - y_end)) (D2424's ramp, now
a function of the live coupling). Inflation ends at eps = 1. A control run with R = 0 uses the same code. Reported: e-folds from the CMB point
(the u where the single-field path had 55 e-folds left) to the end, with and without the racetrack; the end point; the size there."""
import numpy as np, json, time
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
src = open('tools/bridge/two_object_handover.py').read().split("\nout={'path'")[0]
ns = {}; exec(src, ns)
Fline, FT, dFT, SSTAR, K0, Ns, us, X = ns['Fline'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0'], ns['Ns'], ns['us'], ns['X']
ug = np.linspace(us[0] - 0.3, np.log(80.0), 3000); FSu = CubicSpline(ug, [Fline(X, np.exp(v)) for v in ug])
YE = float(np.exp(us[0])); U55 = float(np.interp(55.0, Ns, us)); U62 = float(np.interp(min(62.0, Ns[-1]), Ns, us))
R2, R3 = np.sqrt(2.0), np.sqrt(1.5)
def run(ak, h=0.1, K=K0, on=True):
    R = (lambda u: float(np.exp(-ak * (np.exp(u) - YE)))) if on else (lambda u: 0.0)
    dR = (lambda u: -ak * np.exp(u) * R(u)) if on else (lambda u: 0.0)
    def V(u, s): f = float(FSu(u)); return f + f * s**-3 + h * FT(s) + R(u) * K * (s - SSTAR)**2
    def grad(u, s):
        f, fp = float(FSu(u)), float(FSu(u, 1))
        Vu = fp * (1 + s**-3) + dR(u) * K * (s - SSTAR)**2
        Vs = -3 * f * s**-4 + h * dFT(s) + 2 * R(u) * K * (s - SSTAR)
        return Vu * R2, Vs * s / R3                     # derivatives w.r.t. canonical fields (u = sqrt2 x, s = exp(z/sqrt1.5))
    f0 = float(FSu(U62)); s0 = minimize_scalar(lambda s: f0 * s**-3 + h * FT(s) + R(U62) * K * (s - SSTAR)**2, bounds=(1.01, 40), method='bounded').x
    def rhs(N, Y):
        x, z, px, pz = Y; u, s = R2 * x, np.exp(z / R3); eps = 0.5 * (px * px + pz * pz)
        H2 = V(u, s) / (3 - min(eps, 2.99)); gx, gz = grad(u, s)
        return [px, pz, -(3 - eps) * px - gx / H2, -(3 - eps) * pz - gz / H2]
    def end(N, Y): return 0.5 * (Y[2]**2 + Y[3]**2) - 1.0
    end.terminal = True; end.direction = 1
    def cmb(N, Y): return R2 * Y[0] - U55
    cmb.direction = -1
    # slow-roll start velocity for the coupling
    gx0, _ = grad(U62, s0); px0 = -gx0 / V(U62, s0)
    sol = solve_ivp(rhs, [0, 200], [U62 / R2, R3 * np.log(s0), px0, 0.0], method='Radau', rtol=1e-8, atol=1e-11, max_step=0.05, events=[end, cmb])
    N_end = sol.t_events[0][0] if len(sol.t_events[0]) else None; N_cmb = sol.t_events[1][0] if len(sol.t_events[1]) else None
    xe, ze = (sol.y_events[0][0][0], sol.y_events[0][0][1]) if N_end is not None else (None, None)
    return dict(a_kappa=ak if on else None, racetrack_on=on, efolds_cmb_to_end=(N_end - N_cmb) if (N_end is not None and N_cmb is not None) else None,
                y_at_end=float(np.exp(R2 * xe)) if xe is not None else None, s_at_end=float(np.exp(ze / R3)) if ze is not None else None,
                efolds_total=N_end, status=int(sol.status))
out = dict(y_end_single_field=YE, u_cmb=U55)
for ak, on in ((0.0, False), (0.5, True), (1.0, True)):
    t0 = time.time(); r = run(ak, on=on); r['seconds'] = time.time() - t0; out['control' if not on else f'ak{ak}'] = r; print(r, flush=True)
    json.dump(out, open('field_tests/results/d2433_two_field_feedback.json', 'w'), indent=1, default=float)
c = out['control']['efolds_cmb_to_end']
for k in ('ak0.5', 'ak1.0'):
    if k in out and out[k]['efolds_cmb_to_end'] is not None and c is not None: out[k]['shift_vs_control'] = out[k]['efolds_cmb_to_end'] - c
json.dump(out, open('field_tests/results/d2433_two_field_feedback.json', 'w'), indent=1, default=float); print(out)
