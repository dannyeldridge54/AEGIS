"""D2588 (PREREG_D2588_CENTRE_ENGINES)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'full_web_d2587.py')).read().split('# --- stage 1 ---')[0]
W = {'__name__': 'm', '__file__': os.path.join(HERE, 'full_web_d2587.py')}; exec(src, W)
MP, VOL, MW, SV0, gstar = W['MP'], W['VOL'], W['MW'], W['SV0'], W['gstar']; dlo, dhi = W['dlo'], W['dhi']
X = 1 - 9*math.sqrt(3)/56
def web(m32, Z, phi0):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; gaug = mv > 2*MW
    Gvis = unit*12*(4/3)*X*X*(2 if gaug else 1)/(128*math.pi) + 2*Z*Z*unit/(48*math.pi); Gax = unit/(48*math.pi); T = 1.0
    for _ in range(40): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt((Gvis + Gax)*MP)
    Tosc = (90/(math.pi**2*228.75))**0.25*math.sqrt(mv*MP); Teq = Tosc*phi0**2/6; D = max(1.0, Teq/T); f = D**(-4/3)
    dN = (43/7)*(10.75/gstar(T))**(1/3)*Gax/Gvis + 0.134*f
    if T > MW/25: Om = 0.12*(MW/2700)**2
    else:
        g = gstar(T); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; Om = max(2.74e8*MW*H/(SV0*s), 0.12*(MW/2700)**2)
    Tg = 0.033*(m32/2.6e5)**1.5
    g = dict(G0=W['G0'](dN), G2=W['G2'], G3=W['G3'], G4=T > 5e-3 and Om <= 0.12 and Tg > MW/25)
    return dict(ok=all(g.values()), ok5=all(g.values()) and D <= 1e3, D=D, f=f, dN=dN, T_R=T, Omega=Om, goals=g)
LM = np.linspace(9, 13, 33); ZS = np.linspace(0, 3, 61); LP = np.linspace(-6, 0, 25)
cube = np.array([[[web(10**m, z, 10**p)['ok'] for p in LP] for z in ZS] for m in LM]); cube5 = np.array([[[web(10**m, z, 10**p)['ok5'] for p in LP] for z in ZS] for m in LM])
def edge(pred, lo, hi):
    pl, ph = pred(lo), pred(hi)
    if pl == ph: return dict(edge=None, passes_everywhere=pl)
    while hi - lo > 1e-6:
        m = (lo + hi)/2
        if pred(m) == pl: lo = m
        else: hi = m
    b = (lo + hi)/2; return dict(edge=b, pass_side='low' if pl else 'high', confirmed=pred(b - 1e-4) != pred(b + 1e-4))
zmin = {f'{m:g}': edge(lambda z: web(10**m, z, 1.0)['ok'], 0, 3) for m in (9, 10, 11, 12, 13)}
z1 = {f'{m:g}': web(10**m, 1.0, 1.0) for m in (9, 10, 11, 12, 13)}
pmax5 = {f'{m:g}': edge(lambda lp: web(10**m, 1.0, 10**lp)['ok5'], -6, 0) for m in (9, 10, 11, 12, 13)}
flat = sum(1 for ax in range(3) if any(np.all(np.take(cube, i, axis=ax)) for i in range(cube.shape[ax])) is False) # placeholder, see below
# flat directions: a dial is flat if, along it, the pass/fail never changes at any fixed setting of the others
flat_dirs = [nm for ax, nm in enumerate(['log_m32', 'Z', 'log_phi0']) if np.all(np.all(cube, axis=ax) | np.all(~cube, axis=ax))]
open_dirs = [nm for nm in ['log_m32', 'Z', 'log_phi0'] if nm not in flat_dirs]
res = dict(x_derived=X, pass_fraction=float(cube.mean()), pass_fraction_with_G5=float(cube5.mean()), Z_min_at_phi0_MP=zmin, Z1_phi0_MP={k: {kk: v[kk] for kk in ('ok', 'ok5', 'D', 'f', 'dN', 'T_R', 'Omega')} for k, v in z1.items()},
           log_phi0_max_G5_at_Z1=pmax5, flat_directions=flat_dirs, constraining_directions=open_dirs)
confirmed = all(v.get('confirmed', True) for v in list(zmin.values()) + list(pmax5.values()))
res['verdict'] = 'EMPTY' if not cube.any() else ('CLOSED' if len(flat_dirs) >= 2 and confirmed else 'NOT-CLOSED')
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2588_centre_engines.json'), 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
