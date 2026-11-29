"""D2601 (PREREG_D2601_MODULUS_FRACTION_REQ)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'handover_start_d2600.py')).read().split('def model(')[0]
R = {'__name__': 'm', '__file__': os.path.join(HERE, 'handover_start_d2600.py')}; exec(src, R)
g_of, layers, Ydec, epsDI, MP, VOL, YB0, H0 = R['g_of'], R['layers'], R['Ydec'], R['epsDI'], R['MP'], R['VOL'], R['YB0'], R['H0']
TRH = 5e8
def model(m32, Z, r):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; Mh = m32/math.sqrt(VOL)
    GH = Z*Z*unit/(48*math.pi); Ga = unit/(48*math.pi); T = 1.0
    for _ in range(80): T = (90/(math.pi**2*g_of(T, Mh)))**0.25*math.sqrt((GH + Ga)*MP)
    ratio = r*TRH/T; D = max(1.0, ratio); f = D**(-4/3)
    share = Ga/GH if ratio >= 1 else Ga/(Ga + GH)
    dN = (43/7)*(10.75/g_of(T, Mh))**(1/3)*share*min(1.0, ratio) + 0.134*f
    return dict(m32=m32, m_vol=mv, M_half=Mh, T_R=T, D=D, dN=dN, Gv=GH, Ga=Ga, Z=Z, M1=0.1*Mh)
base = [(n, fn) for n, fn in layers(H0) if not n.startswith('L4c') and not n.startswith('L7')]
dNlay = [(n, fn) for n, fn in base if n[:3] in ('L8 ', 'R9 ', 'R10')]
def ok_all(q): return all(fn(q) for _, fn in base) and q['D'] <= 1e3
def ok_dN(q): return all(fn(q) for _, fn in dNlay)
def rmax(pred, m32, Z):
    lo, hi = -16.0, 0.0
    if not pred(model(m32, Z, 10**lo)): return None
    if pred(model(m32, Z, 10**hi)): return 1.0
    while hi - lo > 1e-4:
        m = (lo + hi)/2
        if pred(model(m32, Z, 10**m)): lo = m
        else: hi = m
    b = (lo + hi)/2; conf = pred(model(m32, Z, 10**(b - 1e-3))) and not pred(model(m32, Z, 10**(b + 1e-3)))
    return dict(log_rmax=b, confirmed=conf)
res = {}
for Z in (0.5, 1.0, 2.0, 3.0):
    for lm in np.linspace(12.7, 15.15, 25):
        res[f'Z={Z},log_m32={lm:.2f}'] = dict(survive=rmax(ok_all, 10**lm, Z), dN=rmax(ok_dN, 10**lm, Z))
floor = [math.log10(2.6e-14*8e3), math.log10(2.6e-14*1.6e5)]
def best(Z):
    vals = [v['survive']['log_rmax'] for k, v in res.items() if k.startswith(f'Z={Z},') and isinstance(v['survive'], dict)]
    return max(vals) if vals else None
summary = {f'Z={Z}': dict(best_log_rmax_survive=best(Z), at_low_m32=res[f'Z={Z},log_m32=12.70'], at_high_m32=res[f'Z={Z},log_m32=15.15']) for Z in (0.5, 1.0, 2.0, 3.0)}
fl_ok = best(1.0) is not None and best(1.0) > floor[1]
out = dict(rows=res, summary=summary, floor_log=floor, k10_log=[math.log10(5.2e-14*8e3), math.log10(5.2e-14*1.6e5)], k3_log=[math.log10(3.4e-4*8e3), math.log10(3.4e-4*1.6e5)],
           verdict=['REQUIREMENT-STATED', 'FLOOR-OK' if fl_ok else 'FLOOR-EXCLUDES'])
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2601_modulus_fraction.json'), 'w'), indent=1, default=float)
for k, v in summary.items(): print(k, json.dumps(v, default=float))
print('floor', floor, 'k10', out['k10_log'], 'k3', out['k3_log'], out['verdict'])
