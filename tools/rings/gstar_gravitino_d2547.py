"""D2547 (PREREG_D2547_GSTAR_GRAVITINO)."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
d3 = 1/0.11446 - 1/0.1175; out = {'U1': {}, 'U2': {}}
g = 106.75 + 7/8*(24 + 8); c = 43/7*(10.75/g)**(1/3)
for x in (1.0, 0.86, 0.722):
    dn = c/(12*x*x + 2); p = ns['pulls'](ns['ev'](d3, dn)); u = ns['unmet'](p)
    out['U1'][str(x)] = dict(g=g, coef=c, dN=dn, unmet=u, N_eff=p['dNeff'], Yp=p['pull_Yp'], DH=p['pull_DH'], verdict='PASS' if not u else 'FAIL')
MP = 2.435e18; sv = 3e-24/1.1676e-17; mw = 687.0
def Td(m32): G = 193/(384*math.pi)*m32**3/MP**2; return (90/(math.pi**2*10.75))**0.25*math.sqrt(G*MP)
def Yann(T): H = math.sqrt(math.pi**2*10.75/90)*T*T/MP; s = 2*math.pi**2/45*10.75*T**3; return H/(sv*s)
T = Td(2.6e5)
for TR in (1.6e4, 5.0e4):
    Y32 = 2*0.01*0.75*TR/4.3e9; Yw = min(Y32, Yann(T)); O = 2.74e8*mw*Yw
    out['U2'][str(TR)] = dict(Y32=Y32, T_d_GeV=T, Y_ann=Yann(T), Omega_h2=O, verdict='OVERCLOSE' if O > 0.12 else 'SAFE')
m = 2.6e5
while Td(m) < mw/25: m *= 1.05
out['U2']['m32_for_Td_27GeV'] = m
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2547_gstar_gravitino.json'), 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=lambda v: float(v)))
