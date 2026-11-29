"""D2501: regularised sum of (m,n) brane tensions vs -E(tau,3/2)/(4 pi^2) (PREREG_D2501)."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'serapis_calc'))
import shapes
M = 400
m, n = np.meshgrid(np.arange(-M, M + 1), np.arange(-M, M + 1)); mask = ~((m == 0) & (n == 0)); m = m[mask].astype(float); n = n[mask].astype(float)
def R(tau, eps):
    w2 = ((m + n*tau.real)**2 + (n*tau.imag)**2)/tau.imag
    return float(np.sum(np.sqrt(w2)*np.exp(-eps*w2)) - (math.pi**1.5/2)*eps**-1.5)
def tail_ok(eps):
    worst = 0.0
    for tau in pts.values():
        k = np.arange(-M - 1, M + 2).astype(float); bm = np.concatenate([np.full(k.size, M + 1.0), np.full(k.size, -M - 1.0), k, k]); bn = np.concatenate([k, k, np.full(k.size, M + 1.0), np.full(k.size, -M - 1.0)])
        w2 = ((bm + bn*tau.real)**2 + (bn*tau.imag)**2)/tau.imag; worst = max(worst, math.exp(-eps*float(w2.min()))*bm.size)
    return worst < 1e-12
target = lambda tau: -float(shapes.E(tau, 1.5))/(4*math.pi**2)
pts = {'rho': complex(0.5, math.sqrt(3)/2), 'i': 1j, '1/2+2i': complex(0.5, 2.0), '0.3+1.5i': complex(0.3, 1.5)}
out = {'points': {}}
for k, t in pts.items():
    out['points'][k] = {'target': target(t), 'R': {str(e): R(t, e) for e in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3)}}
    out['points'][k]['rel_err_1e-3'] = abs(out['points'][k]['R']['0.001']/out['points'][k]['target'] - 1)
def Fgrad(f, x, y, h=1e-4):
    fx = (math.log(abs(f(complex(x + h, y)))) - math.log(abs(f(complex(x - h, y)))))/(2*h)
    fy = (math.log(abs(f(complex(x, y + h)))) - math.log(abs(f(complex(x, y - h)))))/(2*h)
    return (4/9)*y*y*(fx*fx + fy*fy)
out['tail_ok_at_1e-3'] = tail_ok(1e-3)
out['F'] = {}
for y in (2.0, 4.0):
    Fv5 = Fgrad(lambda t: float(shapes.E(t, 1.5)), 0.5, y); FR = Fgrad(lambda t: R(t, 1e-3), 0.5, y)
    out['F'][str(y)] = dict(F_v5=Fv5, F_tension=FR, rel=abs(FR/Fv5 - 1))
ok = out['tail_ok_at_1e-3'] and all(v['rel_err_1e-3'] < 1e-3 for v in out['points'].values()) and all(v['rel'] < 1e-2 for v in out['F'].values())
out['verdict'] = 'PASS' if ok else 'FAIL'
json.dump(out, open('field_tests/results/d2501_tension_sum.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
