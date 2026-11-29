"""D2466: E(tau,3/2)+E(3tau,3/2) at the Fricke point and controls (PREREG_D2466)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'serapis_calc'))
import shapes
S, H, N = 1.5, 1e-4, 3
def E3(x, y): return shapes.E(complex(x, y), S) + shapes.E(complex(N*x, N*y), S)
def grad(x, y): return ((E3(x+H, y)-E3(x-H, y))/(2*H), (E3(x, y+H)-E3(x, y-H))/(2*H))
def hess(x, y):
    f0 = E3(x, y); xx = (E3(x+H, y)-2*f0+E3(x-H, y))/H**2; yy = (E3(x, y+H)-2*f0+E3(x, y-H))/H**2
    xy = (E3(x+H, y+H)-E3(x+H, y-H)-E3(x-H, y+H)+E3(x-H, y-H))/(4*H*H); return xx, yy, xy
out = {}
pts = {'fricke': (0.0, 1/math.sqrt(3)), 'fixed_G03': (0.5, 1/(2*math.sqrt(3))), 'i': (0.0, 1.0), 'rho': (0.5, math.sqrt(3)/2)}
for k, (x, y) in pts.items():
    gx, gy = grad(x, y); e = E3(x, y); g = math.hypot(gx, gy)*y/e
    xx, yy, xy = hess(x, y); det = xx*yy - xy*xy
    typ = 'min' if det > 0 and xx > 0 else 'max' if det > 0 else 'saddle'
    F = (4/9)*y*y*(gx*gx + gy*gy)/(e*e)
    out[k] = dict(x=x, y=y, E3=e, rel_grad=g, critical=g < 1e-6, hessian=[xx, yy, xy], type=typ, F=F)
g = out['fricke']['rel_grad']
out['verdict'] = 'VACUUM AT SUSY POINT' if g < 1e-6 else 'NOT' if g > 1e-3 else 'UNCLEAR'
json.dump(out, open('field_tests/results/d2466_fricke32.json', 'w'), indent=1, default=float)
for k, v in out.items(): print(k, v)
