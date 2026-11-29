"""D2603 (PREREG_D2603_VOLUME_BARRIER)."""
import json, math
import numpy as np
from scipy.optimize import minimize_scalar, brentq
XI = 12*8.89274510040/(4*(2*math.pi)**3); C = 1.62
def V0(x): return -(3*XI/4)/x**3 + C/x**(10/3)
xm = minimize_scalar(V0, bounds=(10, 1e6), method='bounded', options={'xatol': 1e-6}).x
res = dict(x_min=xm)
def analyse(p):
    u = -V0(xm)*xm**p                                   # uplift u/x^p so that V(xm) = 0
    V = lambda x: V0(x) + u/x**p
    phi = lambda x: math.sqrt(2/3)*math.log(x); xph = lambda f: math.exp(f/math.sqrt(2/3))
    Vf = lambda f: V(xph(f)); f0 = phi(xm); h = 1e-4
    m2 = (Vf(f0 + h) - 2*Vf(f0) + Vf(f0 - h))/h**2
    xs = np.logspace(math.log10(xm*1.0001), math.log10(xm*1e4), 20000); vs = [V(x) for x in xs]
    i = int(np.argmax(vs)); Vb = vs[i]; xb = xs[i]
    b = Vb/m2
    # critical inflation energy: V + Vinf (xm/x)^2 loses its local minimum
    def has_min(Vi):
        W = lambda x: V(x) + Vi*(xm/x)**2
        ys = [W(x) for x in np.logspace(math.log10(xm*0.3), math.log10(xm*1e5), 12000)]
        d = np.diff(ys); return bool(np.any((d[:-1] < 0) & (d[1:] > 0)))
    lo, hi = 0.0, Vb*10
    while has_min(hi) and hi < Vb*1e8: hi *= 10
    if has_min(hi): return dict(p=p, b=b, V_barrier=Vb, m2_over_V0scale=m2, Vinf_crit=None, Vcrit_over_m2=None, note='minimum never lost up to 1e8 V_barrier')
    for _ in range(60):
        mid = (lo + hi)/2
        if has_min(mid): lo = mid
        else: hi = mid
    Vcrit = lo
    return dict(p=p, m2_over_V0scale=m2, V_barrier=Vb, x_barrier=xb, b=b, Vinf_crit=Vcrit, Vcrit_over_m2=Vcrit/m2)
res['uplift_p2'] = analyse(2.0); res['uplift_p4/3'] = analyse(4/3)
# translate: V_inf = 3 H^2 M_P^2 <= Vcrit -> H <= m_vol sqrt(Vcrit_over_m2/3)
MP = 2.435e18; H = 4.96e12; VOL = 1.11e4
for k in ('uplift_p2', 'uplift_p4/3'):
    q = res[k]; mv_min = H/math.sqrt(q['Vcrit_over_m2']/3); m32_min = mv_min*math.sqrt(VOL)/0.348
    q.update(m_vol_min=mv_min, m32_min=m32_min, under_KKa=m32_min < 1.43e15, under_KKb=m32_min < 4.89e15, under_W0cap=m32_min < 4.7e15)
v = res['uplift_p2']
res['verdict'] = 'HELD-WINDOW' if v['under_KKa'] else ('HELD-EDGE' if v['under_KKb'] and v['under_W0cap'] else 'NOT-HELD')
json.dump(res, open('field_tests/results/d2603_volume_barrier.json', 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
