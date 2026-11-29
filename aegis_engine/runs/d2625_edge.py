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
CA = 1.682; deltas = sorted(set(x['delta'] for x in S1 if x['delta'] > 0.024)); rows = []
for m32 in (1e13, 1e14):
    for d in deltas:
        mu = K.M_VOL_COEFF*m32/math.sqrt(1.920e4)/K.H_INF; r = r_of(d, mu); H0 = mu/release.MH_STOP
        o = decays.observables(3*H0*H0*(1 - r), 3*H0*H0*r, mu)
        Gphi = 2*mu**3*(K.H_INF/K.MP)**2/(48*math.pi); s = r*math.sqrt(decays.GINF/Gphi)
        act = o['dN'] - 0.134*o['D']**(-4/3); sat = (43/7)*1.0*(10.75/K.gstar(o['T_end']))**(1/3)
        pade = CA*s/(1 + CA*s/sat); rows.append(dict(m32=m32, delta=d, r=r, s=s, actual=act, sat=sat, T_end=o['T_end'], pade=pade, pade_err=pade/act - 1, frac=act/sat))
        print(f"{m32:.0e} d={d:.3f} r={r:.3g} s={s:.3g} dN={act:.4f} sat={sat:.3f} frac={act/sat:.4f} pade_err={pade/act - 1:+.3f}", flush=True)
G1p = [x for x in rows if x['s'] >= 100]; G1 = bool(G1p) and all(abs(x['frac'] - 1) <= 0.03 for x in G1p)
G2 = True; sh = {}
for m in (1e13, 1e14):
    R = sorted([x for x in rows if x['m32'] == m], key=lambda x: x['s'])
    G2 &= all(R[i]['actual'] <= R[i + 1]['actual'] for i in range(len(R) - 1)) and all(x['actual'] <= 1.01*x['sat'] for x in R)
    f = [x['frac'] for x in R]; ls = [math.log(x['s']) for x in R]
    sh[m] = math.exp(float(np.interp(0.5, f, ls))) if min(f) < 0.5 < max(f) and all(f[i] <= f[i + 1] for i in range(len(f) - 1)) else None
G3 = all(v is not None and abs(v/1.699 - 1) <= 0.2 for v in sh.values()); G4 = max(abs(x['pade_err']) for x in rows)
out = dict(rows=rows, G1=G1, G1_points=len(G1p), G2=bool(G2), s_half=sh, G3=G3, G4_max_err=G4, G4_pass=G4 <= 0.05, lock='PREREG_D2625_ZMID_EDGE_KNEE')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2625_edge_knee.json'), 'w'), indent=1, default=str)
print('G1', G1, len(G1p), 'G2', G2, 's_half', sh, 'G3', G3, 'G4', G4)
