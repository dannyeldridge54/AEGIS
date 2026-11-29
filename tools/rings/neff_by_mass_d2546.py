"""D2546 (PREREG_D2546_NEFF_BY_MASS)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
d3 = 1/0.11446 - 1/0.1175; out = {}
for g in (106.75, 228.75):
    c = 43/7*(10.75/g)**(1/3)
    for x in (1.0, 0.86, 0.722):
        r = 12*x*x + 2; dn = c/r; res = []
        p = ns['pulls'](ns['ev'](d3, dn)); res = dict(dN=dn, unmet=ns['unmet'](p), N_eff=p['dNeff'], Yp=p['pull_Yp'], DH=p['pull_DH'])
        out[f'g*={g},x={x}'] = dict(coef=c, ratio=r, **res, verdict='PASS' if not res['unmet'] else 'FAIL')
v = out['g*=228.75,x=0.722']['verdict']
out['overall'] = 'OPEN-PASSABLE' if v == 'PASS' else 'FAIL'
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2546_neff_by_mass.json'), 'w'), indent=1, default=float)
for k, q in out.items():
    print(k, q if isinstance(q, str) else (round(q['coef'], 3), round(q['dN'], 3), q['verdict'], q['unmet'], round(q['N_eff'], 2), round(q['Yp'], 2), round(q['DH'], 2)))
