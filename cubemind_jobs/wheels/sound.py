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
def _rd(om, ob, dN, onu=0.00064):
    rd = 55.154*math.exp(-72.3*(onu + 0.0006)**2)/((om - onu)**0.25351*ob**0.12807)
    if dN:
        rd *= _rd_ratio(dN, ob, om - ob - onu)   # C184: CAMB-calibrated ruler shrink
    return rd
_RDT = {}
def _rd_ratio(dN, ombh2, omch2):   # boltz.rd_ratio with its (expensive, deterministic) table memoised per rounded (omega_b, omega_c)
    import boltz as B_; k = (round(ombh2, 6), round(omch2, 6)); t = _RDT.get(k)
    if t is None:
        if len(_RDT) > 256: _RDT.clear()
        t = _RDT[k] = B_.rd_ratio_table(*k)
    return float(np.interp(dN, t[0], t[1]))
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
# ---- C231 speed: DM only at the needed redshifts. The 6001-node trapezoid + linear-interp of model() is reproduced EXACTLY as a fixed linear map
# (rows of _plan['M'] applied to f = (1+z)/E on the grid), so the numbers equal model()'s to rounding; E(z) at the data points is evaluated directly. ----
_TRW = (0.5*np.concatenate(([0.0], _DU)), 0.5*np.concatenate((_DU, [0.0])))   # trapezoid weight of node k on the left / right interval
_PLANS = {}; _DEC = {}; _VALS = [None, None]
def _plan(data):
    zs = tuple(r[1] for r in data); kd = tuple(r[2] for r in data); key = (zs, kd)
    p = _PLANS.get(key)
    if p is None:
        allz = np.array(list(zs) + [1089.9]); xs = np.array([math.log1p(z) for z in allz]); M = np.zeros((len(allz), len(_UGRID)))
        for j, x in enumerate(xs):   # same bracketing and linear weights as np.interp on the grid
            i = int(min(max(np.searchsorted(_UGRID, x, side='right') - 1, 0), len(_UGRID) - 2)); t = (x - _UGRID[i])/(_UGRID[i + 1] - _UGRID[i])
            def cum_row(n):
                r = np.zeros(len(_UGRID))
                if n > 0: r[:n + 1] += _TRW[0][:n + 1]; r[:n] += _TRW[1][:n]
                return r
            M[j] = (1 - t)*cum_row(i) + t*cum_row(i + 1)
        K = int(np.nonzero(M[:-1].any(axis=0))[0].max()) + 1; zz = np.array(zs); isV = np.array([k == 'V' for k in kd])
        p = dict(Ms=np.ascontiguousarray(M[:-1, :K]), Mc=M[-1].copy(), K=K, z=zz, P3=(1 + zz)**3, P4=(1 + zz)**4, az=1/(1 + zz), lz=np.array([math.log(1 + z) for z in allz]), iv=np.where(isV)[0], im=np.where(~isV)[0], zc=allz)
        if len(_PLANS) > 32: _PLANS.clear()
        _PLANS[key] = p
    return p
def _vals(data):
    if _VALS[0] is data: return _VALS[1]
    p = _plan(data); rows = []
    for k, (name, z, kind, a, sa, b, sb, r) in enumerate(data):
        if kind == 'V': rows.append((True, z, a, sa, 0.0, 1.0, 0.0, 1.0, math.log(1 + z)))
        else: rows.append((False, z, a, sa, b, sb, r, 1.0/(1.0 - r*r), math.log(1 + z)))
    _VALS[0] = data; _VALS[1] = rows; return rows
def _de(plan, w0, wa):   # stacked basis [(1+z)^3, (1+z)^4, DE shape] on the grid followed by the data redshifts: x = (Om, Or, Ol) @ G
    k = (id(plan), w0, wa); d = _DEC.get(k)
    if d is None:
        if len(_DEC) > 64: _DEC.clear()
        e = -3*(1 + w0 + wa); az = plan['az']
        d = np.hstack((np.vstack((_P3G, _P4G, _AGRID**e*np.exp(-3*wa*(1 - _AGRID)))), np.vstack((plan['P3'], plan['P4'], az**e*np.exp(-3*wa*(1 - az)))))); _DEC[k] = d
    return d
def _bao_cmb(h, om, w0, wa, dN, data):
    """DM at every data z and at z* (the last entry), DH at every data z, for the model(h, om, ...) geometry (lists of floats)."""
    p = _plan(data); Om = om/h/h; Or = 4.18e-5/h/h*(1 + 0.2271*(3.044 + dN))/(1 + 0.2271*3.044); x = np.array((Om, Or, 1 - Om - Or))@_de(p, w0, wa)
    if x.min() > 1e-12: s = np.sqrt(x)
    else: s = np.where(x > 1e-12, np.sqrt(np.maximum(x, 1e-300)), 1e-6)   # C189 guard
    k = C/(100*h); N = len(_ZP1); f = _ZP1/s[:N]; return ((p['Ms']@f[:p['K']])*k).tolist() + [float(p['Mc']@f)*k], (k/s[N:]).tolist()
_P3G = (1 + _ZGRID)**3; _P4G = (1 + _ZGRID)**4; _ZP1 = 1 + _ZGRID
def notes(h, om, ob, w0, wa):
    DH, DM, rd = model(h, om, ob, w0, wa); out = []
    for name, z, kind, a, sa, b, sb, r in DESI:
        if kind == 'V':
            dv = (z*DM(z)**2*DH(z))**(1/3)/rd; out.append((name + ' D_V', (dv - a)/sa, dv, a))
        else:
            m, hh = DM(z)/rd, DH(z)/rd; out.append((name + ' D_M', (m - a)/sa, m, a)); out.append((name + ' D_H', (hh - b)/sb, hh, b))
    th = 100*0.9816*rd/DM(1089.9); out.append(('CMB theta*', (th - TH[0])/TH[1], th, TH[0]))
    return out
def chi2(h, om, ob, w0, wa): return chi2_drift(h, om, ob, w0, wa, 0.0)   # C231: R = rd*(1 + 0*ln(1+z)) = rd exactly, so the no-drift chi2 is the drift chi2 at beta = 0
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
    T_ = TH if data is None else _THmock; data = data or DESI; rd = _rd(om, ob, dN, 0.00064)   # theta* datum (the mock's own in the control)
    DM, DH = _bao_cmb(h, om, w0, wa, dN, data); c = 0.0; third = 1/3
    for j, (isV, z, a, sa, b, sb, r, ir, lz) in enumerate(_vals(data)):
        R = rd*(1 + beta*lz)
        if isV: q = ((z*DM[j]**2*DH[j])**third/R - a)/sa; c += q*q
        else: p0 = (DM[j]/R - a)/sa; p1 = (DH[j]/R - b)/sb; c += (p0*p0 - 2*r*p0*p1 + p1*p1)*ir
    th = 100*0.9816*(rd*(1 + beta*math.log(1 + 1089.9)))/DM[-1]; return c + ((th - T_[0])/T_[1])**2
_THmock = TH
# ---- C251 speed: fit_drift on the closed-form linear map. Distances at a 5-point h stencil come from ONE batched matrix product (the same _plan/_de map as
# chi2_drift), so dq/dh, d2q/dh2 are 4th-order finite differences and the beta dependence is analytic; full Newton in (h, beta) converges in a few steps.
# Nelder-Mead (the old path, _fit_drift_nm) stays as the check: SOUND_FIT=nm forces it; every SOUND_NM_CHECK-th call (default 50; 0 = off) both run and
# the closed form must reach a chi2 no worse than NM's (else the NM result is returned and a warning printed). Any non-convergence falls back to NM.
_NMC = [0]
def _qstencil(h, om, w0, wa, data, rd, dN=0.0, d=1e-4):
    """observables / their beta factors at h + d*(-2..2): q[m, i] with pred_i = q_i * g_i(beta)."""
    p = _plan(data); hs = h + d*np.arange(-2, 3); Om = om/hs/hs; Or = 4.18e-5/hs/hs*(1 + 0.2271*(3.044 + dN))/(1 + 0.2271*3.044)
    X = np.stack((Om, Or, 1 - Om - Or), 1)@_de(p, w0, wa); S = np.where(X > 1e-12, np.sqrt(np.maximum(X, 1e-300)), 1e-6)
    k = C/(100*hs); N = len(_ZP1); F = _ZP1/S[:, :N]; DM = (F[:, :p['K']]@p['Ms'].T)*k[:, None]; DMs = (F@p['Mc'])*k; DH = k[:, None]/S[:, N:]; cols = []
    for j, (isV, z, *_r) in enumerate(_vals(data)):
        if isV: cols.append((z*DM[:, j]**2*DH[:, j])**(1/3))
        else: cols += [DM[:, j], DH[:, j]]
    cols.append(1/DMs); return np.array(cols).T
def _wmat(data, T_):
    rows = _vals(data); n = sum(1 if r[0] else 2 for r in rows) + 1; W = np.zeros((n, n)); o = np.zeros(n); l = np.zeros(n); i = 0
    for isV, z, a, sa, b, sb, r, ir, lz in rows:
        if isV: W[i, i] = 1/sa**2; o[i] = a; l[i] = lz; i += 1
        else:
            W[i:i + 2, i:i + 2] = ir*np.array([[1/sa**2, -r/(sa*sb)], [-r/(sa*sb), 1/sb**2]]); o[i:i + 2] = a, b; l[i:i + 2] = lz; i += 2
    W[i, i] = 1/T_[1]**2; o[i] = T_[0]; l[i] = math.log(1 + 1089.9); return W, o, l
def _newton_drift(om, w0, wa, data, rd, T_, h, b, fix_b=False, it=300):
    W, o, l = _wmat(data, T_); th = np.zeros(len(o), bool); th[-1] = True; c0 = 100*0.9816*rd; G_ = [None]
    def parts(h, b):
        Q = _qstencil(h, om, w0, wa, data, rd); d = 1e-4; q = Q[2]; q1 = (Q[0] - 8*Q[1] + 8*Q[3] - Q[4])/(12*d); q2 = (-Q[0] + 16*Q[1] - 30*Q[2] + 16*Q[3] - Q[4])/(12*d*d)
        u = 1 + b*l; g = np.where(th, c0*u, 1/(rd*u)); g1 = np.where(th, c0*l, -l/(rd*u*u)); g2 = np.where(th, 0.0, 2*l*l/(rd*u**3))
        e = q*g - o; We = W@e; J = np.stack((q1*g, q*g1), 1); Hs = 2*J.T@W@J; G_[0] = Hs.copy()
        Hs[0, 0] += 2*We@(q2*g); Hs[0, 1] += 2*We@(q1*g1); Hs[1, 0] = Hs[0, 1]; Hs[1, 1] += 2*We@(q*g2)
        return float(e@We), 2*J.T@We, Hs
    c, gr, H = parts(h, b)
    for _ in range(it):
        if not (H[0, 0] > 0 and (fix_b or np.linalg.det(H) > 0)): H = G_[0]   # far from the minimum: Gauss-Newton (positive) curvature, line-searched
        if fix_b: st = np.array([-gr[0]/H[0, 0], 0.0])
        else: st = -np.linalg.solve(H, gr)
        if H is not G_[0] and abs(st[0]) < 1e-10*abs(h) and abs(st[1]) < 1e-10*max(abs(b), 1e-6): return h + st[0], b + st[1], H   # full Newton step this small: quadratic, error ~ step^2
        lam = 1.0
        for _ls in range(40):
            cn, gn, Hn = parts(h + lam*st[0], b + lam*st[1]); Gn = G_[0]
            if cn <= c*(1 + 1e-14) + 1e-300: break
            lam *= 0.5
        else: return None
        h, b = h + lam*st[0], b + lam*st[1]; c, gr, H = cn, gn, Hn; G_[0] = Gn
    return None
def _fit_drift_cf(om, ob, w0, wa, data=None):
    T_ = TH if data is None else _THmock; dat = data or DESI; rd = _rd(om, ob, 0.0, 0.00064); best = None
    for h0 in (0.66, 0.70):
        r = _newton_drift(om, w0, wa, dat, rd, T_, h0, 0.0)
        if r is None: return None
        f = chi2_drift(r[0], om, ob, w0, wa, r[1], data)
        if best is None or f < best[2]: best = (r[0], r[1], f, r[2])
    h, b, fun, Hb = best; e = 2e-3; dhdb = -Hb[0, 1]/Hb[0, 0] if Hb[0, 0] > 0 else 0.0   # profile path h(beta) to first order: Newton starts on it
    from scipy.optimize import minimize_scalar
    def prof(bb):   # same profile as the NM path (h on [0.55, 0.85]), solved exactly; the bounded search only if the optimum leaves the box
        r = _newton_drift(om, w0, wa, dat, rd, T_, min(max(h + dhdb*(bb - b), 0.56), 0.84), bb, fix_b=True)
        if r is not None and 0.55 <= r[0] <= 0.85: return chi2_drift(r[0], om, ob, w0, wa, bb, data)
        return minimize_scalar(lambda hh: chi2_drift(hh, om, ob, w0, wa, bb, data), bounds=(0.55, 0.85), method='bounded').fun
    p0 = fun if 0.55 <= h <= 0.85 else prof(b); c2 = (prof(b + e) - 2*p0 + prof(b - e))/e**2   # inside the box the profile at b IS the joint minimum
    return dict(beta=b, sigma=math.sqrt(2/c2) if c2 > 0 else float('inf'), h=h, chi2=fun, chi2_nodrift=fit_h(om, ob, w0, wa)[0])
def fit_drift(om, ob, w0, wa, data=None):
    mode = os.environ.get('SOUND_FIT', 'cf')
    if mode == 'nm': return _fit_drift_nm(om, ob, w0, wa, data)
    r = _fit_drift_cf(om, ob, w0, wa, data)
    if r is None: return _fit_drift_nm(om, ob, w0, wa, data)
    _NMC[0] += 1; N = int(os.environ.get('SOUND_NM_CHECK', '50') or 0)
    if N > 0 and _NMC[0] % N == 0:
        s = _fit_drift_nm(om, ob, w0, wa, data)
        if r['chi2'] > s['chi2']*(1 + 1e-9):
            print(f'sound.fit_drift: closed form chi2 {r["chi2"]:.10g} > NM {s["chi2"]:.10g} at {(om, ob, w0, wa)}; NM result used', file=sys.stderr); return s
    return r
def _fit_drift_nm(om, ob, w0, wa, data=None):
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
_FP = None
def _fingerprint():
    """16-hex key of the numbers the ruler table depends on: chi2_drift / fit_drift / fit_coupled evaluated at fixed probe points (rounded to 1e-8, so rounding-level
    changes from a speed refactor do not move it; any change to the physics does), plus the registry values, DESI, TH and the grids."""
    global _FP
    if _FP is not None: return _FP
    import hashlib, inspect, boltz as B_, scipy
    R = REG()   # sidecar cache (a speed shortcut only): the probe key last computed for this exact source + registry; a source edit re-runs the probes and the NUMBERS decide the key
    sh = hashlib.sha256((''.join(inspect.getsource(f) for f in (_rd, _rd_ratio, _plan, _vals, _de, _bao_cmb, model, chi2_drift, fit_drift, _fit_drift_nm, _fit_drift_cf, _newton_drift, _qstencil, _wmat, fit_coupled, fit_h, _u58.__wrapped__, _u59.__wrapped__, _fingerprint))
                         + inspect.getsource(B_) + repr((R['omega_m'], R['omega_b'], R['N_eff'], DESI, TH, np.__version__, scipy.__version__))).encode()).hexdigest()[:16]
    side = os.path.join(HERE, 'cloud_runs', f'.ruler_fp_{sh}.txt')
    try:
        k = open(side).read().strip(); assert len(k) == 16; _FP = k; return _FP
    except Exception: pass
    q = lambda v: round(float(v), 8) + 0.0; out = []
    for h, om, ob, w0, wa, beta, dN in ((0.6736, 0.143, 0.02237, -1.0, 0.0, 0.0, 0.0), (0.68, 0.14, 0.0224, -0.75, -0.9, 0.003, 0.0), (0.64, 0.15, 0.022, -0.4, -2.0, -0.002, 0.3)):
        out.append(q(chi2_drift(h, om, ob, w0, wa, beta, dN=dN)))
    for om, ob, w0, wa in ((0.143, 0.02237, -1.0, 0.0), (0.14, 0.0224, -0.75, -0.9)):
        r = fit_drift(om, ob, w0, wa); out += [q(r[k]) for k in ('beta', 'sigma', 'h', 'chi2', 'chi2_nodrift')]
    r = fit_coupled(0.143, 0.02237, -0.78, -0.4); out += [q(r[k]) for k in ('dNeff', 'h', 'chi2', 'beta', 'sigma')]
    _FP = hashlib.sha256(repr((out, R['omega_m'], R['omega_b'], DESI, TH, _W0G, _WAG, len(_UGRID), q(_UGRID[-1]))).encode()).hexdigest()[:16]
    try: open(side, 'w').write(_FP)
    except Exception: pass
    return _FP
def _table():
    global _TAB
    if _TAB is not None: return _TAB
    import hashlib, pickle
    key = _fingerprint()   # C231: keyed by what the code COMPUTES (fixed probe outputs + inputs), not by its source text - a pure speed refactor keeps the stored table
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
