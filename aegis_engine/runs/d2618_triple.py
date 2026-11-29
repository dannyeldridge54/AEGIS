"""D2618 (PREREG_D2618_TRIPLE_POINT)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import numpy as np
from aegis_engine.fields import release, volume as Vm
def env(N, x, w=0.25):
    out = np.empty_like(x); j0 = 0
    for i in range(len(N)):
        while N[j0] < N[i] - w: j0 += 1
        out[i] = np.max(np.abs(x[j0:i + 1]))
    return out
def first_cross(N, a, b, after=0.0):
    d = a - b; m = N > after; idx = np.where(m)[0]
    for i, j in zip(idx[:-1], idx[1:]):
        if d[i] == 0 or np.sign(d[i]) != np.sign(d[j]): return float(N[i] - d[i]*(N[j] - N[i])/(d[j] - d[i]))
    return None
rows = []
for mu in (0.0566, 0.3):
    for d in (0.01, 0.03, 0.1, 0.3):
        r = release.run(mu, d, probes='raw'); R = r['probes']['raw']; N = R['N']
        X1 = first_cross(N, env(N, R['fb']), env(N, R['fh']))
        X2 = first_cross(N, R['curv_bond'], R['curv_hold'])
        wrate = np.gradient(R['theta'], N); X3 = first_cross(N, np.abs(wrate), np.ones_like(N))
        X3h = first_cross(N, np.sqrt(np.clip(R['curv_hold'], 0, None)), np.ones_like(N))     # extra: hold frequency = H (not scored)
        X4 = first_cross(N, env(N, R['heat']), env(N, np.abs(R['bondwork'])))
        xs = [x for x in (X1, X2, X3, X4) if x is not None]; spread = (max(xs) - min(xs)) if len(xs) == 4 else None
        Ns = float(np.mean(xs)) if xs else None
        # T2: residual evaluated at the triple point
        rp = None
        if Ns is not None:
            i = int(np.argmin(np.abs(N - Ns))); H2 = R['H'][i]**2; a2 = mu*mu/Vm.M2
            ri_e = 3*H2 - a2*Vm.V(R['F'][i]) - 0.5*R['FP'][i]**2*H2          # bath part with bond, from rho = 3H^2
            e_min = math.exp(1.5*(Vm.PHI_MIN - R['pinf'])**2); e_now = math.exp(1.5*(R['F'][i] - R['pinf'])**2)
            ri = ri_e/e_now; rp = (0.5*R['FP'][i]**2*H2 + a2*Vm.V(R['F'][i]) + ri*(e_now - e_min))/(3*H2)
        rows.append(dict(mu=mu, delta=d, X1_force=X1, X2_curvature=X2, X3_twist=X3, X4_heat=X4, X3_hold_freq_extra=X3h, spread=spread, N_triple=Ns,
                         r_osc=r['r_osc'], r_pred=rp, T2_rel=abs(rp/r['r_osc'] - 1) if rp else None, fit=0.598*d**2.68, total_turns=r['probes']['total_twist_turns']))
T1 = all(x['spread'] is not None and x['spread'] <= 0.25 for x in rows); T2 = all(x['T2_rel'] is not None and x['T2_rel'] < 0.2 for x in rows)
out = dict(rows=rows, T1=T1, T2=T2, verdict='TRIPLE-POINT' if T1 and T2 else ('NO-INFORMATION' if T1 else 'CROSSINGS-SPREAD'))
json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', '..', 'field_tests', 'results', 'd2618_triple_point.json'), 'w'), indent=1, default=float)
for x in rows: print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in x.items()})
print(out['verdict'])
