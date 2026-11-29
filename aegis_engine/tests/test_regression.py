"""Regression: the package must reproduce locked numbers before it replaces the old scripts (PREREG_D2613)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from aegis_engine.fields import volume as Vm, release
from aegis_engine import compass, store
from concurrent.futures import ProcessPoolExecutor
def _rel(args): mu, d = args; return release.run(mu, d)
if __name__ == '__main__':
    out = dict(x_min=Vm.X_MIN, x_min_ref=19201.050171423627, m2=Vm.M2, m2_ref=None, cases=[])
    ref = {0.01: 2.868e-06, 0.1: 8.034e-04, 0.5: 1.963e-01}   # D2605 (mu = 0.00333 and 0.0566 rows; k = 1)
    import time; t = time.time()
    with ProcessPoolExecutor(2) as ex: res = list(ex.map(_rel, [(0.0566, d) for d in ref]))
    for (d, rv), r in zip(ref.items(), res):
        out['cases'].append(dict(delta=d, r1=r['r1'], ref=rv, rel=abs(r['r1']/rv - 1), held=r['held'], nfev=r['nfev'], mirror=r['mirror']))
    out['seconds'] = time.time() - t
    out['x_min_ok'] = abs(Vm.X_MIN/19201.050171423627 - 1) < 1e-6
    out['pass'] = out['x_min_ok'] and all(c['rel'] < 0.02 for c in out['cases'])
    for c in out['cases']: store.put('release', 'pkg-1', dict(mu=0.0566, delta=c['delta'], beta=1.5, k=1.0), c, category='hold/release', lock='PREREG_D2613')
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', '..', 'field_tests', 'results', 'd2613_regression.json'), 'w'), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))
