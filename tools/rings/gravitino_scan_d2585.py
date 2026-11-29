"""D2585 (PREREG_D2585_GRAVITINO_SCAN)."""
import json, math
import numpy as np
MP = 2.435e18; X = 0.722; VOL = 1.11e4; MW = 687.0; SV0 = 3e-24/1.1676e-17
def gstar(T): return 228.75 if T > 3e3 else (106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75))))
def TR(G):
    T = 1.0
    for _ in range(40): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt(G*MP)
    return T
rows = []
for m32 in np.logspace(6, 13, 29):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/(MP**2)
    gaug = mv > 2*MW
    Gvis = unit*(12*(4/3)*X*X*(2 if gaug else 1) + 2*(4/3))/(128*math.pi); Gax = unit/(48*math.pi)
    T = TR(Gvis + Gax); dN_mod = (43/7)*(10.75/gstar(T))**(1/3)*Gax/Gvis
    if T > MW/25: Om = 0.12*(MW/2700)**2
    else:
        g = gstar(T); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; Om = max(2.74e8*MW*H/(SV0*s), 0.12*(MW/2700)**2)
    Td = 0.033*(m32/2.6e5)**1.5
    r = dict(m32=m32, m_vol=mv, T_R=T, dN_mod=dN_mod, dN_f1=dN_mod + 0.134, dN_f0=dN_mod, Omega_wino=Om, T_gravitino=Td,
             B=T > 5e-3, W=Om <= 0.12, G=Td > MW/25, N1=0.04 <= dN_mod + 0.134 <= 0.29, N0=0.04 <= dN_mod <= 0.29)
    r['pass_f1'] = r['B'] and r['W'] and r['G'] and r['N1']; r['pass_f0'] = r['B'] and r['W'] and r['G'] and r['N0']; rows.append(r)
ok = [r for r in rows if r['pass_f1'] or r['pass_f0']]
out = dict(rows=rows, window=[(r['m32'], r['m_vol'], r['T_R'], 'f1' if r['pass_f1'] else 'f0') for r in ok], verdict='RESCUED' if ok else 'NONE')
json.dump(out, open('field_tests/results/d2585_gravitino_scan.json', 'w'), indent=1, default=float)
for r in rows[::2]: print(f"m32 {r['m32']:.1e}  m_vol {r['m_vol']:.1e}  T_R {r['T_R']:.2e}  dN_mod {r['dN_mod']:.3f}  Om {r['Omega_wino']:.3g}  Tgrav {r['T_gravitino']:.2e}  B{int(r['B'])} W{int(r['W'])} G{int(r['G'])} N1{int(r['N1'])} N0{int(r['N0'])}")
print(out['verdict'], [(f'{a:.2e}', f'{b:.2e}', f'{c:.2e}', d) for a, b, c, d in out['window']])
