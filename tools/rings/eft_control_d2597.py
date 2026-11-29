"""D2597 (PREREG_D2597_EFT_CONTROL)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'sets5_8_d2596.py')).read().split("res['S8'] = {")[0]
G = {'__name__': 'm', '__file__': os.path.join(HERE, 'sets5_8_d2596.py')}; exec(src, G)
F = G['F']; MP, VOL, m3nu, vEW, YB0, MS = G['MP'], G['VOL'], G['m3nu'], G['vEW'], G['YB0'], F['MS']
KK = dict(a=MS/VOL**(1/6), b=MP/VOL**(2/3))
def Ybar(q, n):
    mv, T, M1 = q['m_vol'], q['T_R'], q['M1']
    if not (mv > 2*M1 and M1 > T): return 0.0
    Gv, Ga = G['widths'](mv, q['Z']); GN = n*n*mv*M1**2*(1 - 4*M1**2/mv**2)**1.5/(16*math.pi*MP**2); Br = GN/(Gv + Ga + GN)
    return (28/79)*3*M1*m3nu/(16*math.pi*vEW**2)*(3*T/(4*mv))*2*Br
def layers_for(n, kk):
    layers, H = F['make_layers']()
    def baryo(q): return Ybar(q, n) >= YB0 or (q['T_R'] >= q['M1'] >= 1e9 and 0.96e-2*3*q['M1']*m3nu/(16*math.pi*vEW**2)*0.01 >= 6.1e-10)
    out = []
    for nm, fn in layers:
        out.append((nm, baryo) if nm.startswith('L7') else (nm, fn))
        if nm.startswith('L4'): out.append(('L4b KK control', lambda q, kk=kk, H=H: q['m32'] < kk and q['m_vol'] < kk and H < kk))
    return out, H
res = dict(M_KK=KK, runs={})
_, H = F['make_layers'](); P, Q = F['points'](H)
for (a, z, b), q in zip(P, Q): q['Z'] = z
for est, kk in KK.items():
    for n in (1, 2, 3, 4):
        L, _ = layers_for(n, kk); rows, alive = F['cascade'](P, Q, L)
        r = dict(fraction=rows[-1]['fraction'], median=rows[-1].get('median'))
        if alive.any(): S = P[alive]; r['ranges'] = dict(log_m32=[S[:, 0].min(), S[:, 0].max()], Z=[S[:, 1].min(), S[:, 1].max()], log_M1=[S[:, 2].min(), S[:, 2].max()])
        res['runs'][f'{est}_n={n}'] = r
res['min_n'] = {est: next((n for n in (1, 2, 3, 4) if res['runs'][f'{est}_n={n}']['fraction'] > 0), None) for est in KK}
# reverse requirement: continuous n at m3/2 just below M_KK(a), Z = 2, best M1
m32 = KK['a']*0.999; mv = 0.348*m32/math.sqrt(VOL); phi0 = 1.0 if mv < H else min(1.0, (H/mv)**2); q0 = dict(F['model'](m32, 2.0, phi0), m32=m32, Z=2.0)
def best_Y(n): return max(Ybar(dict(q0, M1=10**b), n) for b in np.linspace(8, math.log10(mv/2) - 1e-6, 400))
lo, hi = 0.0, 50.0
if best_Y(hi) < YB0: n_req = None
else:
    while hi - lo > 1e-4:
        m = (lo + hi)/2
        if best_Y(m) >= YB0: hi = m
        else: lo = m
    n_req = hi
res['n_required_at_KK_a'] = n_req
fa = res['min_n']['a']; fb = res['min_n']['b']
res['verdict'] = 'CONTROLLED' if fa else ('EDGE-ONLY' if fb else 'UNCONTROLLED')
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2597_eft_control.json'), 'w'), indent=1, default=float)
print('M_KK', {k: f'{v:.3g}' for k, v in KK.items()})
for k, r in res['runs'].items(): print(k, f"{100*r['fraction']:.4f}%", r.get('median'), r.get('ranges'))
print('min n', res['min_n'], 'n required at M_KK(a):', n_req, res['verdict'])
