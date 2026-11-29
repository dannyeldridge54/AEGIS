import json, math, os, sys
import numpy as np
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, ROOT)
from aegis_engine import constants as K
from aegis_engine.fields import release, decays
S1 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1']
cur = {}
for x in S1: cur.setdefault(x['mu'], []).append((x['delta'], x['r_osc']))
def r_of(d, mu):
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(a) for a, b in sorted(cur[m])], [math.log(b) for a, b in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
SM = 0.5*1.2533141373155003*0.9391993506466255
def R_of(s): return brentq(lambda R: 4*math.log(R) - 4*math.log(s) - math.log1p(R), s*0.5, 10*s**(4/3) + 10)
def f_pred(s): y = SM*R_of(s); return y/(1 + y)
def f_pade(s): y = SM*s; return y/(1 + y)
rows = []
for m32 in (3e13, 5e13):
    for d in (0.04, 0.075, 0.105, 0.14, 0.2, 0.27, 0.37, 0.5):
        mu = K.M_VOL_COEFF*m32/math.sqrt(1.920e4)/K.H_INF; r = r_of(d, mu); H0 = mu/release.MH_STOP
        o = decays.observables(3*H0*H0*(1 - r), 3*H0*H0*r, mu)
        Gphi = 2*mu**3*(K.H_INF/K.MP)**2/(48*math.pi); s = r*math.sqrt(decays.GINF/Gphi)
        act = o['dN'] - 0.134*o['D']**(-4/3); sat = (43/7)*(10.75/K.gstar(o['T_end']))**(1/3); fe = act/sat
        rows.append(dict(m32=m32, delta=d, s=s, f_engine=fe, f_pred=f_pred(s), err=f_pred(s)/fe - 1, pade_err=f_pade(s)/fe - 1))
        print(f"{m32:.0e} d={d} s={s:.3g} f={fe:.4f} pred={f_pred(s):.4f} err={f_pred(s)/fe - 1:+.4f} pade={f_pade(s)/fe - 1:+.4f}", flush=True)
old = json.load(open(os.path.join(ROOT, 'field_tests/results/d2625_edge_knee.json')))['rows']
V3 = max(abs(f_pred(x['s'])/x['frac'] - 1) for x in old)
mx = max(abs(x['err']) for x in rows)
out = dict(rows=rows, max_err=mx, verdict='PASS' if mx <= 0.04 else 'FAIL', pade_max=max(abs(x['pade_err']) for x in rows), V3_old_max=V3, lock='PREREG_D2626_UNIVERSAL_F')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2626_universal_f.json'), 'w'), indent=1)
print(out['verdict'], mx, 'pade', out['pade_max'], 'V3 old', V3)
