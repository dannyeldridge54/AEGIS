"""D2617 (PREREG_D2617_GRAND_FOLD)."""
import json, math, os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import numpy as np
from aegis_engine.fields import hodge as Hc
from aegis_engine import store, constants as K
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
lay = {}; exec(open(os.path.join(ROOT, 'tools/geometry/layer2_d2552.py')).read().split('# sanity')[0], lay)
out = {}
# F1
lib = json.load(open(os.path.join(ROOT, 'geometry/cy_library_v1.json')))['all_models']
idx = json.load(open(os.path.join(ROOT, 'geometry/cy_index_v1.json')))['by_hash']
by_sig = {(tuple(s['weights']), s['d']): (h, s) for h, s in idx.items()}
rows = []; chi_ok = chi_n = agree = agree_n = 0
for r in lib:
    if not isinstance(r['chi'], int): continue
    mons = lay['monomials']([tuple(b) for b in r['struct']], r['exps'])
    try: hd, det = Hc.hodge(r['weights'], r['d'], mons)
    except Exception as e: hd, det = None, f'error {e}'
    cv = Hc.chi_vafa(r['weights'], r['d']); chi_n += 1; chi_ok += (cv == r['chi'])
    h, s = by_sig.get((tuple(r['weights']), r['d']), (None, {}))
    old = s.get('hodge')
    if old and hd: agree_n += 1; agree += (list(hd) == list(old))
    rec = dict(hash=h, weights=r['weights'], d=r['d'], chi=r['chi'], chi_vafa=cv, hodge=list(hd) if hd else None, why=None if hd else det, old_hodge=old, P2=s.get('P2'), curves=s.get('singular_curves'))
    rows.append(rec)
    if hd: store.put('hodge', 'reid-1', dict(weights=r['weights'], d=r['d'], struct=r['struct']), dict(h11=hd[0], h21=hd[1], chi=r['chi']), category='geometry/hodge', lock='PREREG_D2617')
done = [x for x in rows if x['hodge']]
out['F1'] = dict(n=len(rows), with_hodge=len(done), chi_vafa_matches=f'{chi_ok}/{chi_n}', agree_with_D2554=f'{agree}/{agree_n}',
                 carried={h: next((x for x in rows if x['hash'] == h), None) for h in ('0e52f78c5ce6', 'e300b44ea36f', '59cd5a95d4a1', '70ddd85daa95')},
                 window_P2=sorted([x for x in done if 12 <= x['chi'] <= 20 and x['P2']], key=lambda x: x['hodge'][0]),
                 failures={k: sum(1 for x in rows if x['why'] and str(x['why']).startswith(k)) for k in ('surface', 'no transverse', 'non-integer', 'error')})
compass = dict(V1_new_counter=out['F1']['with_hodge'], V2_D2554_overlap=out['F1']['agree_with_D2554'], V3_chi=out['F1']['chi_vafa_matches'],
               verdict='TRIANGULATED' if agree == agree_n and chi_ok == chi_n else 'SPLIT')
out['F1']['compass'] = compass
# F2: p = 2 at the top of the window (static engine of D2608 with Vol_up)
from aegis_engine.fields import volume as Vm
from scipy.optimize import minimize_scalar
TOL = {9.93e14: 0.3028, 5e14: float(np.interp(math.log(5e14), [math.log(1e14), math.log(9.93e14)], [0.1107, 0.3028]))}
F2 = {}
for m32, tol in TOL.items():
    mv = K.M_VOL_COEFF*m32/math.sqrt(1.920e4); Vi = 3*(K.H_INF/mv)**2*Vm.M2
    for beta in (1.5, 3, 5, 10):
        W = lambda f: Vm.V(f) + Vi*(Vm.X_MIN/Vm.x_of(f))**2*math.exp(min(beta*(f - Vm.PHI_MIN)**2, 700))
        fs = np.linspace(Vm.PHI_MIN - 3, Vm.PHI_BARRIER*0.999 + 0*Vm.PHI_MIN, 60000); ws = np.array([W(f) for f in fs]); dd = np.diff(ws)
        mins = [i + 1 for i in range(len(dd) - 1) if dd[i] < 0 and dd[i + 1] > 0]
        if not mins: F2[f'{m32:.3g},beta={beta}'] = dict(held=False); continue
        i = min(mins, key=lambda j: abs(fs[j] - Vm.PHI_MIN)); mis = abs(math.log(Vm.x_of(fs[i])/Vm.X_MIN))
        F2[f'{m32:.3g},beta={beta}'] = dict(held=True, misalign=mis, tol=tol, aligned=mis <= tol)
out['F2'] = F2; out['F2_verdict'] = 'P2-CLOSES' if any(v.get('aligned') for v in F2.values()) else 'P2-NEEDS-ZERO-BRACKET'
# F3: decoupling of the visible cycle
F3 = {}
for m32 in (2.72e12, 1e13, 1e14, 9.93e14):
    mv = K.M_VOL_COEFF*m32/math.sqrt(1.920e4); F3[f'{m32:.3g}'] = {'m_vol': mv, 'ratio_sigma_1e-3': 1.33e16*math.sqrt(1e-3)/mv, 'ratio_sigma_0.0116': 1.33e16*math.sqrt(0.0116)/mv}
mn = min(min(v['ratio_sigma_1e-3'], v['ratio_sigma_0.0116']) for v in F3.values()); out['F3'] = dict(rows=F3, min_ratio=mn, verdict='DECOUPLED' if mn >= 10 else 'COUPLED')
# F4: BBN pulls across the Delta N_eff band
R = os.path.join(ROOT, 'tools/rings'); src = open(os.path.join(R, 'four_engine_d2576.py')).read().split('F, itF =')[0]
E = {'__name__': 'm', '__file__': os.path.join(R, 'four_engine_d2576.py')}; exec(src, E); ns = E['ns']; d3 = 1/E['AS0'] - 1/E['DIALS']['alpha_s']
F4 = {}
for dN in (0.134, 0.152, 0.2, 0.257):
    p = ns['pulls'](ns['ev'](d3, dN, dict(E['Hx'].ADOPTED, C=12/(E['K']*1.920e4)))); F4[f'{dN}'] = dict(pull_DH=p['pull_DH'], pull_Yp=p['pull_Yp'], pull_Neff=p['dNeff'], unmet=ns['unmet'](p))
out['F4'] = F4; out['F4_verdict'] = 'BBN-PASS-ACROSS-BAND' if all(not v['unmet'] for v in F4.values()) else 'BBN-FAILS-SOMEWHERE'
# F5
c = out['F1']['carried']['0e52f78c5ce6']; out['F5'] = dict(shape='0e52f78c5ce6', hodge=c and c['hodge'], why=c and c['why'], chi=18, tilt_note='chi 18 between the centring 16 (u/x^4/3) and 20 (u/x^2), D2615')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2617_grand_fold.json'), 'w'), indent=1, default=str)
print('F1', {k: v for k, v in out['F1'].items() if k not in ('carried', 'window_P2')})
print('carried', {h: (v['hodge'], v['why'] if v and not v['hodge'] else None) if v else None for h, v in out['F1']['carried'].items()})
print('window chi 12-20 with P2 (by h11):', [(x['hash'], x['chi'], x['hodge']) for x in out['F1']['window_P2']][:12])
print('F2', out['F2'], out['F2_verdict']); print('F3', round(out['F3']['min_ratio'], 2), out['F3']['verdict']); print('F4', out['F4'], out['F4_verdict']); print('F5', out['F5'])
