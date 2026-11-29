"""D2599 (PREREG_D2599_POST_REFEREE)."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'full_ladder_d2595.py')).read().split('# ---- SET 1 ----')[0]
F = {'__name__': 'm', '__file__': os.path.join(HERE, 'full_ladder_d2595.py')}; exec(src, F)
W, base, const_items, cascade = F['W'], F['base'], F['const_items'], F['cascade']
MP, VOL, X, CK0 = F['MP'], F['VOL'], F['X'], F['CK0']; m3nu, vEW, YB0 = F['m3nu'], F['vEW'], F['YB0']
MS0 = 6.755e15
def g_of(T, MSUSY): return 228.75 if T > MSUSY else (106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75))))
def model(m32, Z, scen, nH, H):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2
    Mh = m32/math.sqrt(VOL) if scen == 'S' else m32
    Gg = 0.0 if scen == 'S' else unit*12*(4/3)*X*X*(2 if mv > 2*Mh else 1)/(128*math.pi)
    GH = (1 if nH == 1 else 2)*Z*Z*unit/(48*math.pi); Ga = unit/(48*math.pi); Gv = Gg + GH; T = 1.0
    for _ in range(80): T = (90/(math.pi**2*g_of(T, Mh)))**0.25*math.sqrt((Gv + Ga)*MP)
    phi0 = 1.0 if mv < H else min(1.0, (H/mv)**2)
    Tosc = (90/(math.pi**2*g_of(1e30, Mh)))**0.25*math.sqrt(mv*MP); D = max(1.0, Tosc*phi0**2/6/T); f = D**(-4/3)
    dN = (43/7)*(10.75/g_of(T, Mh))**(1/3)*Ga/Gv + 0.134*f if Gv > 0 else 99.0
    return dict(m32=m32, m_vol=mv, M_half=Mh, T_R=T, D=D, dN=dN, Gv=Gv, Ga=Ga, phi0=phi0, Z=Z)
def epsDI(M1): return 3*M1*m3nu/(16*math.pi*vEW**2)
def Ydec(q):
    mv, T, M1 = q['m_vol'], q['T_R'], q['M1']
    if not (mv > 2*M1 and M1 > T): return 0.0
    GN = 1.5*mv*M1**2*(1 - 4*M1**2/mv**2)**1.5/(16*math.pi*MP**2); Br = GN/(q['Gv'] + q['Ga'] + GN)
    return (28/79)*epsDI(M1)*(3*T/(4*mv))*2*Br
def inw(k, d): return W[k]['lo'] <= d <= W[k]['hi']
def layers(H, MS=MS0, cb=1.0):
    KK = MS/VOL**(1/6)
    return [('L0 H<M_s', lambda q: H < MS), ('L1 tilt', lambda q: all(const_items.get(k, True) for k in ('n_s', 'r', 'running'))),
            ('L2 alpha_s', lambda q: const_items.get('alpha_s', True)), ('L3 hold', lambda q: 5e3 <= base['Vol'] <= 5e4),
            ('L4 EFT', lambda q: q['m32'] < MS and q['m_vol'] < MS), ('L4b KK', lambda q: q['m32'] < KK and q['m_vol'] < KK and H < KK),
            ('L4c LVS barrier', lambda q: H < cb*MP*(q['m32']/MP)**1.5), ('L5 flux W0', lambda q: 0.1 <= q['m32']*VOL/(CK0*MP) <= 100),
            ('L6 T_R>5MeV', lambda q: q['T_R'] > 5e-3),
            ('L7 baryogenesis', lambda q: Ydec(q) >= YB0 or (q['T_R'] >= q['M1'] >= 1e9 and 0.96e-2*epsDI(q['M1'])*0.01 >= 6.1e-10)),
            ('L8 D/H', lambda q: inw('pull_DH', q['dN'])), ('R9 Y_p', lambda q: inw('pull_Yp', q['dN'])), ('R10 N_eff', lambda q: inw('dNeff', q['dN'])),
            ('R13 dark-photon CMB', lambda q: base['cmb_ok']),
            ('R14 particle items', lambda q: all(const_items.get(k, True) for k in ('proton', 'alpha_drift', 'sum_mnu', 'theta12', 'delta_CP', 'm_bb'))),
            ('R15 m_vol<2m32', lambda q: q['m_vol'] < 2*q['m32'])]
H0 = math.pi*MP*math.sqrt(2.10e-9*4e-4/2)
LM, ZS, T3 = np.linspace(12, 16, 81), np.linspace(0, 5, 51), np.linspace(0, 1, 31)
def third(scen, t, m32): return 10**(-3 + 3*t)*m32/math.sqrt(VOL) if scen == 'S' else 10**(8 + 8*t)
def build(scen, nH, H=H0):
    P, Q = [], []
    for a in LM:
        for z in ZS:
            q0 = model(10**a, z, scen, nH, H)
            for t in T3: q = dict(q0, M1=third(scen, t, q0['m32'])); P.append((a, z, t)); Q.append(q)
    return np.array(P), Q
def run(scen, nH=1, MS=MS0, cb=1.0, edges=False):
    P, Q = build(scen, nH); L = layers(H0, MS, cb); rows, alive = cascade(P, Q, L)
    out = dict(final_fraction=rows[-1]['fraction'], cuts=[(r['layer'], round(r['fraction'], 5)) for r in rows if r['ratio'] < 1],
               emptied_at=next((r['layer'] for r in rows if r['n'] == 0), None))
    if alive.any():
        S = P[alive]; out['ranges'] = dict(log_m32=[S[:, 0].min(), S[:, 0].max()], Z=[S[:, 1].min(), S[:, 1].max()], t3=[S[:, 2].min(), S[:, 2].max()])
        med = np.median(S, axis=0).tolist(); out['median'] = med
        def at(u): q = model(10**u[0], u[1], scen, nH, H0); q['M1'] = third(scen, u[2], q['m32']); return q
        def passes(u): q = at(u); return all(fn(q) for _, fn in L)
        start = med if passes(med) else S[len(S)//2].tolist(); q = at(start)
        out['predictions'] = dict(m32=q['m32'], Z=q['Z'], M1=q['M1'], m_vol=q['m_vol'], T_R=q['T_R'], dN=q['dN'], Y_B=Ydec(q), eps_needed_over_DI=YB0/Ydec(q) if Ydec(q) else None,
                                  H_over_mvol=H0/q['m_vol'], sqrtF_over_Ms=math.sqrt(math.sqrt(3)*q['m32']*MP)/MS, g_s=2/math.sqrt(3), M_half=q['M_half'])
        if edges:
            e = {}
            for i, nm in enumerate(['log_m32', 'Z', 't3']):
                for side, end in (('low', [12, 0, 0][i]), ('high', [16, 5, 1][i])):
                    u = list(start); u[i] = end
                    if passes(u): e[f'{nm}_{side}'] = dict(edge=end, at_range_end=True); continue
                    a, b = start[i], end
                    while abs(b - a) > 1e-6:
                        mm = (a + b)/2; um = list(start); um[i] = mm
                        if passes(um): a = mm
                        else: b = mm
                    x = (a + b)/2; d = 1e-4*(1 if end > x else -1); ui = list(start); ui[i] = x - d; uo = list(start); uo[i] = x + d
                    e[f'{nm}_{side}'] = dict(edge=x, confirmed=passes(ui) and not passes(uo), set_by=[n for n, fn in L if not fn(at(uo))])
            out['edges'] = e
            out['dN_vs_Z'] = {f'{z:.2f}': model(q['m32'], z, scen, nH, H0)['dN'] for z in (2.0, 2.5, 3.0, 3.16, 3.5, 4.0, 5.0)}
    return out
res = dict(H_inf=H0, S=run('S', edges=True), U=run('U', edges=True),
           variants=dict(S_Ms_2pi=run('S', MS=MS0*2*math.pi), U_Ms_2pi=run('U', MS=MS0*2*math.pi), S_cb_0p1=run('S', cb=0.1), S_cb_10=run('S', cb=10),
                         U_cb_0p1=run('U', cb=0.1), S_nH2=run('S', nH=2), U_nH2=run('U', nH=2)))
for k in ('S', 'U'): res[k]['verdict'] = 'CLOSED' if res[k]['final_fraction'] > 0 else f"EMPTY at {res[k]['emptied_at']}"
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2599_post_referee.json'), 'w'), indent=1, default=float)
for k in ('S', 'U'):
    r = res[k]; print('===', k, r['verdict'], f"{100*r['final_fraction']:.3f}%", r['cuts'])
    for kk in ('ranges', 'median', 'predictions', 'edges', 'dN_vs_Z'):
        if kk in r: print(kk, json.dumps(r[kk], default=float))
for k, v in res['variants'].items(): print(k, f"{100*v['final_fraction']:.3f}%", v['emptied_at'], v.get('ranges'))
