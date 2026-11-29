"""D2589 (PREREG_D2589_CASCADE_13)."""
import json, math, os, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'four_engine_d2576.py')).read().split('F, itF =')[0]
E = {'__name__': 'm', '__file__': os.path.join(HERE, 'four_engine_d2576.py')}; exec(src, E)
MP = 2.435e18; VOL = 1.11e4; MW = 687.0; SV0 = 3e-24/1.1676e-17; X = 1 - 9*math.sqrt(3)/56
def gstar(T): return 228.75 if T > 3e3 else (106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75))))
base = E['P'](E['D'](dict(E['DIALS'])))
def pulls(dN): return E['ns']['pulls'](E['ns']['ev'](1/E['AS0'] - 1/base['alpha_s'], dN, dict(E['Hx'].ADOPTED, C=base['chi']/(E['K']*base['Vol']))))
def item_ok(p, k): return k not in E['ns']['unmet']({kk: v for kk, v in p.items() if kk == k}) if k in p else True
p0 = pulls(0.134); um0 = set(E['ns']['unmet'](p0))
def ok_of(k): return lambda d: k not in E['ns']['unmet'](pulls(d))
def window(k):
    f = ok_of(k); grid = np.linspace(0, 0.6, 61); ok = [f(d) for d in grid]
    if not any(ok): return None
    i0 = ok.index(True); i1 = len(ok) - 1 - ok[::-1].index(True)
    def bis(lo, hi):
        pl = f(lo)
        while hi - lo > 1e-9:
            m = (lo + hi)/2
            if f(m) == pl: lo = m
            else: hi = m
        return (lo + hi)/2
    lo = 0.0 if i0 == 0 else bis(grid[i0 - 1], grid[i0]); hi = 0.6 if i1 == 60 else bis(grid[i1], grid[i1 + 1])
    random.seed(hash(k) % 1000); s = [random.uniform(0, 0.6) for _ in range(200)]
    return dict(lo=lo, hi=hi, agree=sum(f(d) == (lo <= d <= hi) for d in s))
W = {k: window(k) for k in ('pull_DH', 'pull_Yp', 'dNeff')}
const_items = {k: (k not in um0) for k in p0 if k not in W}
def model(m32, Z, phi0):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; gaug = mv > 2*MW
    Gvis = unit*12*(4/3)*X*X*(2 if gaug else 1)/(128*math.pi) + 2*Z*Z*unit/(48*math.pi); Gax = unit/(48*math.pi); T = 1.0
    for _ in range(40): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt((Gvis + Gax)*MP)
    Tosc = (90/(math.pi**2*228.75))**0.25*math.sqrt(mv*MP); D = max(1.0, Tosc*phi0**2/6/T); f = D**(-4/3)
    dN = (43/7)*(10.75/gstar(T))**(1/3)*Gax/Gvis + 0.134*f
    if T > MW/25: Om = 0.12*(MW/2700)**2
    else:
        g = gstar(T); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; Om = max(2.74e8*MW*H/(SV0*s), 0.12*(MW/2700)**2)
    return T, D, dN, Om, 0.033*(m32/2.6e5)**1.5
def inw(k, d): return W[k]['lo'] <= d <= W[k]['hi']
LAYERS = [
 ('L1 inflation tilt', lambda q: all(const_items.get(k, True) for k in ('n_s', 'r', 'running'))),
 ('L2 alpha_s', lambda q: const_items.get('alpha_s', True)),
 ('L3 hold', lambda q: 5e3 <= base['Vol'] <= 5e4),
 ('L4 modulus decay T_R', lambda q: q[0] > 5e-3),
 ('L5 baryon room D<=1e3', lambda q: q[1] <= 1e3),
 ('L6 D/H', lambda q: inw('pull_DH', q[2])),
 ('R7 Y_p', lambda q: inw('pull_Yp', q[2])),
 ('R8 N_eff', lambda q: inw('dNeff', q[2])),
 ('R9 gravitino before wino freeze-out', lambda q: q[4] > MW/25),
 ('R10 Omega_wino', lambda q: q[3] <= 0.12),
 ('R11 dark-photon CMB', lambda q: base['cmb_ok']),
 ('R12 particle items', lambda q: all(const_items.get(k, True) for k in ('wino', 'gluino', 'proton', 'alpha_drift', 'sum_mnu', 'theta12', 'delta_CP', 'm_bb'))),
]
def grid(nm, nz, np_):
    LM, ZS, LP = np.linspace(9, 13, nm), np.linspace(0, 3, nz), np.linspace(-6, 0, np_)
    pts = np.array([(m, z, p) for m in LM for z in ZS for p in LP]); Q = [model(10**m, z, 10**p) for m, z, p in pts]
    return pts, Q
def cascade(pts, Q, order, skip=()):
    alive = np.ones(len(pts), bool); rows = []
    for name, fn in order:
        if name in skip: continue
        alive &= np.array([fn(q) for q in Q]); S = pts[alive]
        row = dict(layer=name, fraction=float(alive.mean()), n=int(alive.sum()))
        if len(S): row.update(median=dict(zip(['log_m32', 'Z', 'log_phi0'], np.median(S, axis=0).tolist())), iqr=dict(zip(['log_m32', 'Z', 'log_phi0'], (np.percentile(S, 75, axis=0) - np.percentile(S, 25, axis=0)).tolist())))
        rows.append(row)
    return rows, alive
pts, Q = grid(81, 121, 61)
fwd, aliveF = cascade(pts, Q, LAYERS); rev, aliveR = cascade(pts, Q, LAYERS[::-1]); noL5, _ = cascade(pts, Q, LAYERS, skip=('L5 baryon room D<=1e3',))
pts2, Q2 = grid(41, 61, 31); fwd2, _ = cascade(pts2, Q2, LAYERS)
res = dict(V_windows=W, constant_items=const_items, forward=fwd, reverse_final=rev[-1], same_final_set=bool(np.array_equal(aliveF, aliveR)), without_L5=noL5)
if fwd[-1]['n']:
    med = fwd[-1]['median']; rng = dict(log_m32=4, Z=3, log_phi0=6)
    res['resolution_check'] = all(abs(med[k] - fwd2[-1]['median'][k])/rng[k] < 0.02 for k in med) if fwd2[-1]['n'] else False
    m32, Z, phi0 = 10**med['log_m32'], med['Z'], 10**med['log_phi0']; T, D, dN, Om, Tg = model(m32, Z, phi0)
    def Nc(s): s['dN'] = dN; return s
    Fp, _ = E['run']([Nc, E['D'], E['V'], E['P']], dict(Vol=1e4)); Bp, _ = E['run']([E['P'], E['V'], E['D'], Nc], dict(dN=0.12))
    C13 = all(abs(Fp[k]/Bp[k] - 1) < 1e-6 if Bp[k] else abs(Fp[k]) < 1e-12 for k in E['KEYS']) and res['same_final_set']
    final_inside = bool(all(fn(model(m32, Z, phi0)) for _, fn in LAYERS))
    res['C13'] = dict(passes=C13, median_point=dict(m32=m32, Z=Z, phi0=phi0, T_R=T, D=D, dN=dN, Omega=Om, n_s=Fp['n_s'], M_s=Fp['M_s']), median_point_itself_passes=final_inside)
    res['verdict'] = 'PATTERN' if res['resolution_check'] and C13 else 'NOT-CLOSED'
else:
    res['verdict'] = 'EMPTY at ' + next(r['layer'] for r in fwd if r['n'] == 0)
res['V_window_samples_ok'] = all(w is None or w['agree'] == 200 for w in W.values())
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2589_cascade13.json'), 'w'), indent=1, default=float)
fmt = lambda r: f"{r['layer']:38s} survive {100*r['fraction']:6.2f}%  " + (('median ' + ' '.join(f"{k}={v:.3g}" for k, v in r['median'].items()) + '  IQR ' + ' '.join(f"{v:.3g}" for v in r['iqr'].values())) if r['n'] else 'EMPTY')
print('V windows', {k: (round(v['lo'], 4), round(v['hi'], 4), v['agree']) if v else None for k, v in W.items()}); print('constant items failing:', [k for k, v in const_items.items() if not v])
print('--- forward'); [print(fmt(r)) for r in fwd]
print('--- without L5'); [print(fmt(r)) for r in noL5[-1:]]
print('--- reverse final', fmt(rev[-1]), 'same set', res['same_final_set'])
print({k: v for k, v in res.items() if k in ('resolution_check', 'C13', 'verdict', 'V_window_samples_ok')})
