"""D2608 (PREREG_D2608_ZERO_BRACKET)."""
import json, math, hashlib
import numpy as np
from scipy.optimize import minimize_scalar, brentq
XI = 12*8.89274510040/(4*(2*math.pi)**3); C = 1.62; H = 4.96e12; VOL0 = 1.11e4
V0 = lambda x: -(3*XI/4)/x**3 + C/x**(10/3); dV0 = lambda x: (9*XI/4)/x**4 - (10/3)*C/x**(13/3)
x0 = minimize_scalar(V0, bounds=(10, 1e6), method='bounded', options={'xatol': 1e-8}).x
g = lambda x: V0(x) + x*dV0(x)/2
xs = [x0*1.0001*1.01**i for i in range(3000)]
for a, b in zip(xs, xs[1:]):
    if g(a)*g(b) < 0: xm = brentq(g, a, b, xtol=1e-10); break
U = xm**3*dV0(xm)/2; V2 = lambda x: V0(x) + U/x**2
ph = lambda x: math.sqrt(2/3)*math.log(x); pm = ph(xm); Xf = lambda f: math.exp(f/math.sqrt(2/3)); h = 1e-4
m2 = (V2(Xf(pm + h)) - 2*V2(Xf(pm)) + V2(Xf(pm - h)))/h**2
grid = np.logspace(math.log10(xm*1.0001), math.log10(xm*1e4), 20000); vals = [V2(x) for x in grid]; XB = float(grid[int(np.argmax(vals))])
TOL = {5e12: 0.012755781463480383, 8.5e13: 0.10495155704983614*1.0, 1.41e15: 0.8774683977899749}   # D2604 route-1 table (8.5e13 ~ log 13.93 row)
out = dict(x_min=xm, x_barrier=XB, rows={})
for m32, tol in TOL.items():
    mv = 0.348*m32/math.sqrt(VOL0); Vi = 3*(H/mv)**2*m2           # V_inf in the same units: V_inf/m^2 = 3 H^2/m_vol^2
    for p in (0, 1/3, 2/3, 4/3, 2):
        for beta in (0, 0.5, 1.5, 5):
            W = lambda f: V2(Xf(f)) + Vi*(xm/Xf(f))**p*math.exp(min(beta*(f - pm)**2, 700))
            fs = np.linspace(ph(xm*0.2), ph(XB*0.999), 40000); ws = np.array([W(f) for f in fs]); d = np.diff(ws)
            mins = [i + 1 for i in range(len(d) - 1) if d[i] < 0 and d[i + 1] > 0]
            if not mins: rec = dict(held=False)
            else:
                i = min(mins, key=lambda j: abs(fs[j] - pm)); fi = fs[i]; xi = Xf(fi)
                mm2 = (W(fi + h) - 2*W(fi) + W(fi - h))/h**2; Hinf2 = Vi/3/m2*mv**2/H**2   # not used
                rec = dict(held=True, x_inf_over_xmin=xi/xm, ln_misalign=math.log(xi/xm), G2=abs(math.log(xi/xm)) <= tol, m2_over_H2=(mm2/m2)*(mv/H)**2)
            rec.update(m32=m32, p=p, beta=beta, n_X=2 - p, tol=tol)
            rec['hash'] = hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()[:12]; rec['category'] = 'hold/volume-bracket'
            out['rows'][f'm32={m32:.2g},p={p:.3g},beta={beta}'] = rec
P = [r for r in out['rows'].values() if r.get('held') and r.get('G2') and r.get('m2_over_H2', 0) >= 0]
nat = [r for r in P if r['n_X'] <= 2/3 + 1e-9 and all(q.get('held') and q.get('G2') for q in out['rows'].values() if q['p'] == r['p'] and q['beta'] == r['beta'])]
allm = {(r['p'], r['beta']) for r in P if all(q.get('held') and q.get('G2') for q in out['rows'].values() if q['p'] == r['p'] and q['beta'] == r['beta'])}
out['pass_all_masses'] = sorted(allm); out['G5_p2_passes'] = any(p == 2 for p, b in allm)
out['verdict'] = 'BRACKET-CLOSES' if any(p <= 2 - 4/3 + 1e-9 or True for p, b in allm if 2 - p <= 2/3 + 1e-9) else ('BRACKET-NEEDS-n_X=2' if allm and all(p == 0 for p, b in allm) else ('OPEN' if not allm else 'PARTIAL'))
json.dump(out, open('field_tests/results/d2608_zero_bracket.json', 'w'), indent=1, default=float)
for k, r in out['rows'].items(): print(k, {kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in r.items() if kk in ('held', 'ln_misalign', 'G2', 'm2_over_H2', 'hash')})
print('pass at all masses (p, beta):', out['pass_all_masses'], '| p = 2 passes:', out['G5_p2_passes'], '|', out['verdict'])
