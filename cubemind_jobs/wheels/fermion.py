"""Fermion wheel (C114, lock field_tests/rules/PREREG_C114_FERMION.md): all charged-fermion mass ratios, CKM, neutrino splittings and PMNS
measured at once from Yukawa matrices, against the registry anchors.
  M0 control   SM matrices built from the anchors with random unitary rotations must return the anchors (E21).
  M1 quiver LO Y_ij = eps_ijk v_k  (D3 at C^3/Z3, 33-sector Yukawa); PS: Y_d = Y_e (same bidoublet component), Y_nu = Y_u; inverse seesaw M, mu ~ 1.
  M2 quiver + Leigh-Strassler cubic h delta_ijk (one complex h shared by all sectors).
  M3 (post-lock, exploratory, DEVIATION 1) quiver + q-deformation c |eps_ijk|.
python fermion.py [control|fit M1|fit M2|fit M3|all]   -> cloud_runs/C114_fermion.json (lens U42 reads it)"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REG = json.load(open(os.path.join(HERE, 'data_registry.json')))
OUT = os.path.join(HERE, 'cloud_runs', 'C114_fermion.json')
EPS = np.zeros((3, 3, 3))
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): EPS[i, j, k] = 1; EPS[j, i, k] = -1
DEL = np.zeros((3, 3, 3));
for i in range(3): DEL[i, i, i] = 1

def r(k): return REG[k][0]
def anchors():
    a = dict(u_t=r('y_u')/r('y_t'), c_t=r('y_c')/r('y_t'), d_b=r('y_d')/r('y_b'), s_b=r('y_s')/r('y_b'), e_tau=r('y_e')/r('y_tau'), mu_tau=r('y_mu')/r('y_tau'),
             b_tau=r('y_b')/r('y_tau'), th12=r('ckm_th12'), th23=r('ckm_th23'), th13=r('ckm_th13'), delta=r('ckm_delta'),
             dmratio=r('dm21')/r('dm3l'), s2t12=r('theta12'), s2t13=r('s2th13'), s2t23=r('s2th23'))
    w = {k: ('log', 0.15) for k in ('u_t', 'c_t', 'd_b', 's_b', 'e_tau', 'mu_tau', 'b_tau')}
    w.update(th12=('lin', max(REG['ckm_th12'][1], 0.1*a['th12'])), th23=('lin', max(REG['ckm_th23'][1], 0.1*a['th23'])), th13=('lin', max(REG['ckm_th13'][1], 0.1*a['th13'])),
             delta=('lin', 0.5), dmratio=('log', 0.15), s2t12=('lin', max(REG['theta12'][1], 0.1*a['s2t12'])), s2t13=('lin', max(REG['s2th13'][1], 0.1*a['s2t13'])), s2t23=('lin', 0.05))
    return a, w

def svd_asc(M):
    U, s, Vh = np.linalg.svd(M); o = np.argsort(s); return U[:, o], s[o]
def angles(V):
    s13 = min(abs(V[0, 2]), 1.0); c13 = math.sqrt(max(1 - s13*s13, 1e-30))
    s12 = min(abs(V[0, 1])/c13, 1.0); s23 = min(abs(V[1, 2])/c13, 1.0); c12 = math.sqrt(1 - s12*s12); c23 = math.sqrt(1 - s23*s23)
    J = (V[0, 1]*V[1, 2]*np.conj(V[0, 2])*np.conj(V[1, 1])).imag; den = c12*s12*c23*s23*c13*c13*s13
    sd = J/den if den > 1e-300 else 0.0
    cd = (s12*s12*s23*s23 + c12*c12*c23*c23*s13*s13 - abs(V[2, 0])**2)/(2*s12*s23*c12*c23*s13) if s12*s23*c12*c23*s13 > 1e-300 else 1.0
    return math.asin(s12), math.asin(s23), math.asin(s13), math.atan2(max(-1, min(1, sd)), max(-1, min(1, cd))) % (2*math.pi)
def observables(Yu, Yd, Ye, mnu):
    Uu, yu = svd_asc(Yu); Ud, yd = svd_asc(Yd); Ue, ye = svd_asc(Ye); Un, mn = svd_asc(mnu)
    t12, t23, t13, dl = angles(Uu.conj().T @ Ud)
    P = Ue.conj().T @ Un; p12, p23, p13, _ = angles(P)
    dm21 = mn[1]**2 - mn[0]**2; dm3l = mn[2]**2 - mn[0]**2
    return dict(u_t=yu[0]/yu[2], c_t=yu[1]/yu[2], d_b=yd[0]/yd[2], s_b=yd[1]/yd[2], e_tau=ye[0]/ye[2], mu_tau=ye[1]/ye[2], b_tau=yd[2]/ye[2],
                th12=t12, th23=t23, th13=t13, delta=dl, dmratio=dm21/dm3l if dm3l > 0 else 0.0,
                s2t12=math.sin(p12)**2, s2t13=math.sin(p13)**2, s2t23=math.sin(p23)**2)
def pulls(o):
    a, w = anchors(); P = {}
    for k, (kind, s) in w.items():
        if kind == 'log': P[k] = (math.log10(max(o[k], 1e-12)) - math.log10(a[k]))/s
        elif k == 'delta': d = (o[k] - a[k] + math.pi) % (2*math.pi) - math.pi; P[k] = d/s
        else: P[k] = (o[k] - a[k])/s
    return P
def light(p): return 'IN' if abs(p) <= 2 else ('EDGE' if abs(p) <= 3 else 'OUT')

def ckm(t12, t23, t13, d):
    s12, c12, s23, c23, s13, c13 = math.sin(t12), math.cos(t12), math.sin(t23), math.cos(t23), math.sin(t13), math.cos(t13); e = np.exp(-1j*d)
    return np.array([[c12*c13, s12*c13, s13*e], [-s12*c23 - c12*s23*s13/e, c12*c23 - s12*s23*s13/e, s23*c13], [s12*s23 - c12*c23*s13/e, -c12*s23 - s12*c23*s13/e, c23*c13]])
def haar(rng):
    Z = (rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)))/math.sqrt(2); Q, R = np.linalg.qr(Z); return Q*(np.diag(R)/abs(np.diag(R)))
def control(seed=7):
    """E21 for this wheel: anchors in -> anchors out, through random left/right rotations."""
    a, _ = anchors(); rng = np.random.default_rng(seed)
    yt, yb, yta = r('y_t'), r('y_b'), r('y_tau')
    Lu, Ru, Rd, Le, Re = (haar(rng) for _ in range(5))
    V = ckm(a['th12'], a['th23'], a['th13'], a['delta']); Ld = Lu @ V
    Yu = Lu @ np.diag([a['u_t']*yt, a['c_t']*yt, yt]) @ Ru.conj().T
    Yd = Ld @ np.diag([a['d_b']*yb, a['s_b']*yb, yb]) @ Rd.conj().T
    Ye = Le @ np.diag([a['e_tau']*yta, a['mu_tau']*yta, yta]) @ Re.conj().T
    m3 = math.sqrt(r('dm3l')); m2 = math.sqrt(r('dm21'))
    Up = ckm(math.asin(math.sqrt(a['s2t12'])), math.asin(math.sqrt(a['s2t23'])), math.asin(math.sqrt(a['s2t13'])), 3.0)
    Un = Le @ Up; mnu = Un @ np.diag([0.0, m2, m3]) @ Un.T
    o = observables(Yu, Yd, Ye, mnu); P = pulls(o)
    ok = all(abs(o[k] - a[k]) < 1e-8*max(1, abs(a[k])) for k in a if k != 'delta') and abs(((o['delta'] - a['delta'] + math.pi) % (2*math.pi)) - math.pi) < 1e-8
    # second control: eps.v has singular values (|v|, |v|, 0) analytically
    v = rng.normal(size=3) + 1j*rng.normal(size=3); s = np.linalg.svd(np.einsum('ijk,k->ij', EPS, v), compute_uv=False)
    ok2 = abs(s[0] - np.linalg.norm(v)) < 1e-10 and abs(s[1] - np.linalg.norm(v)) < 1e-10 and s[2] < 1e-10
    return dict(PASS=bool(ok and ok2), anchors_back=bool(ok), eps_svd=bool(ok2), max_pull=max(abs(x) for x in P.values()))

def dp1(v, r, delta=0.0):
    X, Y, Z = v; return np.array([[delta, Z, -Y], [-r*Z, 0, r*X], [Y, -X, 0]], complex)
def build(model, x):
    u = x[0:3] + 1j*x[3:6]; d = x[6:9] + 1j*x[9:12]; T = EPS.astype(complex)
    if model == 'M8':   # C429 H-3E: one blow-up per sector (three dP3 exceptional curves); FITTED
        e = x[12:15] + 1j*x[15:18]; nu = x[18:21] + 1j*x[21:24]; ru, rd, re = abs(x[24]), abs(x[27]), abs(x[28]); de = x[25] + 1j*x[26]
        return dp1(u, ru, de), dp1(d, rd, de), dp1(e, re, de), dp1(nu, re, de) @ dp1(nu, re, de).T
    if model == 'M7':   # C429: SM at the dP3 point - leptons and neutrinos on their own vectors (no Pati-Salam relations); FITTED, non-predictive
        e = x[12:15] + 1j*x[15:18]; nu = x[18:21] + 1j*x[21:24]; r = abs(x[24]); de = x[25] + 1j*x[26]
        Yu = dp1(u, r, de); Yd = dp1(d, r, de); Ye = dp1(e, r, de); Yn = dp1(nu, r, de); return Yu, Yd, Ye, Yn @ Yn.T
    if model in ('M4', 'M5'):
        r = abs(x[12]); de = (x[13] + 1j*x[14]) if model == 'M5' else 0.0
        Yu = dp1(u, r, de); Yd = dp1(d, r, de); return Yu, Yd, Yd.copy(), Yu @ Yu.T
    if model == 'M2': T = T + (x[12] + 1j*x[13])*DEL
    if model == 'M3': T = T + (x[12] + 1j*x[13])*np.abs(EPS)
    Yu = np.einsum('ijk,k->ij', T, u); Yd = np.einsum('ijk,k->ij', T, d)
    return Yu, Yd, Yd.copy(), Yu @ Yu.T           # PS: Y_e = Y_d, m_nu ~ m_D m_D^T (inverse seesaw, M and mu ~ 1)
NPAR = dict(M1=12, M2=14, M3=14, M4=13, M5=15, M7=27, M8=29); KEFF = dict(M1=8, M2=10, M3=10, M4=9, M5=11, M7=21, M8=23)   # norm + phase of u and d drop out of every ratio and angle
def chi2(model, x):
    try: P = pulls(observables(*build(model, x)))
    except Exception: return 1e9
    return sum(p*p for p in P.values())
def fit(model, nseed=64, seed=1):
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed); best = None
    for _ in range(nseed):
        x0 = rng.normal(size=NPAR[model])
        res = minimize(lambda x: chi2(model, x), x0, method='Nelder-Mead', options=dict(maxiter=6000, xatol=1e-9, fatol=1e-9))
        if best is None or res.fun < best.fun: best = res
    o = observables(*build(model, best.x)); P = pulls(o); n = len(P); k = KEFF[model]
    return dict(model=model, chi2=best.fun, n=n, k=k, dof=n - k, AIC=best.fun + 2*k, BIC=best.fun + k*math.log(n),
                predictive=bool(k < n and best.fun/max(n - k, 1) <= 2), obs=o, pulls=P, lights={kk: light(p) for kk, p in P.items()}, x=list(best.x))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    c = control(); print('M0 control:', c)
    if not c['PASS']: sys.exit('control FAILED - no verdict (E21)')
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}; res['control'] = c
    models = ['M1', 'M2', 'M3', 'M4', 'M5'] if cmd == 'all' else [sys.argv[2]] if cmd == 'fit' else []
    for m in models:
        f = fit(m); res[m] = f
        print(f"{m}: chi2 {f['chi2']:.1f}  n {f['n']}  k {f['k']}  AIC {f['AIC']:.1f}  BIC {f['BIC']:.1f}  predictive {f['predictive']}")
        print('   ', {k: f'{v:+.1f}' for k, v in f['pulls'].items()})
    json.dump(res, open(OUT, 'w'), indent=1, default=float)
