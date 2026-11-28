"""D2380 (PREREG_D2380_KIDS_LEGACY_RATIOS). Reads the FITS as data only. Usage: python3 -I kids_legacy_ratios.py <fits> <out.json>"""
import sys, json, math
import numpy as np
from astropy.io import fits
h = fits.open(sys.argv[1]); cov = np.array(h['COVMAT'].data, dtype=float)
def load(name, lo):
    t = h[name].data; b1 = np.array(t['BIN1']); b2 = np.array(t['BIN2']); v = np.array(t['VALUE'], float); ell = np.array(t['ANG'], float)
    C = cov[lo:lo + len(v), lo:lo + len(v)]; return b1, b2, v, ell, np.linalg.inv(C)
def fit(b1, b2, v, ell, Ci, q, eps, ph):
    x = np.log(ell / 300.0); pairs = sorted(set(zip(b1.tolist(), b2.tolist())))
    F = 1.0 + eps * np.cos(2 * math.pi * x / math.log(q) + ph) if q else np.ones_like(x)
    X = np.zeros((len(v), 2 * len(pairs)))
    for k, p in enumerate(pairs):
        m = (b1 == p[0]) & (b2 == p[1]); X[m, 2 * k] = F[m]; X[m, 2 * k + 1] = (x * F)[m]
    A = X.T @ Ci @ X; beta = np.linalg.solve(A, X.T @ Ci @ v); r = v - X @ beta; return float(r @ Ci @ r)
def best(d, q):
    c0 = fit(*d, None, 0, 0); bestc = (c0, 0.0, 0.0)
    for eps in np.linspace(-0.1, 0.1, 41):
        for ph in np.linspace(0, math.pi, 24, endpoint=False):
            c = fit(*d, q, eps, ph)
            if c < bestc[0]: bestc = (c, float(eps), float(ph))
    return dict(chi2=bestc[0], eps=bestc[1], phase=bestc[2], improvement=c0 - bestc[0])
E = load('PeeE', 0); B = load('PeeB', len(E[2]))
u = np.unique(np.round(E[3], 6)); dln = float(np.median(np.diff(np.log(u)))); qn = math.exp(2 * dln)
out = dict(n=len(E[2]), band_centres=[float(z) for z in u], median_dln=dln, resolution_limit_q=qn,
           null_chi2_E=fit(*E, None, 0, 0), null_chi2_B=fit(*B, None, 0, 0), ratios={}, controls=[])
for q in (1.933, 1.676, 1.578, 1.549, 1.6, 2.915):
    out['ratios'][str(q)] = dict(resolved=bool(q >= qn), E=best(E, q), B=best(B, q))
for q in np.exp(np.linspace(math.log(qn), math.log(3.3), 20)):
    out['controls'].append(dict(q=float(q), E_improvement=best(E, float(q))['improvement']))
cmax = max(c['E_improvement'] for c in out['controls']); out['control_max'] = cmax
out['verdicts'] = {q: ('UNRESOLVED' if not v['resolved'] else ('SUPPORT' if v['E']['improvement'] >= 9 and v['E']['improvement'] > cmax and v['B']['improvement'] < 4 else 'NO SUPPORT')) for q, v in out['ratios'].items()}
out['persistence_2p915'] = bool(out['ratios']['2.915']['E']['improvement'] >= 6.0)
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'controls'}, indent=1)); print('controls', [round(c['E_improvement'], 2) for c in out['controls']])
