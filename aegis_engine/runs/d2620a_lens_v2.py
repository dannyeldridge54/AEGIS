"""D2620 (PREREG_D2620_FRACTAL_LENS)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import numpy as np
from aegis_engine import lens
from aegis_engine.fields import release
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); out = {}
r = release.run(0.0566, 0.1, probes='raw'); R = r['probes']['raw']; N = np.asarray(R['N']); sel = np.linspace(0, len(N) - 1, 3000).astype(int)
cols = dict(force_bond=np.abs(R['fb'][sel]), force_hold=np.abs(R['fh'][sel]), curv_bond=R['curv_bond'][sel], curv_hold=R['curv_hold'][sel], heat=R['heat'][sel], bond_work=np.abs(R['bondwork'][sel]))
x1 = N[sel] - N[sel][0] + 1e-3
out['T1'] = lens.scan('release_trace', x1, cols, lock='PREREG_D2620+DEVIATIONS')
S1 = [x for x in json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1'] if x['mu'] == 0.0566]
S1.sort(key=lambda x: x['delta']); out['T2'] = lens.scan('residual_law', [x['delta'] for x in S1], dict(r=[x['r_osc'] for x in S1]), lock='PREREG_D2620+DEVIATIONS')
cy = sorted(json.load(open(os.path.join(ROOT, 'geometry/cy_index_v2.json')))['by_hash'].values(), key=lambda s: s['hodge'][0])
out['T3'] = lens.scan('cy_hodge', [s['hodge'][0] for s in cy], dict(h21=[max(s['hodge'][1], 1e-9) for s in cy]),
                      integer_cols=[('h11', [s['hodge'][0] for s in cy]), ('h21', [s['hodge'][1] for s in cy]), ('chi', [s['chi'] for s in cy]), ('degree', [s['d'] for s in cy])], lock='PREREG_D2620+DEVIATIONS')
mp = [f['p'] for f in json.load(open(os.path.join(ROOT, 'geometry/mersenne_index_v2.json')))['found']]
out['T4'] = lens.scan('mersenne_exponents', list(range(1, len(mp) + 1)), dict(p=mp), integer_cols=[('p', mp)], lock='PREREG_D2620+DEVIATIONS')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2620a_fractal_lens_v2.json'), 'w'), indent=1, default=float)
def show(k):
    t = out[k]; print('==', k, t['name'], 'n', t['n'], 'hash', t['hash'])
    print('  crossings', len(t['crossings']), [(c['a'], c['b'], round(c['x'], 3)) for c in t['crossings'][:6]])
    for c, s in t['scaling'].items():
        if s: print('  scaling', c, round(s['exponent'], 3), s['compass']['verdict'], round(s['compass']['spread'], 3), 'breaks', [round(b, 3) for b in s['breakpoints'][:5]])
    for c, s in t['log_periodic'].items():
        if s: print('  logper', c, s['verdict'], 'lambda', round(s.get('lambda_ratio', float('nan')), 3), 'p', s.get('p_value', s.get('n')))
    print('  hurst', {c: (round(v, 3) if v else v) for c, v in t['hurst'].items()})
    for c, s in t['integers'].items(): print('  ints', c, s and {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in s.items()})
for k in out: show(k)
