"""D2614 (PREREG_D2614_PACKAGE_RESPONSE)."""
import json, math, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from aegis_engine import store, compass, constants as K
from aegis_engine.fields import release, decays
VER = 'pkg-2-rosc200'
def one(args):
    mu, d, N0, meth, rt = args
    inp = dict(mu=mu, delta=d, beta=1.5, k=1.0, N0=N0, method=meth, rtol=rt, stop=release.MH_STOP)
    hit = store.get('release', VER, inp)
    if hit: return dict(hit, **inp)
    r = release.run(mu, d, N0=N0, method=meth, rtol=rt); store.put('release', VER, inp, r, category='hold/response', lock='PREREG_D2614'); return dict(r, **inp)
def v3fn(meth, rt, d=None): return one((0.0566, d, -1.0, meth, rt))['r_osc']
class V3:
    def __init__(self, d): self.d = d
    def __call__(self, meth, rt): return one((0.0566, self.d, -1.0, meth, rt))['r_osc']
if __name__ == '__main__':
    t0 = time.time(); D = list(np.logspace(math.log10(0.005), math.log10(0.6), 16)); MU = [0.0566, 0.3, 0.94]
    with ProcessPoolExecutor(2) as ex:
        S1 = list(ex.map(one, [(m, d, -1.0, 'Radau', 1e-9) for m in MU for d in D]))
        S2 = list(ex.map(one, [(0.00333, d, -1.0, 'Radau', 1e-9) for d in (0.01, 0.1, 0.3)]))
        S4 = list(ex.map(one, [(m, 0.1, -5.0, 'Radau', 1e-9) for m in MU]))
    cur = {}
    for r in S1: cur.setdefault(r['mu'], []).append((r['delta'], r['r_osc'], r['held']))
    def r_of(d, mu):
        mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(x[0]) for x in sorted(cur[m])], [math.log(max(x[1], 1e-300)) for x in sorted(cur[m])])) for m in mus]
        return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
    s2 = [dict(delta=x['delta'], r=x['r_osc'], ref=r_of(x['delta'], 0.0566), rel=abs(x['r_osc']/r_of(x['delta'], 0.0566) - 1)) for x in S2]
    s4 = [dict(mu=x['mu'], r=x['r_osc'], ref=r_of(0.1, x['mu']), rel=abs(x['r_osc']/r_of(0.1, x['mu']) - 1)) for x in S4]
    S3 = {}
    for m32 in (5e12, 2e13, 8.5e13, 3.5e14, 1.41e15):
        mu = K.M_VOL_COEFF*m32/math.sqrt(K.VOL_ADS)/K.H_INF; rows = []
        for d in np.logspace(math.log10(0.005), math.log10(0.6), 120):
            r = r_of(d, mu); H = mu/release.MH_STOP; o = decays.observables(3*H*H*(1 - r), 3*H*H*r, mu)
            held = bool(np.interp(math.log(d), [math.log(x[0]) for x in sorted(cur[min(cur, key=lambda m: abs(math.log(m/mu)))])], [float(x[2]) for x in sorted(cur[min(cur, key=lambda m: abs(math.log(m/mu)))])]) > 0.5)
            rows.append(dict(delta=float(d), r=r, D=o['D'], dN=o['dN'], held=held, ok=bool(held and K.WINDOWS_DNEFF[0] <= o['dN'] <= K.WINDOWS_DNEFF[1] and o['D'] <= 1e3)))
        dm = 0.0
        for x in rows:
            if x['ok']: dm = x['delta']
            else: break
        fail = next((x for x in rows if not x['ok']), None)
        S3[f'{m32:.3g}'] = dict(mu=mu, delta_max=dm, first_fail=None if not fail else dict(delta=fail['delta'], held=fail['held'], dN=fail['dN'], D=fail['D']),
                                dN_1pct=float(np.interp(0.01, [x['delta'] for x in rows], [x['dN'] for x in rows])), D_1pct=float(np.interp(0.01, [x['delta'] for x in rows], [x['D'] for x in rows])))
    GC = []
    for d in (0.01, 0.1, 0.3):
        v1 = r_of(d, 0.0566); v2 = (math.sqrt(2/3)*d)**2/6
        rec = compass.triangulate(v1, v2, V3(d), workers=2); rec.update(delta=d, category='hold/response/compass'); GC.append(rec)
    ref = sorted(cur[0.0566]); n, lnA = np.polyfit(np.log([x[0] for x in ref]), np.log([x[1] for x in ref]), 1)
    ok = all(x['rel'] < 0.02 for x in s2) and all(x['rel'] < 0.02 for x in s4)
    out = dict(S1=S1, S2=s2, S4=s4, S3=S3, GC=GC, fit=dict(A=float(math.exp(lnA)), n=float(n)), seconds=time.time() - t0, verdict='FAST-VALID' if ok else 'FAST-INVALID')
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', '..', 'field_tests', 'results', 'd2614_package_response.json'), 'w'), indent=1, default=float)
    print('S2', [round(x['rel'], 4) for x in s2], 'S4', [round(x['rel'], 4) for x in s4])
    for k, v in S3.items(): print('S3', k, 'delta_max', round(v['delta_max'], 4), 'first fail', v['first_fail'] and {kk: round(vv, 4) if isinstance(vv, float) else vv for kk, vv in v['first_fail'].items()}, 'dN(1%)', round(v['dN_1pct'], 4), 'D(1%)', round(v['D_1pct'], 3))
    for g in GC: print('GC', g['delta'], g['verdict'], round(g['spread'], 3), g['arrows'], g['rotation'], 'V1', g['V1'], 'V2', g['V2'], 'V3', g['V3'])
    print('fit', out['fit'], 'seconds', round(out['seconds'], 1), out['verdict'])
