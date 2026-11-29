"""D2474: packing densities and E(tau,3/2) at the vacua and saddle (PREREG_D2474)."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'serapis_calc'))
import shapes
HEX = math.pi/(2*math.sqrt(3))
def lam1(t): return min(abs(m + n*t) for m in range(-6, 7) for n in range(-6, 7) if (m, n) != (0, 0))
def dens(t): return math.pi*(lam1(t)/2)**2/t.imag
pts = {'rho': complex(0.5, math.sqrt(3)/2), 'i': 1j, 'tau0': complex(0.5, 1/(2*math.sqrt(3))), '3tau0': 3*complex(0.5, 1/(2*math.sqrt(3))),
       'fricke': 1j/math.sqrt(3), '3fricke': 1j*math.sqrt(3)}
out = {k: dict(density=dens(t), E=float(shapes.E(t, 1.5))) for k, t in pts.items()}
Er = out['rho']['E']
T1 = abs(out['rho']['density'] - HEX) < 1e-6 and all(v['density'] <= out['rho']['density'] + 1e-12 for v in out.values())
T2 = all(abs(out[k]['density'] - HEX) < 1e-6 and abs(out[k]['E']/Er - 1) < 1e-8 for k in ('tau0', '3tau0'))
T3 = out['fricke']['density'] < 0.9 and out['3fricke']['density'] < 0.9
out['tests'] = dict(T1=T1, T2=T2, T3=T3); out['verdict'] = 'PACKING RULE HOLDS' if (T1 and T2 and T3) else 'FAILS'
json.dump(out, open('field_tests/results/d2474_packing.json', 'w'), indent=1)
for k, v in out.items(): print(k, v)
