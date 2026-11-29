"""D2493 (window-correct rule): SU(2) D-term on the E_2 plateau, single-field slow roll (PREREG_D2492)."""
import json, math
from scipy.integrate import quad
from scipy.optimize import brentq
c2 = 5.2337; B = 0.5; MP = 2.435e18; AS = 2.1e-9; R2 = math.sqrt(2)
def theta(y, c=(4, -2, 6, -3)):
    rho = math.sqrt(3)*y/2; P, Q, U, V = c
    return math.atan2((P - Q)/(2*rho) - (U + V + B*(P + Q)), (P + Q) - (2*rho/3)*(V - U + B*(Q - P)))
def model(A):
    V = lambda y: 1 - c2/y**3 + A*theta(y)**2
    def d(f, y, h=1e-4): return (f(y*(1 + h)) - f(y*(1 - h)))/(2*h)           # d/d ln y
    Vp = lambda y: d(V, y)/R2                                                 # d/dphi = sqrt2 d/d ln y
    Vpp = lambda y: (d(V, y*(1 + 1e-3)) - d(V, y*(1 - 1e-3)))/(2e-3)/2        # d2/dphi2
    eps = lambda y: 0.5*(Vp(y)/V(y))**2
    yend = brentq(lambda y: eps(y) - 1, 1.2, 50)
    grid = [yend*(1e3/yend)**(i/2000) for i in range(2001)]; sg = [Vp(y) for y in grid]
    turn = next((grid[i] for i in range(1, len(grid)) if sg[i]*sg[i-1] <= 0), None)
    top = turn if turn is not None else 1e3
    N = lambda y: quad(lambda l: V(math.exp(l))/math.copysign(max(abs(Vp(math.exp(l))), 1e-300), Vp(math.exp(l)))/R2, math.log(yend), math.log(y), limit=200)[0]   # dN = (V/V') dphi, dphi = dln y / sqrt2
    out = {'y_end': yend, 'y_turn': turn, 'N_at_turn': (N(turn*0.99) if turn else None)}
    if turn is not None and out['N_at_turn'] < 55: out['verdict'] = 'UNSAFE (TURNS OVER IN WINDOW)'; return out
    for Ns in (50, 55):
        y = brentq(lambda y: N(y) - Ns, yend*1.01, top*0.999)
        e = eps(y); et = Vpp(y)/V(y); out[f'N{Ns}'] = dict(y=y, n_s=1 - 6*e + 2*et, r=16*e)
    return out
ctrl = model(0.0); rc = ctrl['N50']['r']; Vinf = 1.5*math.pi**2*AS*rc*MP**4
res = {'control': ctrl, 'V_inf_quarter': Vinf**0.25}
for name, Ms, inv in (('Ms6.8e15', 6.8e15, 28.9), ('Ms4.0e15', 4.0e15, 28.9)):
    A = (inv/(4*math.pi))*Ms**4/(8*math.pi**2*Vinf); o = model(A); o['A'] = A
    if 'verdict' in o: res[name] = o; continue
    sh = {N: dict(dns=o[N]['n_s'] - ctrl[N]['n_s'], dr=o[N]['r']/ctrl[N]['r'] - 1) for N in ('N50', 'N55')}
    o['shift'] = sh; o['verdict'] = 'SAFE' if all(abs(v['dns']) < 0.0015 and abs(v['dr']) < 0.10 for v in sh.values()) else 'UNSAFE'; res[name] = o
json.dump(res, open('field_tests/results/d2493_e2dterm_window.json', 'w'), indent=1)
for k, v in res.items(): print(k, v)
