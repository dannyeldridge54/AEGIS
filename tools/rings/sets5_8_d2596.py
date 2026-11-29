"""D2596 (PREREG_D2596_SETS_5_8)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'full_ladder_d2595.py')).read().split('# ---- SET 1 ----')[0]
F = {'__name__': 'm', '__file__': os.path.join(HERE, 'full_ladder_d2595.py')}; exec(src, F)
MP, VOL, X, MW = F['MP'], F['VOL'], F['X'], F['MW']; m3nu, vEW, YB0 = F['m3nu'], F['vEW'], F['YB0']
LO, HI = 13.78211224079132, 15.672290325164795
res = {}
Mh = [10**LO/math.sqrt(VOL)*0.1, 10**HI/math.sqrt(VOL)*10]
res['S5'] = dict(M_half_band=Mh, reaches_wino=Mh[0] <= 687.0, verdict='WITHDRAW-WINO' if Mh[0] > 687.0 else 'WINO-OK')
res['S6'] = dict(M_S_band=Mh, rule='1706.00013: tan beta ~ 1; degenerate OK near 1e10 GeV; non-degeneracy xi >~ 10-100 needed toward 1e16 GeV', verdict='CONDITIONAL')
grid = np.linspace(LO, HI, 50); s7 = []
for a in grid:
    m32 = 10**a; q = F['model'](m32, 2.0, 1.0); s7.append(m32 > 10*q['T_R'] and q['m_vol'] < 2*m32)
res['S7'] = dict(all_pass=all(s7), verdict='PASS' if all(s7) else 'FAIL')
def widths(mv, Z):
    unit = mv**3/MP**2; gaug = mv > 2*MW
    return unit*12*(4/3)*X*X*(2 if gaug else 1)/(128*math.pi) + 2*Z*Z*unit/(48*math.pi), unit/(48*math.pi)
def run(n):
    layers, H = F['make_layers']()
    def baryo(q):
        mv, T, M1 = q['m_vol'], q['T_R'], q['M1']
        if not (mv > 2*M1 and M1 > T): dec = False
        else:
            Gv, Ga = widths(mv, q['Z']); GN = n*n*mv*M1**2*(1 - 4*M1**2/mv**2)**1.5/(16*math.pi*MP**2); Br = GN/(Gv + Ga + GN)
            dec = (28/79)*3*M1*m3nu/(16*math.pi*vEW**2)*(3*T/(4*mv))*2*Br >= YB0
        th = T >= M1 >= 1e9 and 0.96e-2*3*M1*m3nu/(16*math.pi*vEW**2)*0.01 >= 6.1e-10
        return dec or th
    layers = [(nm, baryo) if nm.startswith('L7') else (nm, fn) for nm, fn in layers]
    P, Q = F['points'](H)
    for (a, z, b), q in zip(P, Q): q['Z'] = z
    rows, alive = F['cascade'](P, Q, layers)
    out = dict(final_fraction=rows[-1]['fraction'], median=rows[-1].get('median'), L7_fraction=next(r['fraction'] for r in rows if r['layer'].startswith('L7')))
    if alive.any():
        S = P[alive]; out['ranges'] = dict(log_m32=[S[:, 0].min(), S[:, 0].max()], Z=[S[:, 1].min(), S[:, 1].max()], log_M1=[S[:, 2].min(), S[:, 2].max()])
    return out
res['S8'] = {f'n={n:.3g}': run(n) for n in (1/3, 1.0, 2.0)}
med = res['S8']['n=1'].get('median') or res['S8']['n=2'].get('median')
if med:
    M1 = 10**med['log_M1']; res['S8']['seesaw_y_at_median'] = math.sqrt(m3nu*M1)/vEW
res['S8']['verdict'] = 'SURVIVES' if res['S8']['n=1']['final_fraction'] > 0 else 'EMPTIED at n=1'
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2596_sets5_8.json'), 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
