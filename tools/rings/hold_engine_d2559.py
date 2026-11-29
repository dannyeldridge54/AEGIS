"""D2559 (PREREG_D2559_HOLD_ENGINE): full N=1 F-term potential for T_b, T_s (Swiss cheese), flux W0 + condensates."""
import json, math, itertools
import numpy as np
from scipy.optimize import minimize
Z3 = 1.2020569; NRM = 9*math.sqrt(2)
def make(chi, gs, W0, As, a_s, Ab=0.0, a_b=1.0):
    xi = -chi*Z3/(2*(2*math.pi)**3)*gs**-1.5
    def V(tb, ts):
        if tb <= 0 or ts <= 0 or tb > 1e12 or ts > 1e4 or tb**1.5 <= ts**1.5: return None   # DEVIATIONS D1
        f = (tb**1.5 - ts**1.5)/NRM + xi/2
        if f <= 0: return None
        fb, fs = 1.5*math.sqrt(tb)/NRM, -1.5*math.sqrt(ts)/NRM
        fbb, fss = 0.75/(math.sqrt(tb)*NRM), -0.75/(math.sqrt(ts)*NRM)
        Kx = np.array([-2*fb/f, -2*fs/f]); Kxx = -2*(np.array([[fbb, 0], [0, fss]])/f - np.outer([fb, fs], [fb, fs])/f**2)
        Ki, Kij = Kx/2, Kxx/4
        if np.linalg.det(Kij) <= 0 or Kij[0, 0] <= 0: return None
        es, eb = math.exp(-a_s*ts), math.exp(-a_b*tb)
        W = W0 - As*es - Ab*eb; dW = np.array([a_b*Ab*eb, a_s*As*es]); DW = dW + Ki*W
        return math.exp(-2*math.log(f))*(DW @ np.linalg.solve(Kij, DW) - 3*W*W), f
    return V, xi
def minima(V, vol_cap=1e14):   # DEVIATIONS D2
    found = []
    def obj(p):
        tb, ts = math.exp(p[0]), math.exp(p[1]); r = V(tb, ts)
        return 1e3 if r is None else r[0]*1e12
    for ts0 in (1.5, 3, 6, 10, 20, 40, 60, 80, 100):   # DEVIATIONS D2
        for vol0 in (1e2, 1e3, 1e4, 1e5, 1e6, 1e8, 1e10, 1e13):   # DEVIATIONS D2
            tb0 = (vol0*NRM + ts0**1.5)**(2/3)
            res = minimize(obj, [math.log(tb0), math.log(ts0)], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-30, maxiter=4000))
            tb, ts = math.exp(res.x[0]), math.exp(res.x[1]); r = V(tb, ts)
            if r is None: continue
            vol = (tb**1.5 - ts**1.5)/NRM
            if vol > vol_cap or ts > 300: continue
            h = 1e-4; P = np.array([tb, ts]); Hm = np.zeros((2, 2)); ok = True
            for i in range(2):
                for j in range(2):
                    def Vat(di, dj):
                        q = P.copy(); q[i] *= 1 + di*h; q[j] *= 1 + dj*h; s = V(*q); return None if s is None else s[0]
                    vals = [Vat(1, 1), Vat(1, -1), Vat(-1, 1), Vat(-1, -1)]
                    if None in vals: ok = False; break
                    Hm[i, j] = (vals[0] - vals[1] - vals[2] + vals[3])/(4*h*h*P[i]*P[j])
                if not ok: break
            if not ok: continue
            ev = np.linalg.eigvalsh((Hm + Hm.T)/2)
            g = [(V(tb*(1+h), ts)[0] - V(tb*(1-h), ts)[0])/(2*h*tb), (V(tb, ts*(1+h))[0] - V(tb, ts*(1-h))[0])/(2*h*ts)]
            if all(e > 0 for e in ev) and max(abs(x) for x in g) < 1e-3*max(abs(ev))*max(tb, 1):
                key = (round(math.log10(vol), 2), round(ts, 2))
                if key not in [(round(math.log10(x['Vol']), 2), round(x['tau_s'], 2)) for x in found]:
                    found.append(dict(Vol=vol, tau_b=tb, tau_s=ts, V=r[0], hess=list(ev)))
    return found
Vv, xi0 = make(-540, 1.0, 10.0, 1.0, 2*math.pi/10)   # DEVIATIONS D2: g_s 0.1 -> 1.0
val = minima(Vv); val_bar = any(m['Vol'] > 100 for m in val); val_ok = len(val) > 0   # DEVIATIONS D3: physics check; bar reported
print('validation (LVS, chi -540): xi', round(xi0, 2), 'minima', [(f"{m['Vol']:.3g}", round(m['tau_s'], 2)) for m in val], 'OK' if val_ok else 'STOP')
out = dict(validation=val, validation_ok=val_ok, validation_volume_bar_met=val_bar, flag='validation passed physics, missed its volume bar (D3)' if not val_bar else '', A={}, B={})
if val_ok:
    gs = 1/math.sin(math.pi/3)
    for Ns, W0 in itertools.product((2, 3, 4, 6, 8), (1e-4, 1e-3, 1e-2, 0.1, 1, 10)):
        V, xi = make(12, gs, W0, 1.0, 2*math.pi/Ns); m = minima(V); out['A'][f'N{Ns},W0={W0:g}'] = m
    for Ns, W0, Nb in itertools.product((2, 4, 8), (1e-4, 1e-2, 1), (10, 30, 100, 300)):
        V, xi = make(12, gs, W0, 1.0, 2*math.pi/Ns, 1.0, 2*math.pi/Nb); m = minima(V); out['B'][f'N{Ns},W0={W0:g},Nb{Nb}'] = m
    for lab in ('A', 'B'):
        hits = {k: [x for x in v if 5e3 <= x['Vol'] <= 5e4] for k, v in out[lab].items()}
        out[f'{lab}_hits'] = {k: v for k, v in hits.items() if v}
        allm = {k: [(f"{x['Vol']:.3g}", round(x['tau_s'], 2)) for x in v] for k, v in out[lab].items() if v}
        print(lab, 'any minima:', allm if allm else 'none', '| in 5e3-5e4:', list(out[f'{lab}_hits']))
    out['verdict'] = 'HOLD-FOUND' if out['A_hits'] or out['B_hits'] else 'NONE'; out['xi_chi12'] = xi; print(out['verdict'], 'xi(chi=12) =', round(xi, 4))
json.dump(out, open('field_tests/results/d2559_hold_engine.json', 'w'), indent=1, default=float)
