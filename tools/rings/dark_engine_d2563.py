"""D2563 (PREREG_D2563_DARK_ENGINE): dark-side engine centred on the dark photon."""
import json, math
import numpy as np
MP = 2.435e18; GEV2CM = 1.1676e-17; mX = 12.8; ALPHA = 1/137.036; HBAR = 6.582e-25
def strip(m):
    t = (math.log(m) - math.log(0.3))/(math.log(12.8) - math.log(0.3))
    lo = math.exp((1-t)*math.log(3e-11) + t*math.log(4.6e-12)); hi = math.exp((1-t)*math.log(8.8e-8) + t*math.log(1.2e-3)); return lo, hi
def Yann(T, sv):
    g = 10.75; H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; return H/(sv*s)
Tinj, Yinj = 0.033, 1.7e-7
rows, ok = [], []; kill = {'D1': 0, 'D2': 0, 'D3': 0, 'D4': 0}
for aD in np.logspace(-4, math.log10(0.3), 8):
    gD = math.sqrt(4*math.pi*aD); sv = math.pi*aD**2/mX**2
    Ysym = min(Yinj, Yann(Tinj, sv)); Om = 2.74e8*mX*Ysym; r = Om/0.12; p = 0.5*r*sv*GEV2CM/mX
    for mA in (0.3, 1, 3, 10):
        lo, hi = strip(mA)
        for dl in np.logspace(-8, 0, 33):
            eps = 0.36*gD*dl/(16*math.pi**2); tau = HBAR/(ALPHA*eps**2*mA/3)
            c = dict(D1=lo <= eps <= hi, D2=tau < 1.0, D3=Om <= 0.012, D4=p <= 3.2e-28)
            for k, v in c.items(): kill[k] += (not v)
            r_ = dict(alpha_D=aD, m_A=mA, delta=dl, eps=eps, tau_A=tau, Omega_sym=Om, p_ann=p, **c); rows.append(r_)
            if all(c.values()): ok.append(r_)
m32 = 2.6e5*(0.64/0.033)**(2/3)
out = dict(n=len(rows), n_ok=len(ok), fails=kill, verdict='INTERWEAVE-FOUND' if ok else 'NONE', gravitino_mass_for_thermal_residual=m32,
           D1_D2_D3_pass=sum(1 for r in rows if r['D1'] and r['D2'] and r['D3']), sample_p_ann={f"{r['alpha_D']:.2g}": r['p_ann'] for r in rows[::132]})
json.dump(out | dict(region=ok[:50]), open('field_tests/results/d2563_dark_engine.json', 'w'), indent=1, default=float)
print(json.dumps(out, default=float, indent=1))
