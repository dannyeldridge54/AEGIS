"""D2424: the racetrack's coefficients as a function of the rolling coupling — hidden gauge kinetic function f = T + kappa S, so the racetrack
switches on as exp(-a kappa (y(N) - y_end)) along the stored path. Same model, equations and solver as D2418 otherwise (run() copied with the ramp
replaced). Also reports how hard this term pushes on the coupling compared with inflation's own slope (backreaction), along the solution."""
import numpy as np, json, time
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
src = open('tools/bridge/two_object_handover.py').read().split("\nout={'path'")[0]
ns = {}; exec(src, ns)
FS_of_left, FT, dFT, SSTAR, K0, Ns, us = ns['FS_of_left'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0'], ns['Ns'], ns['us']
y_of = lambda nl: float(np.exp(np.interp(max(nl, 0.0), Ns, us))); YE = y_of(0.0)
def run(h, ak, K=K0, N0=60.0, Nafter=3.0):
    ramp = lambda left: 1.0 if left <= 0 else float(np.exp(-ak * (y_of(left) - YE)))
    def V_and_dV(s, left):
        fs = FS_of_left(max(left, 0)) if left > 0 else 0.0; r = ramp(left)
        V = fs * s**-3 + h * FT(s) + r * K * (s - SSTAR)**2
        dVds = -3 * fs * s**-4 + h * dFT(s) + 2 * r * K * (s - SSTAR)
        return V, dVds, fs
    fs0 = FS_of_left(N0); s0 = minimize_scalar(lambda s: fs0 * s**-3 + h * FT(s), bounds=(1.01, 40), method='bounded').x
    def rhs(N, y):
        phi, p = y; s = np.exp(phi / np.sqrt(1.5)); left = N0 - N
        V, dVds, fs = V_and_dV(s, left); dVdphi = dVds * s / np.sqrt(1.5)
        if left > 0:
            eps = min(0.5 * p * p, 2.9); H2 = max((fs + (V - fs * s**-3)) / (3 - eps), 1e-30)
        else:
            H2 = FS_of_left(0) / 3 * np.exp(-3 * (-left)); eps = 1.5
        return [p, -(3 - eps) * p - dVdphi / H2]
    sol = solve_ivp(rhs, [0, N0 + Nafter], [np.sqrt(1.5) * np.log(s0), 0.0], method='Radau', rtol=1e-7, atol=1e-10, max_step=0.05, dense_output=True)
    phiE, pE = sol.y[:, -1]; sE = np.exp(phiE / np.sqrt(1.5)); H2E = FS_of_left(0) / 3 * np.exp(-3 * Nafter)
    kin = 0.5 * pE * pE * H2E; pot = K * (sE - SSTAR)**2 + h * FT(sE) - h * FT(SSTAR)
    s_at = lambda left: float(np.exp(sol.sol(N0 - left)[0] / np.sqrt(1.5)))
    # backreaction: |d/dN of the racetrack term| over |dF_S/dN| at fixed size, along the solution
    def back(left, d=1e-3):
        s = s_at(left); rt = lambda l: ramp(l) * K * (s - SSTAR)**2
        return abs((rt(left - d) - rt(left + d)) / (2 * d)) / max(abs((FS_of_left(left - d) - FS_of_left(left + d)) / (2 * d)), 1e-300)
    return {'h': h, 'a_kappa': ak, 'K': K, 'ramp_at_left_1_3_10_50': [ramp(1), ramp(3), ramp(10), ramp(50)],
            's_at_end_of_inflation': s_at(0.0), 's_3_efolds_after': float(sE), 'miss_pct': float(100 * (sE / SSTAR - 1)),
            'leftover_energy': float(kin + max(pot, 0)), 'backreaction_at_left_50': back(50.0), 'backreaction_at_left_60': back(59.9),
            'backreaction_max_left_5_to_60': max(back(l) for l in np.linspace(5, 59.9, 56)), 'status': sol.status}
out = {'y_end': YE}
for ak in (0.3, 0.5, 1.0):
    t0 = time.time(); r = run(0.1, ak); r['seconds'] = time.time() - t0; out[f'ak{ak}'] = r; print(r, flush=True)
    json.dump(out, open('field_tests/results/d2424_coupled_ramp.json', 'w'), indent=1, default=float)
