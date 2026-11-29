import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, ROOT)
from aegis_engine import constants as K
from aegis_engine.fields import release, decays
def F_inf_num(ratio):
    G = 1.0; H0 = ratio*G
    def rhs(u, y):
        ri, rr = np.exp(y); H = math.sqrt((ri + rr)/3); return [-3 - G/H, -4 + G*ri/(H*rr)]
    ev = lambda u, y: y[0] - y[1] + 60*math.log(10); ev.terminal = True
    s = solve_ivp(rhs, [0, 200], [math.log(3*H0*H0), math.log(3*H0*H0*1e-30)], method='Radau', rtol=1e-10, atol=1e-12, events=ev)
    A_ex = math.exp(s.y[1, -1] + 4*s.t[-1]); A_s = 3*H0*H0*(H0/G)**(2/3)
    return (A_s/A_ex)**0.75
V1, V3 = F_inf_num(1e6), F_inf_num(1e3); V2 = ((2/3)**(2/3)/math.gamma(5/3))**0.75
Fm = math.sqrt(2)*math.gamma(1.5); pre = (43/7)*0.5*(10.75/106.75)**(1/3)
CA = pre*Fm*V1
S1 = json.load(open(os.path.join(ROOT, 'field_tests/results/d2614_package_response.json')))['S1']
cur = {}
for x in S1: cur.setdefault(x['mu'], []).append((x['delta'], x['r_osc']))
def r_of(d, mu):
    mus = sorted(cur); lr = [float(np.interp(math.log(d), [math.log(a) for a, b in sorted(cur[m])], [math.log(b) for a, b in sorted(cur[m])])) for m in mus]
    return math.exp(lr[0]) if mu <= mus[0] else math.exp(float(np.interp(math.log(mu), [math.log(m) for m in mus], lr)))
rows = []
for m32 in (3e11, 1e12, 2.72e12, 1e13, 1e14, 9.93e14):
    mu = K.M_VOL_COEFF*m32/math.sqrt(1.920e4)/K.H_INF; r = r_of(0.01, mu); H0 = mu/release.MH_STOP
    o = decays.observables(3*H0*H0*(1 - r), 3*H0*H0*r, mu)
    Gphi = 2*mu**3*(K.H_INF/K.MP)**2/(48*math.pi); act = o['dN'] - 0.134*o['D']**(-4/3)
    C = act/(r*math.sqrt(decays.GINF/Gphi)); rows.append(dict(m32=m32, sep=Gphi/decays.GINF, C=C, dev=C/CA - 1))
devs = [abs(x['dev']) for x in sorted(rows, key=lambda x: x['sep'])]
G1 = abs(CA/1.65 - 1) <= 0.03; G2 = abs(rows[0]['dev']) <= 0.01 and all(devs[i] <= devs[i + 1] + 1e-12 for i in range(len(devs) - 1))
out = dict(F_inf=dict(V1=V1, V2_matter=V2, V3=V3), F_mod=Fm, prefactor=pre, C_A=CA, rows=rows, G1=bool(G1), G2=bool(G2), lock='PREREG_D2622_C_DERIVATION')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2622_c_derivation.json'), 'w'), indent=1)
print('F_inf', V1, V2, V3, 'F_mod', Fm, 'pre', pre, 'C_A', CA, 'G1', G1)
for x in rows: print(f"{x['m32']:.2e} sep={x['sep']:.3g} C={x['C']:.4f} dev={x['dev']:+.4f}")
print('G2', G2)
