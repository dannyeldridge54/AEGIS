"""D2595 (PREREG_D2595_FULL_LADDER): Sets 1-4."""
import json, math, os, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'cascade13_d2589.py')).read().split('def inw')[0]
C = {'__name__': 'm', '__file__': os.path.join(HERE, 'cascade13_d2589.py')}; exec(src, C)
E, W, base, const_items, MW, MP, VOL = C['E'], C['W'], C['base'], C['const_items'], C['MW'], C['MP'], C['VOL']
gstar, X, SV0 = C['gstar'], C['X'], C['SV0']
GS = 2/math.sqrt(3); CK0 = math.sqrt(GS/(8*math.pi)); MS = 6.755e15; m3nu, vEW, YB0, ETA0 = 0.050e-9, 174.0, 8.7e-11, 6.1e-10
def model(m32, Z, phi0):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; gaug = mv > 2*MW
    Gvis = unit*12*(4/3)*X*X*(2 if gaug else 1)/(128*math.pi) + 2*Z*Z*unit/(48*math.pi); Gax = unit/(48*math.pi); T = 1.0
    for _ in range(60): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt((Gvis + Gax)*MP)
    Tosc = (90/(math.pi**2*228.75))**0.25*math.sqrt(mv*MP); D = max(1.0, Tosc*phi0**2/6/T); f = D**(-4/3)
    dN = (43/7)*(10.75/gstar(T))**(1/3)*Gax/Gvis + 0.134*f
    if T > MW/25: Om = 0.12*(MW/2700)**2
    else:
        g = gstar(T); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; Om = max(2.74e8*MW*H/(SV0*s), 0.12*(MW/2700)**2)
    return dict(m_vol=mv, T_R=T, D=D, dN=dN, Omega=Om, T_grav=0.033*(m32/2.6e5)**1.5)
def inw(k, d): return W[k]['lo'] <= d <= W[k]['hi']
def make_layers(ck=CK0, r=4e-4):
    H = math.pi*MP*math.sqrt(2.10e-9*r/2)
    def epsDI(M1): return 3*M1*m3nu/(16*math.pi*vEW**2)
    def baryo(q):
        mv, T, M1 = q['m_vol'], q['T_R'], q['M1']
        dec = mv > 2*M1 and M1 > T and (28/79)*epsDI(M1)*(3*T/(4*mv))*2 >= YB0
        th = T >= M1 >= 1e9 and 0.96e-2*epsDI(M1)*0.01 >= ETA0
        return dec or th
    L = [('L0 inflation H<M_s', lambda q: H < MS),
         ('L1 tilt', lambda q: all(const_items.get(k, True) for k in ('n_s', 'r', 'running'))),
         ('L2 alpha_s', lambda q: const_items.get('alpha_s', True)),
         ('L3 hold', lambda q: 5e3 <= base['Vol'] <= 5e4),
         ('L4 EFT m<M_s', lambda q: q['m32'] < MS and q['m_vol'] < MS),
         ('L5 flux W0', lambda q: 0.1 <= q['m32']*VOL/(ck*MP) <= 100),
         ('L6 T_R>5MeV', lambda q: q['T_R'] > 5e-3),
         ('L7 baryogenesis', baryo),
         ('L8 D/H', lambda q: inw('pull_DH', q['dN'])),
         ('R9 Y_p', lambda q: inw('pull_Yp', q['dN'])),
         ('R10 N_eff', lambda q: inw('dNeff', q['dN'])),
         ('R11 gravitino<freeze-out', lambda q: q['T_grav'] > MW/25),
         ('R12 Omega_wino', lambda q: q['Omega'] <= 0.12),
         ('R13 dark-photon CMB', lambda q: base['cmb_ok']),
         ('R14 particle items', lambda q: all(const_items.get(k, True) for k in ('wino', 'gluino', 'proton', 'alpha_drift', 'sum_mnu', 'theta12', 'delta_CP', 'm_bb'))),
         ('R15 no modulus->gravitinos', lambda q: q['m_vol'] < 2*q['m32'])]
    return L, H
LM, ZS, LN = np.linspace(9, 16, 57), np.linspace(0, 3, 31), np.linspace(8, 16, 33)
def points(H, phi_light=1.0, lm=LM, zs=ZS, ln=LN):
    P, Q = [], []
    for a in lm:
        m32 = 10**a; mv = 0.348*m32/math.sqrt(VOL); phi0 = phi_light if mv < H else min(1.0, (H/mv)**2)
        for z in zs:
            q0 = model(m32, z, phi0)
            for b in ln:
                q = dict(q0, m32=m32, M1=10**b, phi0=phi0); P.append((a, z, b)); Q.append(q)
    return np.array(P), Q
def cascade(P, Q, layers):
    alive = np.ones(len(P), bool); rows = []
    for name, fn in layers:
        before = alive.sum(); alive = alive & np.array([fn(q) for q in Q]); S = P[alive]
        row = dict(layer=name, fraction=float(alive.mean()), n=int(alive.sum()), ratio=float(alive.sum()/before) if before else 0.0)
        if len(S): row.update(median=dict(zip(['log_m32', 'Z', 'log_M1'], np.median(S, axis=0).tolist())), iqr=dict(zip(['log_m32', 'Z', 'log_M1'], (np.percentile(S, 75, 0) - np.percentile(S, 25, 0)).tolist())))
        rows.append(row)
    return rows, alive
NAMES = ['log_m32', 'Z', 'log_M1']
out = {}
# ---- SET 1 ----
layers, H = make_layers(); P, Q = points(H)
fwd, aF = cascade(P, Q, layers); rev, aR = cascade(P, Q, layers[::-1])
S1 = dict(H_inf=H, forward=fwd, same_final_set_reverse=bool(np.array_equal(aF, aR)))
ok1 = fwd[-1]['n'] > 0
if ok1:
    med = fwd[-1]['median']
    P2, Q2 = points(H, lm=np.linspace(9, 16, 29), zs=np.linspace(0, 3, 16), ln=np.linspace(8, 16, 17)); f2, _ = cascade(P2, Q2, layers)
    S1['resolution_check'] = bool(f2[-1]['n'] and all(abs(med[k] - f2[-1]['median'][k])/{'log_m32': 7, 'Z': 3, 'log_M1': 8}[k] < 0.02 for k in NAMES))
    def at(u):
        a, z, b = u; m32 = 10**a; mv = 0.348*m32/math.sqrt(VOL); phi0 = 1.0 if mv < H else min(1.0, (H/mv)**2)
        return dict(model(m32, z, phi0), m32=m32, M1=10**b, phi0=phi0)
    def passes(u): q = at(u); return all(fn(q) for _, fn in layers)
    mu = [med[k] for k in NAMES]; qm = at(mu)
    def Nc(s): s['dN'] = qm['dN']; return s
    Fp, _ = E['run']([Nc, E['D'], E['V'], E['P']], dict(Vol=1e4)); Bp, _ = E['run']([E['P'], E['V'], E['D'], Nc], dict(dN=0.12))
    S1['four_engine_same'] = all(abs(Fp[k]/Bp[k] - 1) < 1e-6 if Bp[k] else abs(Fp[k]) < 1e-12 for k in E['KEYS'])
    S1['median_passes_itself'] = passes(mu)
    S1['C16'] = S1['same_final_set_reverse'] and S1['four_engine_same'] and S1['resolution_check']
out['SET1'] = S1
# ---- SET 2 ----
S2 = {}
if ok1:
    lo, hi = [9, 0, 8], [16, 3, 16]; edges = {}
    start = mu if S1['median_passes_itself'] else list(P[aF][0])
    for i, nm in enumerate(NAMES):
        for side, end in (('low', lo[i]), ('high', hi[i])):
            u = list(start); u[i] = end
            if passes(u): edges[f'{nm}_{side}'] = dict(edge=end, at_range_end=True); continue
            a, b = start[i], end
            while abs(b - a) > 1e-6:
                m = (a + b)/2; um = list(start); um[i] = m
                if passes(um): a = m
                else: b = m
            e = (a + b)/2; d = 1e-4*(1 if end > e else -1); ui = list(start); ui[i] = e - d; uo = list(start); uo[i] = e + d
            edges[f'{nm}_{side}'] = dict(edge=e, at_range_end=False, confirmed=passes(ui) and not passes(uo))
    q = at(start); M1 = q['M1']; epsm = 3*M1*m3nu/(16*math.pi*vEW**2)
    YBdec = (28/79)*epsm*(3*q['T_R']/(4*q['m_vol']))*2 if q['m_vol'] > 2*M1 else 0.0
    pred = dict(m32=q['m32'], W0=q['m32']*VOL/(CK0*MP), Z=start[1], M1=M1, m_vol=q['m_vol'], T_R=q['T_R'], D=q['D'], phi0=q['phi0'], dN=q['dN'], Y_B_decay_max=YBdec,
                thermal_route=q['T_R'] >= M1 >= 1e9, n_s=Fp['n_s'], r=4e-4, M_s=Fp['M_s'], M_half_sequestered=q['m32']/math.sqrt(VOL))
    def cv(rows): rr = [r['ratio'] for r in rows if 0 < r['ratio'] < 1]; return float(np.std(rr)/np.mean(rr)) if len(rr) > 1 else float('nan')
    cv0 = cv(fwd); random.seed(2595); cvs = []
    for _ in range(200):
        L2 = layers[:]; random.shuffle(L2); cvs.append(cv(cascade(P, Q, L2)[0]))
    cvs = [c for c in cvs if not math.isnan(c)]; p5 = float(np.percentile(cvs, 5)) if cvs else float('nan')
    S2 = dict(start=dict(zip(NAMES, start)), edges=edges, edges_confirmed=all(e.get('confirmed', True) for e in edges.values()), predictions=pred,
              funnel=dict(cv_stack=cv0, cv_random_p5=p5, verdict='FUNNEL' if cv0 < p5 else 'NO-FUNNEL'))
else:
    S2 = dict(emptying_layer=next(r['layer'] for r in fwd if r['n'] == 0))
out['SET2'] = S2
# ---- SET 3 ----
S3 = {}
for nm, kw, phl in (('cK_x0.5', dict(ck=CK0*0.5), 1.0), ('cK_x2', dict(ck=CK0*2), 1.0), ('phi0_0.1', {}, 0.1), ('r_3e-4', dict(r=3e-4), 1.0), ('r_5e-4', dict(r=5e-4), 1.0)):
    Lv, Hv = make_layers(**kw); Pv, Qv = points(Hv, phi_light=phl); fv, _ = cascade(Pv, Qv, Lv)
    S3[nm] = dict(fraction=fv[-1]['fraction'], median=fv[-1].get('median'), emptied_at=next((r['layer'] for r in fv if r['n'] == 0), None))
out['SET3'] = S3
# ---- SET 4 ----
S4 = {}
if ok1:
    q = at(start)
    for name, fn in layers: S4[name] = 'PASS' if fn(q) else 'FAIL'
    S4['FLAG gaugino scale'] = f"M_1/2 ~ {q['m32']/math.sqrt(VOL):.2e} GeV vs v6 wino 687 GeV"
out['SET4'] = S4
if not ok1: out['verdict'] = 'EMPTY at ' + S2['emptying_layer']
else:
    surv = all(v['fraction'] > 0 for v in S3.values())
    out['verdict'] = ('CLOSED' if surv else 'FRAGILE') if S1['C16'] else 'NOT-CLOSED (C16 failed)'
json.dump(out, open(os.path.join(HERE, '../../field_tests/results/d2595_full_ladder.json'), 'w'), indent=1, default=float)
fmt = lambda r: f"{r['layer']:30s} {100*r['fraction']:6.2f}% ratio {r['ratio']:.3f} " + ((' '.join(f"{k}={v:.3g}" for k, v in r['median'].items()) + ' IQR ' + ' '.join(f"{v:.2g}" for v in r['iqr'].values())) if r['n'] else 'EMPTY')
print(f"H_inf {H:.3g}"); [print(fmt(r)) for r in fwd]
print({k: v for k, v in S1.items() if k not in ('forward',)} if True else '')
print('SET2', json.dumps(S2, default=float)); print('SET3', json.dumps(S3, default=float)); print('SET4', json.dumps(S4)); print(out['verdict'])
