"""D2600 (PREREG_D2600_HANDOVER_START)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'post_referee_d2599.py')).read().split('H0 = math.pi')[0]
R = {'__name__': 'm', '__file__': os.path.join(HERE, 'post_referee_d2599.py')}; exec(src, R)
g_of, layers, Ydec, cascade, epsDI = R['g_of'], R['layers'], R['Ydec'], R['cascade'], R['epsDI']
MP, VOL, YB0, MS0 = R['MP'], R['VOL'], R['YB0'], R['MS0']
H0 = math.pi*MP*math.sqrt(2.10e-9*4e-4/2)
def model(m32, Z, r0):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; Mh = m32/math.sqrt(VOL)
    GH = Z*Z*unit/(48*math.pi); Ga = unit/(48*math.pi); T = 1.0
    for _ in range(80): T = (90/(math.pi**2*g_of(T, Mh)))**0.25*math.sqrt((GH + Ga)*MP)
    Tosc = (90/(math.pi**2*g_of(1e30, Mh)))**0.25*math.sqrt(mv*MP); ratio = Tosc*r0/T; D = max(1.0, ratio); f = D**(-4/3)
    dN = ((43/7)*(10.75/g_of(T, Mh))**(1/3)*Ga/GH*min(1.0, ratio) if GH > 0 else 99.0) + 0.134*f
    return dict(m32=m32, m_vol=mv, M_half=Mh, T_R=T, D=D, dN=dN, Gv=GH, Ga=Ga, Z=Z)
base_layers = [(n, fn) for n, fn in layers(H0) if not n.startswith('L4c')]
def L7(q): return Ydec(q) >= YB0 or q['D'] <= 1e3 or (q['T_R'] >= q['M1'] >= 1e9 and 0.96e-2*epsDI(q['M1'])*0.01 >= 6.1e-10)
LAY = [(n, L7) if n.startswith('L7') else (n, fn) for n, fn in base_layers]
LM, ZS, LK = np.linspace(6, 16, 101), np.linspace(0, 5, 51), np.linspace(-3, 0, 31)
def run(r0):
    P, Q = [], []
    for a in LM:
        for z in ZS:
            q0 = model(10**a, z, r0)
            for lk in LK: P.append((a, z, lk)); Q.append(dict(q0, M1=10**lk*q0['M_half']))
    P = np.array(P); rows, alive = cascade(P, Q, LAY)
    out = dict(final_fraction=rows[-1]['fraction'], cuts=[(r['layer'], round(r['fraction'], 5)) for r in rows if r['ratio'] < 1], emptied_at=next((r['layer'] for r in rows if r['n'] == 0), None))
    if not alive.any(): out['verdict'] = f"EMPTY at {out['emptied_at']}"; return out
    S = P[alive]; Qs = [Q[i] for i in np.where(alive)[0]]
    out['ranges'] = dict(log_m32=[S[:, 0].min(), S[:, 0].max()], Z=[S[:, 1].min(), S[:, 1].max()], log_kappa=[S[:, 2].min(), S[:, 2].max()])
    out['min_M_half'] = min(q['M_half'] for q in Qs); out['TeV_wino_possible'] = out['min_M_half'] <= 1e4
    out['dN_range'] = [min(q['dN'] for q in Qs), max(q['dN'] for q in Qs)]
    def at(u): q = model(10**u[0], u[1], r0); q['M1'] = 10**u[2]*q['M_half']; return q
    def passes(u): q = at(u); return all(fn(q) for _, fn in LAY)
    med = np.median(S, axis=0).tolist(); start = med if passes(med) else S[len(S)//2].tolist(); q = at(start)
    out['start'] = start
    out['predictions'] = dict(m32=q['m32'], Z=q['Z'], M1=q['M1'], m_vol=q['m_vol'], T_R=q['T_R'], D=q['D'], dN=q['dN'], M_half=q['M_half'], H_over_mvol=H0/q['m_vol'],
                              sqrtF_over_Ms=math.sqrt(math.sqrt(3)*q['m32']*MP)/MS0, baryons='decay' if Ydec(q) >= YB0 else ('earlier asymmetry survives (D<=1e3)' if q['D'] <= 1e3 else 'thermal'))
    e = {}
    for i, nm in enumerate(['log_m32', 'Z', 'log_kappa']):
        for side, end in (('low', [6, 0, -3][i]), ('high', [16, 5, 0][i])):
            u = list(start); u[i] = end
            if passes(u): e[f'{nm}_{side}'] = dict(edge=end, at_range_end=True); continue
            a, b = start[i], end
            while abs(b - a) > 1e-6:
                mm = (a + b)/2; um = list(start); um[i] = mm
                if passes(um): a = mm
                else: b = mm
            x = (a + b)/2; d = 1e-4*(1 if end > x else -1); ui = list(start); ui[i] = x - d; uo = list(start); uo[i] = x + d
            e[f'{nm}_{side}'] = dict(edge=x, confirmed=passes(ui) and not passes(uo), set_by=[n for n, fn in LAY if not fn(at(uo))])
    out['edges'] = e; out['verdict'] = 'CLOSED-CONDITIONAL'
    return out
res = {f'r0={r0:.3g}': run(r0) for r0 in (3.4e-4, 1.0e-6, 5.2e-14, 1/6)}
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2600_handover_start.json'), 'w'), indent=1, default=float)
for k, r in res.items():
    print('===', k, r['verdict'], f"{100*r['final_fraction']:.3f}%", r['cuts'])
    for kk in ('ranges', 'dN_range', 'min_M_half', 'TeV_wino_possible', 'predictions', 'edges'):
        if kk in r: print(' ', kk, json.dumps(r[kk], default=float))
