import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, ROOT)
from aegis_engine import constants as K
from aegis_engine.fields import release, decays
S1 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1']
cur = {}
for x in S1: cur.setdefault(x['mu'], []).append((x['delta'], x['r_osc']))
def r_of(d, mu):
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(a) for a, b in sorted(cur[m])], [math.log(b) for a, b in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
rows = []
for m32, d in [(5e12, .01), (3e13, .01), (3e14, .01), (6e14, .01), (1e13, .02), (1e14, .02)]:
    mu = K.M_VOL_COEFF*m32/math.sqrt(1.920e4)/K.H_INF; r = r_of(d, mu); H0 = mu/release.MH_STOP
    o = decays.observables(3*H0*H0*(1 - r), 3*H0*H0*r, mu)
    Gphi = 2*mu**3*(K.H_INF/K.MP)**2/(48*math.pi); dom = Gphi < decays.GINF
    act = o['dN'] - 0.134*o['D']**(-4/3); pred = 1.65*r*math.sqrt(decays.GINF/Gphi) if dom else float('nan')
    gm = (2/3)*math.log(H0/decays.GINF) + 0.5*math.log(decays.GINF/Gphi) if dom else (2/3)*math.log(H0/Gphi)
    v3 = 1.65*r*math.exp(gm)
    rows.append(dict(m32=m32, delta=d, r=r, in_domain=dom, actual=act, pred=pred, err=pred/act - 1 if dom else None, V3_matter_gap_over_actual=v3/act, D=o['D']))
sc = [x for x in rows if x['in_domain']]
out = dict(rows=rows, scored=len(sc), max_err=max(abs(x['err']) for x in sc), verdict='PASS' if sc and all(abs(x['err']) <= 0.10 for x in sc) else 'FAIL', lock='PREREG_D2621_ZMID_PREDICTOR')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2621_zmid_predictor.json'), 'w'), indent=1)
for x in rows: print(f"{x['m32']:.1e} d={x['delta']} r={x['r']:.3g} dom={x['in_domain']} act={x['actual']:.4g} pred={x['pred']:.4g} err={x['err']} V3/act={x['V3_matter_gap_over_actual']:.3g}")
print(out['verdict'], out['max_err'])
