"""D2516: layered engine run (PREREG_D2516)."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hex as H
from scipy.optimize import brentq, minimize_scalar
AS0 = 0.11446; DN = [0.0]
_orig = H.Dark.run
def dark_run(self, bus):
    out = _orig(self, bus); bus.put(self.name, 'dNeff', DN[0], 'LAYER3'); return out
H.Dark.run = dark_run
def ev(d3, dn, knobs=None):
    H.AS_ENGINE = 1/(1/AS0 - d3); DN[0] = dn; H._bbn.cache_clear() if hasattr(H._bbn, 'cache_clear') else None
    E = H.evaluate(dict(knobs or H.ADOPTED))
    for t in E['terms']:
        if t['id'] == 'dNeff': t['ours'] = dn
    return E
def pulls(E):
    p = {}
    for t in E['terms']:
        x = t['ours']; k = t.get('kind')
        if k == 'gauss': p[t['id']] = (x - t['mu'])/t['sigma']
        elif k == 'upper': p[t['id']] = 'ok' if x <= t['bound'] else 'FAIL'
        elif k == 'lower': p[t['id']] = 'ok' if x >= t['bound'] else 'FAIL'
        elif k == 'band': p[t['id']] = 'ok' if t.get('lo', -1e99) <= x <= t.get('hi', 1e99) else 'FAIL'
    loc = E['local'].get('N1 nuclear', {}); p['pull_Yp'] = loc.get('pull_Yp'); p['pull_DH'] = loc.get('pull_DH'); return p
def unmet(p): return [k for k, v in p.items() if (v == 'FAIL') or (isinstance(v, float) and abs(v) > 2)]
L = {}
E2 = ev(0.0, 0.0); p2 = pulls(E2); L['layer2'] = dict(pulls=p2, unmet=unmet(p2), target=E2['target'])
d3 = 0.0
if 'alpha_s' in L['layer2']['unmet']:
    f = lambda x: pulls(ev(x, 0.0))['alpha_s']
    d3_small = brentq(lambda x: f(x) + 1.999, 0.0, 1.0); d3_centre = brentq(f, 0.0, 1.0); d3 = d3_small
    L['3a'] = dict(Delta3_smallest=d3_small, Delta3_centred=d3_centre, alpha_s_smallest=1/(1/AS0 - d3_small), alpha_s_centred=1/(1/AS0 - d3_centre))
p = pulls(ev(d3, 0.0)); dn = 0.0
if 'pull_DH' in unmet(p):
    def worst(x): q = pulls(ev(d3, x)); return max(abs(q['pull_DH']), abs(q['pull_Yp']), abs(q['dNeff']))
    r = minimize_scalar(worst, bounds=(0.0, 0.5), method='bounded', options=dict(xatol=1e-4)); dn = float(r.x)
    L['3b'] = dict(DeltaNeff=dn, worst_pull=float(r.fun))
Ef = ev(d3, dn); pf = pulls(Ef); uf = unmet(pf)
L['3c'] = 'not needed' if not uf else dict(still_unmet=uf)
moved = (1 if d3 else 0) + (1 if dn else 0)
out = dict(layers=L, final=dict(pulls=pf, unmet=uf, target=Ef['target'], dials_moved=moved, Delta3=d3, DeltaNeff=dn, alpha_s=1/(1/AS0 - d3)),
           verdict='PASS' if not uf else 'FAIL')
json.dump(out, open(os.path.join(H.AEGIS, 'field_tests/results/d2516_layered.json'), 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
