"""D2541 (PREREG_D2541_V13)."""
import json, math
MP = 2.435e18; HINF = 5.7e12
def TR(m, n, x, gaug):
    G = 12*(4/n)*x*x*m**3/(128*math.pi*MP**2)*(2 if gaug else 1) + m**3/(16*math.pi*n*MP**2)
    for g in (10.75, 106.75):
        T = (90/(math.pi**2*g))**0.25*math.sqrt(G*MP)
        if (g == 10.75 and T < 0.1) or g == 106.75: return T
rows = []
for m in (2.6e5, 4.3e9, 5.7e12):
    for n in (1, 3):
        for x in (1.0, 0.722):
            for ga in (False, True):
                T = TR(m, n, x, ga); rows.append(dict(m=m, n=n, x=x, gauginos=ga, T_R_GeV=T, BBN_safe=T > 5e-3, late=T < 1, m_gt_Hinf=m > HINF))
json.dump(rows, open('field_tests/results/d2541_modulus_TR.json', 'w'), indent=1)
for m in (2.6e5, 4.3e9, 5.7e12):
    Ts = [r['T_R_GeV'] for r in rows if r['m'] == m]; print(f'm={m:.2g}: T_R {min(Ts):.3g} - {max(Ts):.3g} GeV')
