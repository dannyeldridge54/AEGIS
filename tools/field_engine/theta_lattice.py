"""D2287: Gaussian lattice energy over the shape plane (see PREREG_D2287)."""
import json, random
import mpmath as mp
mp.mp.dps = 30
def theta(x, y, a, N=12):
    s = mp.mpf(0)
    for m in range(-N, N+1):
        for n in range(-N, N+1):
            if m or n: s += mp.exp(-mp.pi*a*((m*x+n)**2 + (m*y)**2)/y)
    return s
out = {}
pts = {'rho': (mp.mpf(-0.5), mp.sqrt(3)/2), 'i': (mp.mpf(0), mp.mpf(1))}
for a in (0.5, 1, 2):
    f = lambda x, y: theta(x, y, a); r = {}
    for name, (x0, y0) in pts.items():
        f0 = f(x0, y0); gx = mp.diff(f, (x0, y0), (1, 0)); gy = mp.diff(f, (x0, y0), (0, 1))
        xx = mp.diff(f, (x0, y0), (2, 0)); yy = mp.diff(f, (x0, y0), (0, 2)); xy = mp.diff(f, (x0, y0), (1, 1))
        r[name] = dict(f=float(f0), grad_rel=float(mp.sqrt(gx**2+gy**2)*y0/f0), xx=float(y0**2*xx/f0), yy=float(y0**2*yy/f0), xy=float(abs(xy)*y0**2/f0))
    random.seed(2); mir = max(float(abs(f(x, y) - f(-x, y))) for x, y in [(random.uniform(-.5, .5), random.uniform(.9, 1.6)) for _ in range(3)])
    ok = (r['rho']['grad_rel'] < 1e-10 and r['i']['grad_rel'] < 1e-10 and r['rho']['xx'] > 0 and abs(r['rho']['xx']-r['rho']['yy']) < 1e-8
          and r['rho']['xy'] < 1e-8 and r['i']['xx']*r['i']['yy'] < 0 and r['i']['xy'] < 1e-8 and r['rho']['f'] < r['i']['f'] and mir < 1e-20)
    out[str(a)] = dict(r, mirror_max_diff=mir, verdict='PASS' if ok else 'FAIL')
json.dump(out, open('field_tests/results/d2287_theta_lattice.json', 'w'), indent=1)
for k, v in out.items(): print(k, v)
