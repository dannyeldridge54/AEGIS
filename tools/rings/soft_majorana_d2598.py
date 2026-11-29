"""D2598 (PREREG_D2598_SOFT_MAJORANA)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'eft_control_d2597.py')).read().split('res = dict(M_KK=KK')[0]
G = {'__name__': 'm', '__file__': os.path.join(HERE, 'eft_control_d2597.py')}; exec(src, G)
F, KK, Ybar, VOL, MP, YB0, m3nu, vEW = G['F'], G['KK'], G['Ybar'], G['VOL'], G['MP'], G['YB0'], G['m3nu'], G['vEW']
layers, H = G['layers_for'](1.5, KK['a'])
def at(u):
    a, z, lk = u; m32 = 10**a; mv = 0.348*m32/math.sqrt(VOL); phi0 = 1.0 if mv < H else min(1.0, (H/mv)**2)
    return dict(F['model'](m32, z, phi0), m32=m32, Z=z, M1=10**lk*m32/math.sqrt(VOL), phi0=phi0, kappa=10**lk)
def passes(u): q = at(u); return all(fn(q) for _, fn in layers)
LM, ZS, LK = np.linspace(9, 16, 113), np.linspace(0, 3, 61), np.linspace(-3, 0, 31)
Pp, Qq = [], []
for a in LM:
    for z in ZS:
        base = at((a, z, 0.0))
        for lk in LK: Pp.append((a, z, lk)); Qq.append(dict(base, M1=10**lk*base['m32']/math.sqrt(VOL), kappa=10**lk))
P = np.array(Pp); rows, alive = F['cascade'](P, Qq, layers)
res = dict(cascade=[dict(layer=r['layer'], fraction=r['fraction']) for r in rows if r['ratio'] < 1], final_fraction=rows[-1]['fraction'])
if alive.any():
    S = P[alive]; med = np.median(S, axis=0).tolist()
    res['ranges'] = dict(log_m32=[S[:, 0].min(), S[:, 0].max()], Z=[S[:, 1].min(), S[:, 1].max()], log_kappa=[S[:, 2].min(), S[:, 2].max()])
    start = med if passes(med) else S[len(S)//2].tolist()
    lo, hi = [9, 0, -3], [16, 3, 0]; edges = {}
    for i, nm in enumerate(['log_m32', 'Z', 'log_kappa']):
        for side, end in (('low', lo[i]), ('high', hi[i])):
            u = list(start); u[i] = end
            if passes(u): edges[f'{nm}_{side}'] = dict(edge=end, at_range_end=True); continue
            a, b = start[i], end
            while abs(b - a) > 1e-6:
                m = (a + b)/2; um = list(start); um[i] = m
                if passes(um): a = m
                else: b = m
            e = (a + b)/2; d = 1e-4*(1 if end > e else -1); ui = list(start); ui[i] = e - d; uo = list(start); uo[i] = e + d
            edges[f'{nm}_{side}'] = dict(edge=e, confirmed=passes(ui) and not passes(uo), set_by=[n for n, fn in layers if not fn(at(uo))])
    q = at(start)
    pred = dict(m32=q['m32'], W0=q['m32']*VOL/(F['CK0']*MP), Z=q['Z'], kappa=q['kappa'], M1=q['M1'], m_vol=q['m_vol'], T_R=q['T_R'], dN=q['dN'], Y_B=Ybar(q, 1.5),
                y_nu3=math.sqrt(m3nu*q['M1'])/vEW, M_half=q['m32']/math.sqrt(VOL), m32_over_MKK=q['m32']/KK['a'])
    nat = bool(np.any(S[:, 2] >= -1))
    res.update(start=start, edges=edges, predictions=pred, natural_kappa_inside=nat, verdict='CLOSED-NATURAL' if nat else 'CLOSED-TUNED')
else: res['verdict'] = 'EMPTY'
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2598_soft_majorana.json'), 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
