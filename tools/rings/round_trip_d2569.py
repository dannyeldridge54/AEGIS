"""D2569 (PREREG_D2569_ROUND_TRIP): backwards / forwards twice at the stable field (S3 chain)."""
import json, math, os, time
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
Hx = ns['H']; K = 4*(2*math.pi)**3; VOL = 1.1e4; AS0 = 0.11446
def fwd(chi, dn, a_s):
    d3 = 1/AS0 - 1/a_s; E = ns['ev'](d3, dn, dict(Hx.ADOPTED, C=chi/(K*VOL))); p = ns['pulls'](E)
    t = {x['id']: x for x in E['terms']}
    return dict(n_s=t['n_s']['ours'], alpha_s=t['alpha_s']['ours'], dN=dn, DH=p['pull_DH'], Yp=p['pull_Yp'], running=t['running']['ours'], theta12=t['theta12']['ours'], pulls=p)
def back(target, chi0, dn0, a0):
    chi = brentq(lambda c: fwd(c, dn0, a0)['n_s'] - target['n_s'], 2, 30, xtol=1e-6)
    dn = brentq(lambda d: fwd(chi0, d, a0)['DH'] - target['DH'], 0.0, 0.6, xtol=1e-7)
    a = brentq(lambda x: fwd(chi0, dn0, x)['alpha_s'] - target['alpha_s'], 0.110, 0.125, xtol=1e-8)
    return chi, dn, a
t0 = time.time(); out = {}
D0 = (12.0, 0.134, 0.1175); F0 = fwd(*D0); out['pass0'] = dict(dials=D0, outputs={k: v for k, v in F0.items() if k != 'pulls'})
ok = True; cur = D0; Fcur = F0
for cyc in (1, 2):
    rb = back(Fcur, *cur); out[f'pass{2*cyc-1}_backwards'] = dict(recovered=rb, rel_err=[abs(r/d - 1) for r, d in zip(rb, D0)])
    ok &= all(abs(r/d - 1) < 0.01 for r, d in zip(rb, D0))
    Fn = fwd(*rb); dev = {k: abs(Fn[k] - F0[k]) for k in ('n_s', 'alpha_s', 'DH', 'Yp', 'running', 'theta12')}
    ok &= all((abs(Fn[k]/F0[k] - 1) < 1e-3) if k in ('n_s', 'alpha_s', 'running', 'theta12') else (dev[k] < 0.01) for k in dev)
    out[f'pass{2*cyc}_forwards'] = dict(outputs={k: v for k, v in Fn.items() if k != 'pulls'}, abs_dev=dev); cur, Fcur = rb, Fn
    print('cycle', cyc, 'recovered', rb, 'dev', dev, round(time.time() - t0), 's', flush=True)
terms = {x['id']: x for x in ns['ev'](1/AS0 - 1/0.1175, 0.134, dict(Hx.ADOPTED, C=12/(K*VOL)))['terms']}
obs = dict(n_s=terms['n_s']['mu'], alpha_s=terms['alpha_s']['mu'], DH=0.0)
chi_d = brentq(lambda c: fwd(c, 0.134, 0.1175)['n_s'] - obs['n_s'], 2, 30, xtol=1e-6)
dn_d = brentq(lambda d: fwd(12, d, 0.1175)['DH'], 0.0, 0.6, xtol=1e-7)
a_d = brentq(lambda x: fwd(12, 0.134, x)['alpha_s'] - obs['alpha_s'], 0.110, 0.125, xtol=1e-8)
out['data_round_trip'] = dict(observed=obs, chi=chi_d, dNeff=dn_d, alpha_s_threshold_value=a_d, geometry=dict(chi=12, dNeff=0.134, alpha_s=0.1175))
out['verdict'] = 'CLOSES' if ok else 'DOES-NOT-CLOSE'
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2569_round_trip.json'), 'w'), indent=1, default=float)
print(out['verdict'], 'data:', out['data_round_trip'], round(time.time() - t0), 's')
