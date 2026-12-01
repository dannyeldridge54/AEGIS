"""C128 the sound of the early universe (lock PREREG_C128_SOUND): one ruler r_d read by the CMB (acoustic scale) and by DESI DR2 BAO (7 distances).
python sound.py [candidate]  ->  notes, pulls, harmonic ladder, breathing scan (h, omega_m, w0, wa)."""
import json, os, math, sys
import numpy as np
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); C = 299792.458
DESI = [('BGS', 0.295, 'V', 7.942, 0.075, None, None, None),
        ('LRG1', 0.510, 'MH', 13.588, 0.167, 21.863, 0.425, -0.459), ('LRG2', 0.706, 'MH', 17.351, 0.177, 19.455, 0.330, -0.404),
        ('LRG3+ELG1', 0.934, 'MH', 21.576, 0.152, 17.641, 0.193, -0.416), ('ELG2', 1.321, 'MH', 27.601, 0.318, 14.176, 0.221, -0.434),
        ('QSO', 1.484, 'MH', 30.512, 0.760, 12.817, 0.516, -0.500), ('Lya', 2.330, 'MH', 38.988, 0.531, 8.632, 0.101, -0.431)]
TH = (1.04110, 0.00031)
_REGC = [None, None]
def REG():   # C230 speed: re-read the registry only when the file changes (it was parsed on every call)
    fn = os.path.join(HERE, 'data_registry.json'); m = os.path.getmtime(fn)
    if _REGC[0] != m: _REGC[1] = json.load(open(fn)); _REGC[0] = m
    return _REGC[1]   # read-only by convention (no caller writes into it)
_UGRID = np.linspace(0.0, math.log(1101.0), 6001); _ZGRID = np.expm1(_UGRID); _AGRID = 1/(1 + _ZGRID); _DU = np.diff(_UGRID)   # C230: grid built once (trapezoid; Simpson tested, no faster)
def model(h, om, ob, w0, wa, onu=0.00064, dN=0.0):
    Om = om/h/h; Or = 4.18e-5/h/h*(1 + 0.2271*(3.044 + dN))/(1 + 0.2271*3.044); Ol = 1 - Om - Or   # C184: extra radiation dN
    def E(z):
        a = 1/(1 + z); x = Om*(1 + z)**3 + Or*(1 + z)**4 + Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a))
        return math.sqrt(x) if x > 1e-12 else 1e-6   # C189: an unphysical corner (H^2 <= 0) gets a huge chi2 instead of a crash
    _u = _UGRID; _z = _ZGRID; _a = _AGRID   # C228/C230: one vectorised comoving-distance table per model (grid precomputed once)
    _x = Om*(1 + _z)**3 + Or*(1 + _z)**4 + Ol*_a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - _a)); _E = np.where(_x > 1e-12, np.sqrt(np.maximum(_x, 1e-300)), 1e-6)
    _f = (1 + _z)/_E; _cum = np.concatenate(([0.0], np.cumsum(0.5*(_f[1:] + _f[:-1])*_DU)))*C/(100*h)
    def DM(z): return float(np.interp(math.log1p(z), _u, _cum))
    DH = lambda z: C/(100*h)/E(z)
    rd = 55.154*math.exp(-72.3*(onu + 0.0006)**2)/((om - onu)**0.25351*ob**0.12807)
    if dN:
        import boltz as B_; rd *= B_.rd_ratio(dN, ob, om - ob - onu)   # C184: CAMB-calibrated ruler shrink
    return DH, DM, rd
def notes(h, om, ob, w0, wa):
    DH, DM, rd = model(h, om, ob, w0, wa); out = []
    for name, z, kind, a, sa, b, sb, r in DESI:
        if kind == 'V':
            dv = (z*DM(z)**2*DH(z))**(1/3)/rd; out.append((name + ' D_V', (dv - a)/sa, dv, a))
        else:
            m, hh = DM(z)/rd, DH(z)/rd; out.append((name + ' D_M', (m - a)/sa, m, a)); out.append((name + ' D_H', (hh - b)/sb, hh, b))
    th = 100*0.9816*rd/DM(1089.9); out.append(('CMB theta*', (th - TH[0])/TH[1], th, TH[0]))
    return out
def chi2(h, om, ob, w0, wa):
    DH, DM, rd = model(h, om, ob, w0, wa); c = 0.0
    for name, z, kind, a, sa, b, sb, r in DESI:
        if kind == 'V': c += (((z*DM(z)**2*DH(z))**(1/3)/rd - a)/sa)**2
        else:
            v = np.array([DM(z)/rd - a, DH(z)/rd - b]); Cv = np.array([[sa*sa, r*sa*sb], [r*sa*sb, sb*sb]]); c += float(v @ np.linalg.solve(Cv, v))
    th = 100*0.9816*rd/DM(1089.9); return c + ((th - TH[0])/TH[1])**2
from functools import lru_cache
@lru_cache(maxsize=16384)   # C181: same inputs, same answer - keep it
def fit_h(om, ob, w0, wa):
    from scipy.optimize import minimize_scalar
    r = minimize_scalar(lambda h: chi2(h, om, ob, w0, wa), bounds=(0.6, 0.78), method='bounded'); return r.fun, r.x
def u50(w0_thread, wa_thread):
    R = REG(); om, ob = R['omega_m'][0], R['omega_b'][0]
    cT, hT = fit_h(om, ob, w0_thread, wa_thread); cL, hL = fit_h(om, ob, -1.0, 0.0); dof = 14 - 1
    return dict(chi2_sound_thread=cT, chi2_sound_LCDM=cL, h_sound_thread=hT, h_sound_LCDM=hL, light_sound=0.0 if cT/dof <= 1.5 else (1.0 if cT/dof <= 2 else 2.0))
def breathe(ob):
    """breathing scan over (omega_m, w0, wa) with h fitted: seeds on a grid, then shrink."""
    from scipy.optimize import minimize
    best = None
    for om in (0.135, 0.143, 0.150):
        for w0 in (-1.0, -0.8, -0.6):
            for wa in (-1.0, -0.4, 0.0):
                r = minimize(lambda x: fit_h(x[0], ob, x[1], x[2])[0], [om, w0, wa], method='Nelder-Mead', options=dict(maxiter=300, xatol=1e-4, fatol=1e-3))
                if best is None or r.fun < best.fun: best = r
    om, w0, wa = best.x; c, h = fit_h(om, ob, w0, wa); return dict(chi2=c, h=h, omega_m=om, w0=w0, wa=wa)
if __name__ == '__main__':
    sys.path.insert(0, HERE); import field as FD
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror'; g, d, der, src, where, F = FD.wire(cand)
    R = REG(); om, ob = R['omega_m'][0], R['omega_b'][0]; w0, wa = d['w0_thread'], d['wa_thread']
    u = u50(w0, wa); print('SOUND (DESI DR2 + CMB theta*):', {k: round(float(v), 3) for k, v in u.items()})
    for tag, (W0, WA, h) in (('thread', (w0, wa, u['h_sound_thread'])), ('LCDM', (-1.0, 0.0, u['h_sound_LCDM']))):
        print(f'  notes on the {tag} (h {h:.4f}):  ' + '  '.join(f'{n} {p:+.1f}' for n, p, _, _ in notes(h, om, ob, W0, WA)))
    _, _, rd = model(u['h_sound_thread'], om, ob, w0, wa); lA = math.pi/(TH[0]/100)
    print(f'  ruler r_d = {rd:.2f} Mpc;  harmonic ladder: l_A = {lA:.1f} -> notes l_n ~ l_A (n - 0.27): ' + ', '.join(f'{lA*(n - 0.27):.0f}' for n in range(1, 7)))
    b = breathe(ob); print('  BREATH (omega_m, w0, wa free, h fitted):', {k: round(float(v), 4) for k, v in b.items()})
    print('  notes at the breath point:  ' + '  '.join(f'{n} {p:+.1f}' for n, p, _, _ in notes(b['h'], b['omega_m'], ob, b['w0'], b['wa'])))
    json.dump(dict(u50={k: float(v) for k, v in u.items()}, breath={k: float(v) for k, v in b.items()}), open(os.path.join(HERE, 'cloud_runs', f'C128_sound_{cand}.json'), 'w'), indent=1)

# ---- C183: does the ruler drift with time? r_d(z) = r_d (1 + beta ln(1+z)) ----
def chi2_drift(h, om, ob, w0, wa, beta, data=None, dN=0.0):
    DH, DM, rd = model(h, om, ob, w0, wa, dN=dN); c = 0.0; f = lambda z: rd*(1 + beta*math.log(1 + z))
    for name, z, kind, a, sa, b, sb, r in (data or DESI):
        R_ = f(z)
        if kind == 'V': c += (((z*DM(z)**2*DH(z))**(1/3)/R_ - a)/sa)**2
        else:
            v = np.array([DM(z)/R_ - a, DH(z)/R_ - b]); Cv = np.array([[sa*sa, r*sa*sb], [r*sa*sb, sb*sb]]); c += float(v @ np.linalg.solve(Cv, v))
    T_ = TH if data is None else _THmock   # theta* datum (the mock's own in the control)
    th = 100*0.9816*f(1089.9)/DM(1089.9); return c + ((th - T_[0])/T_[1])**2
_THmock = TH
def fit_drift(om, ob, w0, wa, data=None):
    from scipy.optimize import minimize
    F = lambda x: chi2_drift(x[0], om, ob, w0, wa, x[1], data)
    best = min((minimize(F, [h0, 0.0], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-9, maxiter=2000)) for h0 in (0.66, 0.70)), key=lambda r: r.fun)
    h, b = best.x; e = 2e-3
    c2 = (chi2_drift(h, om, ob, w0, wa, b + e, data) - 2*best.fun + chi2_drift(h, om, ob, w0, wa, b - e, data))/e**2   # profile approx: h refit below
    from scipy.optimize import minimize_scalar
    prof = lambda bb: minimize_scalar(lambda hh: chi2_drift(hh, om, ob, w0, wa, bb, data), bounds=(0.55, 0.85), method='bounded').fun
    p0 = prof(b); c2 = (prof(b + e) - 2*p0 + prof(b - e))/e**2
    return dict(beta=b, sigma=math.sqrt(2/c2) if c2 > 0 else float('inf'), h=h, chi2=best.fun, chi2_nodrift=fit_h(om, ob, w0, wa)[0])
def drift_control():
    global _THmock
    R = REG(); om, ob = R['omega_m'][0], R['omega_b'][0]; _, h = fit_h(om, ob, -1.0, 0.0)
    DH, DM, rd = model(h, om, ob, -1.0, 0.0); f = lambda z: rd*(1 + 0.01*math.log(1 + z)); mock = []
    for name, z, kind, a, sa, b, sb, r in DESI:
        if kind == 'V': mock.append((name, z, kind, (z*DM(z)**2*DH(z))**(1/3)/f(z), sa, b, sb, r))
        else: mock.append((name, z, kind, DM(z)/f(z), sa, DH(z)/f(z), sb, r))
    _THmock = (100*0.9816*f(1089.9)/DM(1089.9), TH[1])
    try: r = fit_drift(om, ob, -1.0, 0.0, mock)
    finally: _THmock = TH
    return dict(beta_rec=r['beta'], ok=abs(r['beta'] - 0.01) < 1e-3)
@lru_cache(maxsize=4096)   # C189: heavy fit - same dark energy, same answer
def _u58(w0_thread, wa_thread):
    R = REG(); om, ob = R['omega_m'][0], R['omega_b'][0]; t = fit_drift(om, ob, w0_thread, wa_thread); l = fit_drift(om, ob, -1.0, 0.0)
    z = abs(t['beta'])/t['sigma']
    return dict(beta_drift=t['beta'], sigma_drift=t['sigma'], beta_drift_LCDM=l['beta'], sigma_drift_LCDM=l['sigma'], light_drift=0.0 if z < 2 else (1.0 if z < 3 else 2.0))

# ---- C184: dark radiation shrinks the ruler; does it absorb the drift? ----
def fit_coupled(om, ob, w0=-1.0, wa=0.0):
    from scipy.optimize import minimize, minimize_scalar
    F = lambda x: chi2_drift(x[0], om, ob, w0, wa, 0.0, dN=min(max(x[1], 0.0), 1.0)) + (1e4*(x[1]-1)**2 if x[1] > 1 else 0) + (1e4*x[1]**2 if x[1] < 0 else 0)
    best = min((minimize(F, [h0, n0], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-8, maxiter=3000)) for h0 in (0.67, 0.70) for n0 in (0.05, 0.5)), key=lambda r: r.fun)
    h, dN = best.x; dN = min(max(dN, 0.0), 1.0)
    G = lambda b: minimize_scalar(lambda hh: chi2_drift(hh, om, ob, w0, wa, b, dN=dN), bounds=(0.55, 0.85), method='bounded')
    bs = np.linspace(-0.0015, 0.0010, 51); prof = [G(b).fun for b in bs]; i = int(np.argmin(prof)); bb = bs[max(1, min(i, 49))]
    e = 2e-4; p0 = G(bb).fun; c2 = (G(bb + e).fun - 2*p0 + G(bb - e).fun)/e**2
    from scipy.optimize import minimize_scalar as ms
    bref = ms(lambda b: G(b).fun, bounds=(bb - 3e-4, bb + 3e-4), method='bounded').x
    return dict(dNeff=dN, h=h, chi2=best.fun, beta=bref, sigma=math.sqrt(2/c2) if c2 > 0 else float('inf'))
@lru_cache(maxsize=4096)
def _u59(w0_thread, wa_thread):
    R = REG(); om, ob = R['omega_m'][0], R['omega_b'][0]; r = fit_coupled(om, ob, w0_thread, wa_thread); z = abs(r['beta'])/r['sigma']
    ok = r['dNeff'] <= _dN_allow()   # C199 (referee R4): the registry N_eff, not a hard-coded 0.3
    return dict(dNeff_coupled=r['dNeff'], H0_coupled=100*r['h'], beta_coupled=r['beta'], sigma_coupled=r['sigma'],
                light_coupled=0.0 if (ok and z < 2) else (1.0 if (ok and z < 3) else 2.0))

def u58(w0_thread, wa_thread): return dict(_u58(round(float(w0_thread), 4), round(float(wa_thread), 4)))
def u59(w0_thread, wa_thread): return dict(_u59(round(float(w0_thread), 4), round(float(wa_thread), 4)))

# ---- C189 speed: U58/U59 depend only on (w0, wa) - a table on the knob box, built once and stored on disk, read by interpolation ----
_W0G = [round(-1.6 + 0.1*k, 2) for k in range(14)]; _WAG = [round(-3.0 + 0.25*k, 2) for k in range(17)]; _TAB = None   # C189: 0.5 steps missed the 0.1-sigma control (0.14 sigma off-grid); 0.25 steps
def _table():
    global _TAB
    if _TAB is not None: return _TAB
    import hashlib, inspect, pickle, boltz as B_
    R = REG(); key = hashlib.sha256((inspect.getsource(model) + inspect.getsource(chi2_drift) + inspect.getsource(fit_drift) + inspect.getsource(fit_coupled) + inspect.getsource(_u58.__wrapped__)
                                     + inspect.getsource(_u59.__wrapped__) + inspect.getsource(B_) + repr((R['omega_m'], R['omega_b'], DESI, TH, _W0G, _WAG))).encode()).hexdigest()[:16]
    fn = os.path.join(HERE, 'cloud_runs', f'.ruler_table_{key}.pkl')
    try: _TAB = pickle.load(open(fn, 'rb')); return _TAB
    except Exception: pass
    t58 = {(a, b): _u58.__wrapped__(a, b) for a in _W0G for b in _WAG}; t59 = {(a, b): _u59.__wrapped__(a, b) for a in _W0G for b in _WAG}
    _TAB = (t58, t59)
    try: pickle.dump(_TAB, open(fn + '.tmp', 'wb')); os.replace(fn + '.tmp', fn)
    except Exception: pass
    return _TAB
def _interp(tab, w0, wa, keys):
    from scipy.interpolate import RegularGridInterpolator as RGI
    out = {}
    for k in keys:
        Z = np.array([[float(tab[(a, b)][k]) for b in _WAG] for a in _W0G]); out[k] = float(RGI((_W0G, _WAG), Z)((w0, wa)))
    return out
def _inbox(w0, wa): return _W0G[0] <= w0 <= _W0G[-1] and _WAG[0] <= wa <= _WAG[-1]
def u58(w0_thread, wa_thread):
    w0, wa = float(w0_thread), float(wa_thread)
    if not _inbox(w0, wa): return dict(_u58(round(w0, 4), round(wa, 4)))
    o = _interp(_table()[0], w0, wa, ['beta_drift', 'sigma_drift', 'beta_drift_LCDM', 'sigma_drift_LCDM']); z = abs(o['beta_drift'])/o['sigma_drift']
    o['light_drift'] = 0.0 if z < 2 else (1.0 if z < 3 else 2.0); return o
def _dN_allow():   # C184 D1: the extra-radiation allowance comes from the registry N_eff at 2 sigma
    R = REG(); return R['N_eff'][0] + 2*R['N_eff'][1] - 3.044
def u59(w0_thread, wa_thread):
    w0, wa = float(w0_thread), float(wa_thread)
    if not _inbox(w0, wa): return dict(_u59(round(w0, 4), round(wa, 4)))
    o = _interp(_table()[1], w0, wa, ['dNeff_coupled', 'H0_coupled', 'beta_coupled', 'sigma_coupled']); z = abs(o['beta_coupled'])/o['sigma_coupled']
    A = _dN_allow(); o['light_coupled'] = 0.0 if (o['dNeff_coupled'] <= A and z < 2) else (1.0 if (o['dNeff_coupled'] <= A and z < 3) else 2.0); return o
def ruler_table_control():   # grid points reproduce the direct fit exactly; an off-grid point within 10% of sigma
    a = u58(-1.0, 0.0); b = _u58.__wrapped__(-1.0, 0.0); c = u58(-0.85, -0.55); e = _u58.__wrapped__(-0.85, -0.55)
    return dict(ok=abs(a['beta_drift'] - b['beta_drift']) < 1e-12 and abs(c['beta_drift'] - e['beta_drift']) < 0.1*e['sigma_drift'], off_grid_err_sigma=abs(c['beta_drift'] - e['beta_drift'])/e['sigma_drift'])
