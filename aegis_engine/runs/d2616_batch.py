"""D2616 (PREREG_D2616_BATCH_U9_U11)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import numpy as np
from aegis_engine import constants as K, store
from aegis_engine.fields import decays, release
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
S1 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1']
cur = {}
for r in S1: cur.setdefault(r['mu'], []).append((r['delta'], r['r_osc'], r['held']))
def r_of(d, mu):
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(x[0]) for x in sorted(cur[m])], [math.log(max(x[1], 1e-300)) for x in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
out = dict(U9={}, U11={})
for name, vol in (('Vol_up_2', 1.920e4), ('Vol_up_4/3', 1.400e4), ('Vol_AdS', K.VOL_ADS)):
    Ms = K.G_S**0.25*K.MP/math.sqrt(4*math.pi*vol); KK = Ms/vol**(1/6)
    lo = 0.1*K.C_K*K.MP/vol; hi = min(100*K.C_K*K.MP/vol, KK)
    rows = {}
    for m32 in (lo, 1e13, 1e14, hi):
        if not (lo <= m32 <= hi): continue
        mu = K.M_VOL_COEFF*m32/math.sqrt(vol)/K.H_INF; dm = 0.0; dN1 = None
        for d in np.logspace(math.log10(0.005), math.log10(0.6), 120):
            r = r_of(d, mu); H = mu/release.MH_STOP; o = decays.observables(3*H*H*(1 - r), 3*H*H*r, mu)
            if abs(d - 0.01) < 0.0006 or (dN1 is None and d > 0.01): dN1 = o['dN']
            if K.WINDOWS_DNEFF[0] <= o['dN'] <= K.WINDOWS_DNEFF[1] and o['D'] <= 1e3: dm = float(d)
            else: break
        rows[f'{m32:.3g}'] = dict(mu=mu, delta_max=dm, dN_1pct=dN1)
    out['U9'][name] = dict(Vol=vol, M_s=Ms, M_KK_a=KK, window=[lo, hi], window_ok=lo < hi, rows=rows)
m3, v, YB, minf = 0.050e-9, 174.0, K.YB_TARGET, 4.40e12
def epsDI(M1): return 3*M1*m3/(16*math.pi*v*v)
for Trh in (3.7e8, 5e8, 8.9e8):
    therm = Trh >= 1e9
    rows = []
    for M1 in np.logspace(9, math.log10(minf/2*0.999), 40):
        if M1 <= Trh: continue
        Br = YB/((28/79)*epsDI(M1)*1.5*Trh/minf); rows.append(dict(M1=float(M1), Br_min=float(Br), feasible=Br <= 1))
    best = min(rows, key=lambda x: x['Br_min']); vN = min(rows, key=lambda x: abs(math.log(x['M1']/1.84e11)))
    out['U11'][f'T_rh={Trh:.2g}'] = dict(thermal_possible=therm, Br_min_best=best, at_v6_M_N=vN, feasible_any=any(x['feasible'] for x in rows))
out['verdict'] = dict(U9={k: v['window'] for k, v in out['U9'].items()}, U11='THERMAL-FAILS (T_rh < 1e9 across the v6 band); NONTHERMAL-NEEDS Br_N >= ' + f"{min(x['Br_min_best']['Br_min'] for x in out['U11'].values()):.3g}")
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2616_batch.json'), 'w'), indent=1, default=float)
for k, v in out['U9'].items(): print(k, f"M_s {v['M_s']:.3g} M_KK {v['M_KK_a']:.3g} window {v['window'][0]:.3g}-{v['window'][1]:.3g}", {kk: (round(vv['delta_max'], 4), round(vv['dN_1pct'], 4) if vv['dN_1pct'] else None) for kk, vv in v['rows'].items()})
for k, v in out['U11'].items(): print(k, 'thermal', v['thermal_possible'], 'best', {kk: f'{vv:.3g}' if isinstance(vv, float) else vv for kk, vv in v['Br_min_best'].items()}, 'at M_N 1.84e11', f"{v['at_v6_M_N']['Br_min']:.3g}")
print(out['verdict'])
