"""D2540 (PREREG_D2540_NEFF_REDO)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
d3 = 1/0.11446 - 1/0.1175
x = 1 - 9*(3**0.5/2)/28.0
bands = {}
for lab, ratio in (('no_gaugino', 8), ('gaugino_open', 14)):
    for xl, xx in (('x=1', 1.0), (f'x={x:.3f}', x)):
        r = ratio*xx**2; bands[f'{lab},{xl}'] = (3.12/r, 3.48/r)
out = dict(x=x, bands=bands, engine={})
for k, (lo, hi) in bands.items():
    res = {}
    for dn in (lo, hi):
        p = ns['pulls'](ns['ev'](d3, dn)); res[f'{dn:.3f}'] = dict(unmet=ns['unmet'](p), N_eff=p['dNeff'], Yp=p['pull_Yp'], DH=p['pull_DH'])
    out['engine'][k] = dict(rows=res, verdict='PASS' if all(not v['unmet'] for v in res.values()) else 'FAIL')
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2540_neff_redo.json'), 'w'), indent=1, default=float)
print('x', round(x, 4))
for k, v in out['engine'].items(): print(k, [round(b, 3) for b in bands[k]], v['verdict'], {d: (r['unmet'], round(r['N_eff'], 2), round(r['Yp'], 2), round(r['DH'], 2)) for d, r in v['rows'].items()})
