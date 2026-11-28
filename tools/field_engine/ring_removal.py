"""D2288: special points of F_N = E(tau,s) + E(N tau,s) under Gamma0(N) (see PREREG_D2288)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'serapis_calc'))
import numpy as np, shapes
from scipy.optimize import minimize
S, H = 2.0, 1e-4
def F(x, y, N): return shapes.E(complex(x, y), S) + shapes.E(complex(N*x, N*y), S)
def grad(x, y, N): return ((F(x+H, y, N)-F(x-H, y, N))/(2*H), (F(x, y+H, N)-F(x, y-H, N))/(2*H))
def hess(x, y, N):
    f0 = F(x, y, N); xx = (F(x+H, y, N)-2*f0+F(x-H, y, N))/H**2; yy = (F(x, y+H, N)-2*f0+F(x, y-H, N))/H**2
    xy = (F(x+H, y+H, N)-F(x+H, y-H, N)-F(x-H, y+H, N)+F(x-H, y-H, N))/(4*H*H); return xx, yy, xy
def gnorm(x, y, N): g = grad(x, y, N); return math.hypot(*g)*y/F(x, y, N)
out = {}
for N in (2, 3, 4):
    named = {'i': (0.0, 1.0), 'rho': (0.5, math.sqrt(3)/2), 'fricke': (0.0, 1/math.sqrt(N))}
    if N == 2: named['fixed_N'] = (0.5, 0.5)
    if N == 3: named['fixed_N'] = (0.5, 1/(2*math.sqrt(3)))
    r = {k: dict(grad=gnorm(x, y, N)) for k, (x, y) in named.items()}
    if N == 3: xx, yy, xy = hess(*named['fixed_N'], N); r['fixed_N'].update(iso=abs(xx-yy)/abs(xx), xy=abs(xy)/abs(xx))
    crit = []
    for x0 in np.linspace(0, 0.5, 13):
        for y0 in np.linspace(0.25, 1.6, 28):
            res = minimize(lambda p: 1e6 if (p[1] <= 0.05 or abs(p[0]) > 0.6) else sum(g*g for g in grad(p[0], p[1], N)), [x0, y0], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-16, maxiter=400))
            x, y = res.x
            if -0.01 <= x <= 0.51 and 0.2 <= y <= 1.7 and gnorm(x, y, N) < 1e-5 and not any(abs(x-c[0]) < 1e-3 and abs(y-c[1]) < 1e-3 for c in crit):
                xx, yy, xy = hess(x, y, N); det = xx*yy-xy*xy
                crit.append((round(float(x), 4), round(float(y), 4), 'min' if det > 0 and xx > 0 else 'max' if det > 0 else 'saddle'))
    ok = r['i']['grad'] > 1e-3 and r['rho']['grad'] > 1e-3 and r['fricke']['grad'] < 1e-6 and ('fixed_N' not in r or r['fixed_N']['grad'] < 1e-6)
    if N == 3: ok = ok and r['fixed_N']['iso'] < 1e-4
    out[N] = dict(named=r, critical_points=sorted(crit), verdict='PASS' if ok else 'FAIL')
json.dump(out, open('field_tests/results/d2288_ring_removal.json', 'w'), indent=1)
for k, v in out.items(): print(k, v)
