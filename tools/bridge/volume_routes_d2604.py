"""D2604 (PREREG_D2604_VOLUME_HOLD_ROUTES)."""
import json, math
import numpy as np
from scipy.optimize import minimize_scalar
XI = 12*8.89274510040/(4*(2*math.pi)**3); C = 1.62; MP = 2.435e18; H = 4.96e12; VOL = 1.11e4
def V0(x): return -(3*XI/4)/x**3 + C/x**(10/3)
def _uplift(p):
    from scipy.optimize import brentq as _bq
    dV0 = lambda x: (9*XI/4)/x**4 - (10/3)*C/x**(13/3)
    g = lambda x: V0(x) + x*dV0(x)/p
    x0 = minimize_scalar(V0, bounds=(10, 1e6), method='bounded', options={'xatol': 1e-8}).x
    xs = [x0*1.0001*1.01**i for i in range(3000)]
    for a, b in zip(xs, xs[1:]):
        if g(a)*g(b) < 0: xu = _bq(g, a, b, xtol=1e-10); break
    return xu, xu**(p + 1)*dV0(xu)/p
xm, u = _uplift(2.0)
V = lambda x: V0(x) + u/x**2
f0 = math.sqrt(2/3)*math.log(xm); xph = lambda f: math.exp(f/math.sqrt(2/3)); hh = 1e-4
m2 = (V(xph(f0 + hh)) - 2*V(xph(f0)) + V(xph(f0 - hh)))/hh**2
xs = np.logspace(math.log10(xm*1.0001), math.log10(xm*1e4), 20000); Vb = max(V(x) for x in xs)
grid = np.logspace(math.log10(xm*0.3), math.log10(xm*1e5), 12000)
def has_min(Vi, p):
    ys = np.array([V(x) + Vi*(xm/x)**p for x in grid]); d = np.diff(ys); return bool(np.any((d[:-1] < 0) & (d[1:] > 0)))
R2 = {}
for p in (2, 4/3, 1, 2/3, 1/3, 0):
    lo, hi = 0.0, Vb
    while has_min(hi, p) and hi < Vb*1e8: hi *= 10
    if has_min(hi, p): R2[f'p={p:.3g}'] = dict(held_always=True); continue
    for _ in range(60):
        mid = (lo + hi)/2
        if has_min(mid, p): lo = mid
        else: hi = mid
    rc = lo/m2; mvmin = H/math.sqrt(rc/3); m32 = mvmin*math.sqrt(VOL)/0.348
    R2[f'p={p:.3g}'] = dict(Vcrit_over_m2=rc, m_vol_min=mvmin, m32_min=m32, verdict='HELD-WINDOW' if m32 < 1.43e15 else ('HELD-EDGE' if m32 < 4.7e15 else 'NOT-HELD'))
d01 = json.load(open('field_tests/results/d2601_modulus_fraction.json'))['rows']
pts = sorted((float(k.split('log_m32=')[1]), v['survive']['log_rmax']) for k, v in d01.items() if k.startswith('Z=1.0,') and isinstance(v['survive'], dict))
R1 = dict(beta_eff_min=1.5, rows={})
for lm in np.linspace(12.7, 15.15, 11):
    r = 10**float(np.interp(lm, [q[0] for q in pts], [q[1] for q in pts])); tol = math.sqrt(6*r)/math.sqrt(2/3)
    R1['rows'][f'{lm:.2f}'] = dict(r_max=r, ln_alignment_tol=tol, percent=100*(math.exp(tol) - 1))
mintol = min(v['ln_alignment_tol'] for v in R1['rows'].values())
R1['min_tolerance'] = mintol; R1['verdict'] = 'HELD-ALIGNED' if mintol >= 0.01 else 'HELD-TUNED'
gs = math.sqrt(0.365381/(math.log(VOL) - 7/3))
res = dict(x_min=xm, m2=m2, V_barrier=Vb, route2=R2, route1=R1, beyond=dict(g_s_pLVS_for_Vol=gs, g_s_v6=2/math.sqrt(3)))
json.dump(res, open('field_tests/results/d2604b_volume_routes.json', 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
