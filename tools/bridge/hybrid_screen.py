"""D2420: hybrid fast evaluator for the D2418 container. Same model and same equations as two_object_handover.py.
Exact solve (same right-hand side) while the size is slow; once the size's oscillation is fast and slowly changing (adiabatic parameter
|d ln m/dN| / (m/H) < 0.01) the oscillation is carried analytically: its number n = E/m falls as e^(-3 dN) (WKB invariant), its centre follows
the moving minimum. At the end of inflation F_S is removed in one step (as in D2418): the minimum jumps; the phase-averaged energy gains
(1/2) m^2 (jump)^2. Reported: leftover energy 3 e-folds after the end (inflation-height units, phase-independent) and the size's band."""
import numpy as np, json, time, sys
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
src = open('tools/bridge/two_object_handover.py').read().split('def run(')[0]
ns = {}; exec(src, ns)
FS_of_left, FT, dFT, SSTAR, K0, _FT = ns['FS_of_left'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0'], ns['_FT']
def d2FT(s): return (float(_FT(np.log(s), 2)) - float(_FT(np.log(s), 1))) / s**2
R = np.sqrt(1.5)
def evaluate(h, k, K, N0=60.0, Nafter=3.0, adiab=0.01):
    ramp = lambda left: 0.0 if left > k else (1.0 if k == 0 or left <= 0 else 1 - left / k)
    def parts(s, left):
        fs = FS_of_left(left) if left > 0 else 0.0; r = ramp(left)
        V = fs * s**-3 + h * FT(s) + r * K * (s - SSTAR)**2
        dV = -3 * fs * s**-4 + h * dFT(s) + 2 * r * K * (s - SSTAR)
        d2V = 12 * fs * s**-5 + h * d2FT(s) + 2 * r * K
        return fs, V, dV, d2V
    def H2_of(s, p, left):
        fs, V, _, _ = parts(s, left)
        if left > 0: eps = min(0.5 * p * p, 2.9); return max((fs + V - fs * s**-3) / (3 - eps), 1e-30), eps
        return FS_of_left(0) / 3 * np.exp(-3 * (-left)), 1.5
    def rhs(N, y):                                     # identical to D2418's equations
        phi, p = y; s = np.exp(phi / R); left = N0 - N
        fs, V, dV, _ = parts(s, left); H2, eps = H2_of(s, p, left)
        return [p, -(3 - eps) * p - dV * s / R / H2]
    def smin(left, guess):
        fs, *_ = parts(guess, left)
        return minimize_scalar(lambda x: parts(x, left)[1], bounds=(max(1.01, guess * 0.7), min(40, guess * 1.4)), method='bounded', options=dict(xatol=1e-13)).x
    def m2(s, left): return (s * s / 1.5) * parts(s, left)[3]       # canonical mass^2 at the minimum (V' = 0 there)
    # exact phase: from the start until the adiabatic test holds (the ramp has started), using D2418's solver settings
    fs0 = FS_of_left(N0); s0 = minimize_scalar(lambda s: fs0 * s**-3 + h * FT(s), bounds=(1.01, 40), method='bounded').x
    def adiabatic(N, y):
        left = N0 - N
        if left > k or left <= 0.0: return 1.0
        s = np.exp(y[0] / R); H2, _ = H2_of(s, y[1], left); mm = m2(s, left)
        if mm <= 0: return 1.0
        d = 1e-4; mm2 = m2(s, left - d); dlnm = abs(0.5 * np.log(max(mm2, 1e-300) / mm)) / d
        return dlnm / np.sqrt(mm / H2) - adiab
    adiabatic.terminal = True; adiabatic.direction = -1
    t0 = time.time()
    sol = solve_ivp(rhs, [0, N0], [R * np.log(s0), 0.0], method='Radau', rtol=1e-7, atol=1e-10, max_step=0.05, events=adiabatic)
    Ns = sol.t[-1]; phi, p = sol.y[:, -1]; left = N0 - Ns; s = np.exp(phi / R)
    if sol.status == -1: return dict(h=h, k=k, K=K, status='solver failed in exact phase')
    if left <= 1e-9:                                   # never became adiabatic before the end (k = 0): no analytic phase
        return dict(h=h, k=k, K=K, status='never adiabatic before the end - not evaluated (use the direct solve)', exact_seconds=time.time() - t0)
    # analytic phase: oscillation about the moving minimum
    sm = smin(left, s); H2, _ = H2_of(sm, 0.0, left); mm = m2(sm, left)
    dphi = phi - R * np.log(sm); E = 0.5 * H2 * p * p + 0.5 * mm * dphi * dphi          # energy of the oscillation (V units)
    n = E / np.sqrt(mm); Ngrid = np.linspace(Ns, N0, max(20, int((N0 - Ns) * 400)))
    for a, b in zip(Ngrid[:-1], Ngrid[1:]):
        sm = smin(N0 - b, sm); n *= np.exp(-3 * (b - a))
    lt = 1e-12; sm_end = smin(lt, sm); m_end = np.sqrt(m2(sm_end, lt)); E_end = n * m_end
    s_after = minimize_scalar(lambda x: parts(x, -1e-12)[1], bounds=(1.01, 40), method='bounded', options=dict(xatol=1e-13)).x
    m2_after = m2(s_after, -1e-12); jump = R * (np.log(s_after) - np.log(sm_end))
    E_after = E_end * np.sqrt(m2_after) / m_end + 0.5 * m2_after * jump**2    # sudden step: number re-projected + the jump's energy (phase-averaged)
    E3 = E_after * np.exp(-3 * Nafter)                                          # 3 e-folds of dilution at fixed mass
    amp_phi = np.sqrt(2 * E3 / m2_after); s_lo, s_hi = s_after * np.exp(-amp_phi / R), s_after * np.exp(amp_phi / R)
    return dict(h=h, k=k, K=K, status='ok', switch_efolds_before_end=float(left), s_centre=float(s_after),
                miss_band_pct=[float(100 * (s_lo / SSTAR - 1)), float(100 * (s_hi / SSTAR - 1))], leftover_energy=float(E3),
                jump_phi=float(jump), seconds=time.time() - t0)
if __name__ == '__main__':
    out = {}
    from scipy.optimize import approx_fprime
    s = 3.0; num = (FT(s * 1.0001) - 2 * FT(s) + FT(s / 1.0001)) / ((s * 1.0001 - s) * (s - s / 1.0001))   # independent check of d2FT
    out['check_d2FT'] = dict(spline=d2FT(s), finite_difference=float(num))
    for (h, k, K) in [(0.1, 1, K0), (0.1, 3, K0), (0.1, 10, K0), (0.1, 3, K0 * 0.01), (0.1, 0, K0)]:
        r = evaluate(h, k, K); out[f'h{h}_k{k}_K{K:g}'] = r; print(r, flush=True)
        json.dump(out, open('field_tests/results/d2420_hybrid_screen.json', 'w'), indent=1)
