"""K10 (PREREG_D2302): geometric towers from scale-invariant potentials."""
import json, math, os
import numpy as np
from scipy.linalg import eigh_tridiagonal
def lam(c, n, T=math.log(1e6)):
    h = T / (n + 1); t = h * np.arange(1, n + 1); w = np.exp(t)              # W = e^{2t}; symmetrise: M = W^-1/2 A W^-1/2
    d = (2 / h ** 2 + c + 0.25) / w ** 2; e = (-1 / h ** 2) / (w[:-1] * w[1:])
    return eigh_tridiagonal(d, e, eigvals_only=True)
def ratios(c, n):
    L = lam(c, n); neg = L[L < 0]
    S = neg if len(neg) >= 8 else L[L > 0]
    return [float(S[k + 1] / S[k]) for k in range(2, 6)], int(len(neg))
def k10():
    out = {}
    for name, c in (('A_flat', 0.0), ('B_AdS', 3.75), ('C_supercritical_nu3', -(9 + 0.25))):
        r2, n2 = ratios(c, 2000); r4, n4 = ratios(c, 4000)
        geo = max(r4) / min(r4) - 1 <= 0.10 and all(abs(x - 1) > 0.2 for x in r4)
        surv = all(abs(a - b) / abs(b) < 0.01 for a, b in zip(r2, r4))
        out[name] = dict(ratios_n2000=r2, ratios_n4000=r4, n_negative=n4, geometric=bool(geo), survives_refinement=bool(surv))
    C = out['C_supercritical_nu3']; target = math.exp(-2 * math.pi / 3)
    C['target_ratio'] = target; C['within_5pct'] = bool(all(abs(x - target) / target < 0.05 for x in C['ratios_n4000']))
    pat = (not out['A_flat']['geometric']) and (not out['B_AdS']['geometric']) and C['geometric'] and C['survives_refinement'] and C['within_5pct'] and C['n_negative'] >= 8
    out['verdict'] = 'GEOMETRIC ONLY WITH NEGATIVE MASS-SQUARED' if pat else 'OTHER PATTERN (see values)'
    return out
if __name__ == '__main__':
    r = k10(); json.dump(r, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'field_tests', 'results', 'd2302_warped_tower.json'), 'w'), indent=1)
    print(json.dumps(r, indent=1))
