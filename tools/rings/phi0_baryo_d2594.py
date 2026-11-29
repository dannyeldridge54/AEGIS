"""D2594 (PREREG_D2594_PHI0_BARYO)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'cascade13_d2589.py')).read().split('def inw')[0]
C = {'__name__': 'm', '__file__': os.path.join(HERE, 'cascade13_d2589.py')}; exec(src, C)
model, W, MW, MP, VOL = C['model'], C['W'], C['MW'], C['MP'], C['VOL']
H = math.pi*MP*math.sqrt(2.10e-9*4e-4/2)
A = {}
for lm in np.linspace(9, 13, 9):
    m32 = 10**lm; mv = 0.348*m32/math.sqrt(VOL); light = mv < H
    band = [0.1, 1.0] if light else [min(1.0, (H/mv)**2)]*2
    A[f'{lm:.1f}'] = dict(m_vol=mv, light_in_inflation=light, phi0_band=band, D=[model(m32, 2.38, p)[1] for p in band])
B_any = any(min(v['D']) <= 1e3 for v in A.values())
def V_ok(dN): return all(W[k]['lo'] <= dN <= W[k]['hi'] for k in W)
m3, v = 0.050e-9, 174.0; YB0 = 8.7e-11
rows = []
for lm in np.linspace(9, 13, 41):
    m32 = 10**lm; mv = 0.348*m32/math.sqrt(VOL)
    for Z in np.linspace(0, 3, 61):
        T, D, dN, Om, Tg = model(m32, Z, 1.0)
        if not (V_ok(dN) and T > 5e-3 and Om <= 0.12 and Tg > MW/25): continue
        if mv/2 <= T: continue
        for M1 in np.logspace(math.log10(T), math.log10(mv/2), 30)[1:-1]:
            eps = 3*M1*m3/(16*math.pi*v*v); Y = (28/79)*eps*(3*T/(4*mv))*2
            rows.append(dict(log_m32=lm, Z=Z, M1=M1, T_R=T, m_vol=mv, dN=dN, Y_B_max=Y, need=YB0/Y))
ok = [r for r in rows if r['need'] <= 1]
res = dict(H_inf=H, A=A, B_baryon_room_anywhere=B_any, C_candidates=len(rows), C_pass=len(ok))
if ok:
    best = min(ok, key=lambda r: r['need']); arr = np.array([[r['log_m32'], r['Z'], math.log10(r['M1'])] for r in ok])
    med = np.median(arr, axis=0)
    res.update(C_best=best, C_median=dict(log_m32=med[0], Z=med[1], log_M1=med[2]), C_ranges=dict(log_m32=[arr[:, 0].min(), arr[:, 0].max()], Z=[arr[:, 1].min(), arr[:, 1].max()], log_M1=[arr[:, 2].min(), arr[:, 2].max()]))
elif rows:
    res['C_closest'] = min(rows, key=lambda r: r['need'])
res['verdict'] = dict(A='DERIVED', C='ROUTE-OPEN' if ok else 'ROUTE-CLOSED')
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2594_phi0_baryo.json'), 'w'), indent=1, default=float)
print(f"H_inf = {H:.3g} GeV")
for k, a in A.items(): print(k, f"m_vol {a['m_vol']:.2e}", 'light' if a['light_in_inflation'] else 'heavy', 'phi0', a['phi0_band'], 'D', [f'{d:.2e}' for d in a['D']])
print('baryon room anywhere:', B_any, '| C candidates', len(rows), 'pass', len(ok))
for k in ('C_best', 'C_median', 'C_ranges', 'C_closest'):
    if k in res: print(k, json.dumps(res[k], default=float))
print(res['verdict'])
