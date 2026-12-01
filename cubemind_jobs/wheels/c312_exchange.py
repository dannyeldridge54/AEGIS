"""C312 (PREREG_C312_VACUUM_DECAY_EXCHANGE): thread (CPL -0.55, -1.26) decaying into dark matter at Q = xi H rho_DE; effective CPL seen by an observer who assumes a^-3 dark matter."""
import json, numpy as np
from scipy.integrate import solve_ivp
W0T, WAT, OM, ODE = -0.55, -1.26, 0.30, 0.70
def eff(xi):
    w = lambda a: W0T + WAT*(1 - a)
    def f(x, y):   # x = ln a, integrate backwards from today
        a = np.exp(x); de, dm = y; return [-3*(1 + w(a))*de - xi*de, -3*dm + xi*de]
    xs = np.linspace(0, np.log(0.3), 400); s = solve_ivp(f, (0, xs[-1]), [ODE, OM], t_eval=xs, rtol=1e-9, atol=1e-12)
    a = np.exp(s.t); rho = s.y[0] + s.y[1] - OM*a**-3
    if np.any(rho <= 0): return None
    weff = -1 - np.gradient(np.log(rho), s.t)/3; m = a >= 0.4
    A = np.column_stack([np.ones(m.sum()), 1 - a[m]]); c, *_ = np.linalg.lstsq(A, weff[m], rcond=None); return float(c[0]), float(c[1])
rows = []
for xi in np.round(np.linspace(-0.6, 0.6, 121), 3):
    r = eff(xi)
    if r: rows.append(dict(xi=float(xi), w0=r[0], wa=r[1], d=float(np.hypot((r[0] + 0.794)/0.06, (r[1] + 0.792)/0.25))))
best = min(rows, key=lambda r: r['d']); bestpos = min([r for r in rows if r['xi'] >= 0], key=lambda r: r['d'])
ok = abs(bestpos['w0'] + 0.794) <= 0.06 and abs(bestpos['wa'] + 0.792) <= 0.25
out = dict(check_xi0=eff(0.0), best_any_sign=best, best_decay_direction=bestpos, verdict='PASS' if ok else 'MISS', scan=rows)
json.dump(out, open('cloud_runs/C312_exchange.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'scan'}, indent=1))
