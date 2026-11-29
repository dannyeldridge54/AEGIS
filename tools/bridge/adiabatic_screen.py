"""D2419: adiabatic (tracking) screen of the D2418 container - same model, no time integration. See PREREG_D2419."""
import numpy as np, json, time
from scipy.optimize import minimize_scalar
src = open('tools/bridge/two_object_handover.py').read().split('def run(')[0]
ns = {}; exec(src, ns)
FS_of_left, FT, dFT, SSTAR, K0 = ns['FS_of_left'], ns['FT'], ns['dFT'], ns['SSTAR'], ns['K0']
_FT2 = ns['_FT']
def d2FT(s): return (float(_FT2(np.log(s), 2)) - float(_FT2(np.log(s), 1))) / s**2     # d2/ds2 of F_T(ln s)
def screen(h, k, K):
    def ramp(left): return 0.0 if left > k else (1.0 if k == 0 or left <= 0 else 1 - left / k)
    def V(s, fs, r): return fs * s**-3 + h * FT(s) + r * K * (s - SSTAR)**2
    def Vss(s, fs, r): return 12 * fs * s**-5 + h * d2FT(s) + 2 * r * K
    Ng = np.arange(60.0, 0.0 - 1e-9, -0.01); smin, m2h2, phis = [], [], []
    s_prev = None
    for left in Ng:
        fs = FS_of_left(left) if left > 0 else FS_of_left(1e-9); r = ramp(max(left, 1e-9))
        lo, hi = (1.01, 40) if s_prev is None else (max(1.01, s_prev * 0.8), min(40, s_prev * 1.25))
        s = minimize_scalar(lambda x: V(x, fs, r), bounds=(lo, hi), method='bounded', options=dict(xatol=1e-12)).x; s_prev = s
        H2 = V(s, fs, r) / 3 + fs * (1 - s**-3) / 3
        smin.append(s); m2h2.append((s * s / 1.5) * Vss(s, fs, r) / H2); phis.append(np.sqrt(1.5) * np.log(s))
    smin, m2h2, phis = map(np.array, (smin, m2h2, phis))
    dphidN = -np.gradient(phis, Ng)                      # N runs forward as 'left' decreases
    on = Ng <= max(k, 0.0) + 1e-9
    dlnm = np.abs(np.gradient(np.log(np.maximum(m2h2, 1e-300)), Ng))
    flag = bool(on.any() and (dlnm[on].max() > 1 or m2h2[on].min() < 9)) if k > 0 else True
    lag_end = 3 * dphidN[-1] / m2h2[-1]
    s_after = minimize_scalar(lambda x: h * FT(x) + K * (x - SSTAR)**2, bounds=(1.01, 40), method='bounded', options=dict(xatol=1e-12)).x
    jump = np.sqrt(1.5) * (np.log(s_after) - np.log(smin[-1]))
    Vpp_after = (s_after**2 / 1.5) * (h * d2FT(s_after) + 2 * K)
    left_E = 0.5 * Vpp_after * (lag_end + jump)**2
    out = dict(h=h, k=k, K=K, tracking=not flag, s_end_of_inflation_tracked=float(smin[-1]), s_after=float(s_after),
               miss_pct=float(100 * (s_after / SSTAR - 1)), leftover_energy=float(left_E), lag_end_phi=float(lag_end), jump_phi=float(jump),
               min_m2_over_H2_while_ramp_on=float(m2h2[on].min()) if on.any() else None,
               max_dln_m2_dN_while_ramp_on=float(dlnm[on].max()) if on.any() else None)
    if flag: out['note'] = 'NOT-TRACKING: no number predicted (k = 0 is a one-step switch by construction)'
    return out
t0 = time.time(); res = {}
for (h, k, K) in [(0.1, 0, K0), (0.1, 1, K0), (0.1, 3, K0), (0.1, 10, K0), (0.1, 3, K0 * 0.01)]:
    r = screen(h, k, K); res[f'h{h}_k{k}_K{K:g}'] = r; print(r, flush=True)
res['seconds'] = time.time() - t0
json.dump(res, open('field_tests/results/d2419_adiabatic_screen.json', 'w'), indent=1)
