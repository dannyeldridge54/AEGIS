"""D2556 (PREREG_D2556_GEOMETRY_FILLS_TILT)."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
Hx = ns['H']; d3 = 1/0.11446 - 1/0.1175; K = 4*(2*math.pi)**3; out = {}
for chi in (4, 6, 8, 12, 14):
    for vol in (1.03e4, 1.16e4):
        C = chi/(K*vol); kn = dict(Hx.ADOPTED, C=C)
        for dn in (0.0, 0.12):
            p = ns['pulls'](ns['ev'](d3, dn, kn)); u = ns['unmet'](p)
            out[f'chi={chi},Vol={vol:.3g},dN={dn}'] = dict(C=C, n_s=p.get('n_s'), r=p.get('r'), running=p.get('running'), unmet=u, verdict='PASS' if not u else 'FAIL')
win = sorted({int(k.split(',')[0][4:]) for k, v in out.items() if v['verdict'] == 'PASS' and 'dN=0.12' in k})
both = [c for c in win if all(out[f'chi={c},Vol={v:.3g},dN=0.12']['verdict'] == 'PASS' for v in (1.03e4, 1.16e4))]
res = dict(rows=out, chi_pass_both_volumes=both, verdict='GEOMETRY-FIT' if both else 'NONE')
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2556_geometry_tilt.json'), 'w'), indent=1, default=float)
for k, v in out.items(): print(k, f"C={v['C']:.3g}", 'n_s pull', round(v['n_s'], 2) if isinstance(v['n_s'], float) else v['n_s'], v['verdict'], v['unmet'])
print(res['verdict'], both)
