"""C151 (PREREG_C151_DARK_MIRROR): the dark wall as an exact copy of the visible quiver, broken by ONE number r = v_D / v.
All three dilations follow: d_e = r; d_a from QED running with charged thresholds x r; d_p from the dark QCD scale (thresholds x r).
python darkmirror.py  -> control + scan"""
import math
MZ = 91.1876; ALPHA_S = 0.118; AINV0 = 137.036
MQ = dict(u=2.2e-3, d=4.7e-3, s=0.095, c=1.27, b=4.18, t=172.7)
FERM = [('e', 0.000511, 1, 1), ('mu', 0.1057, 1, 1), ('tau', 1.777, 1, 1), ('u', MQ['u'], 3, 4/9), ('c', MQ['c'], 3, 4/9),
        ('d', MQ['d'], 3, 1/9), ('s', MQ['s'], 3, 1/9), ('b', MQ['b'], 3, 1/9)]
def _nf(mu, scale): return sum(1 for m in MQ.values() if m*scale < mu)
def _run(ainv, mu_from, mu_to, scale, n=4000):
    """one-loop alpha_3^-1 from mu_from to mu_to (log steps), nf from the thresholds x scale; returns (ainv_end, mu_pole or None)"""
    l0, l1 = math.log(mu_from), math.log(mu_to); h = (l1 - l0)/n
    for i in range(n):
        mu = math.exp(l0 + (i + 0.5)*h); b0 = 11 - 2*_nf(mu, scale)/3
        new = ainv + b0/(2*math.pi)*h
        if new <= 0: return 0.0, math.exp(l0 + i*h - ainv/(b0/(2*math.pi)))
        ainv = new
    return ainv, None
def _run_exact(ainv, mu_from, mu_to, scale):
    """C163 speed: one-loop alpha^-1 is linear in ln mu between quark thresholds - solve it segment by segment exactly (same answer as the 20000-step walk, no loop)."""
    th = sorted({m*scale for m in MQ.values() if min(mu_from, mu_to) < m*scale < max(mu_from, mu_to)}, reverse=mu_to < mu_from)
    pts = [mu_from] + th + [mu_to]
    for a, b in zip(pts, pts[1:]):
        mid = math.sqrt(a*b); slope = (11 - 2*_nf(mid, scale)/3)/(2*math.pi); new = ainv + slope*math.log(b/a)
        if new <= 0: return 0.0, a*math.exp(-ainv/slope)
        ainv = new
    return ainv, None
import functools
@functools.lru_cache(maxsize=4096)
def lam_qcd(r):
    mu0 = max(MZ, r*MQ['t'])*10
    a_hi, _ = _run_exact(1/ALPHA_S, MZ, mu0, 1.0)
    _, pole = _run_exact(a_hi, mu0, 1e-6, r)
    return pole
def lam_qcd_walk(r):   # the original stepping version, kept for the control

    mu0 = max(MZ, r*MQ['t'])*10
    a_hi, _ = _run(1/ALPHA_S, MZ, mu0, 1.0)                 # visible coupling up to where both sectors have 6 flavours
    _, pole = _run(a_hi, mu0, 1e-6, r, n=20000)             # dark coupling down with thresholds x r
    return pole
@functools.lru_cache(maxsize=4096)
def _dil(r):
    return _dilations(r)
def dilations(r): return dict(_dil(float(r)))
def _dilations(r):
    L0 = lam_qcd(1.0); LD = lam_qcd(r)
    d_p = max(LD/L0*0.938, (2*MQ['u'] + MQ['d'])*r)/0.938 if r != 1 else 1.0   # C199 (referee R1): a proton is uud, not uuu
    da_inv = AINV0 - sum(2*nc*q2/(3*math.pi)*min(math.log(r), max(0.0, math.log(MZ/m))) for _, m, nc, q2 in FERM)
    return dict(d_e=r, d_a=AINV0/da_inv, d_p=d_p, Lambda_vis=L0, Lambda_dark=LD)
def control():
    D = dilations(1.0); ok = all(abs(D[k] - 1) < 1e-9 for k in ('d_e', 'd_a', 'd_p')); L0 = D['Lambda_vis']
    return dict(PASS=ok and 0.05 < L0 < 0.5, Lambda_vis_GeV=L0, d=D)
if __name__ == '__main__':
    print('control', control())
    for r in (1, 10, 100, 1e3, 1e4, 1e5, 1e6):
        D = dilations(r); s = 5.3e7/((D['d_a']*D['d_e'])**2*D['d_p']); print(f"r {r:8.0e}  d_e {D['d_e']:.3g} d_a {D['d_a']:.3f} d_p {D['d_p']:.3g}  Lambda_D {D['Lambda_dark']:.3g}  sigma/m ~ {s:.3g} cm2/g")

# C152: dark radiation of the one-number mirror if the inflaton feeds both copies (separate entropy conservation, D1646 method)
DOF = [('gamma', 0, 2, 1), ('gluon', 'LQCD', 16, 1), ('e', 0.000511, 4, 7/8), ('mu', 0.1057, 4, 7/8), ('tau', 1.777, 4, 7/8),
       ('u', MQ['u'], 12, 7/8), ('d', MQ['d'], 12, 7/8), ('s', MQ['s'], 12, 7/8), ('c', MQ['c'], 12, 7/8), ('b', MQ['b'], 12, 7/8)]
def g_plasma(T, r):
    """dark photon-plasma entropy dof at dark temperature T (dark neutrinos excluded); dark hadrons after confinement neglected (heavy)"""
    D = dilations(r); g = 0.0
    for _, m, n, f in DOF:
        if m == 'LQCD': m = D['Lambda_dark']
        if m == 0 or T > m*r if m not in (D['Lambda_dark'],) else T > m: g += n*f
    return g
def dark_radiation(r, branching=1.0):
    """branching = Gamma_D / Gamma_V (energy split at reheating, same g on both sides by the copy symmetry)"""
    Tdec = 1e-3*r**(4/3)                       # dark weak freeze-out: G_F,D = G_F / r^2 -> T_dec x r^(4/3) (visible 1 MeV)
    gp = g_plasma(Tdec, r); y_over_x = (2/gp)**(1/3)
    x_sym = (3.909/(2 + 5.25*y_over_x**3))**(1/3)   # dark entropy today = visible (symmetric start)
    x = x_sym*branching**0.25; y = x*y_over_x
    return dict(T_dec_GeV=Tdec, g_plasma=gp, xi_today=x, dNeff=(8/7)*(11/4)**(4/3)*(x**4 + 2.625*y**4))
def branching_max(r, dN_max):
    from scipy.optimize import brentq
    f = lambda lb: dark_radiation(r, 10**lb)['dNeff'] - dN_max
    return 10**brentq(f, -12, 0) if f(0) > 0 else 1.0

# ---- C180: dark-atom transport cross section (Cline, Liu, Moore, Xue 1311.6468 Eq.10, Table 1) ----
_CLMX = [(1,.011,.221,.063),(5,.011,.178,.060),(10,.012,.197,.053),(20,.006,.251,.045),(30,.007,.241,.044),(40,.008,.233,.044),
 (50,.003,.331,.038),(60,.005,.277,.041),(70,.006,.259,.043),(80,.006,.251,.043),(90,.006,.258,.043),(100,.003,.325,.039),
 (200,.005,.280,.045),(300,.005,.281,.047),(400,.005,.290,.049),(500,.005,.306,.051),(600,.004,.333,.051),(700,.005,.333,.053),
 (800,.006,.320,.056),(900,.004,.364,.055),(1000,.007,.318,.060),(1500,.006,.398,.062),(2000,.008,.407,.069),(2500,.008,.472,.070),
 (3000,.003,.697,.062),(3500,.005,.647,.070),(4000,.002,.970,.059),(4500,.002,1.045,.060)]
def _clmx_coef(R):
    import math
    if R <= 1: return _CLMX[0][1:], R < 1
    if R >= 4500: return _CLMX[-1][1:], R > 4500
    for (r0,*c0),(r1,*c1) in zip(_CLMX,_CLMX[1:]):
        if r0 <= R <= r1:
            t = (math.log(R)-math.log(r0))/(math.log(r1)-math.log(r0)); return tuple(a+(b-a)*t for a,b in zip(c0,c1)), False
def sidm(r=None, v_kms=30.0, D=None, units='au'):
    """transport sigma/m in cm^2/g for the field's dark hydrogen at halo velocity v (paper's convention)."""
    import math
    D = D or dilations(r)
    me, mp, alpha = 0.51099895e-3, 0.93827209, 1/137.035999   # GeV
    meD, mpD, aD = D['d_e']*me, D['d_p']*mp, D['d_a']*alpha
    R = mpD/meD; mu = meD*mpD/(meD+mpD); eps0 = aD**2*mu
    mH = mpD + meD - 0.5*eps0
    c, out = _clmx_coef(R)
    v = v_kms/299792.458
    E = (R + 2 + 1/R - aD**2/2)*(v/aD)**2
    s_au = 1/(c[0] + c[1]*E + c[2]*E**2)            # in a0_D^2
    hbarc_cm = 1.973269804e-14                       # GeV*cm
    GeV_g = 1.78266192e-24
    if units == 'au':
        a0_cm = hbarc_cm/(aD*mu); return dict(sig_m=s_au*a0_cm**2/(mH*GeV_g), R=R, E=E, out_of_range=out, mH_GeV=mH)
    # cgs route: sigma in GeV^-2 then convert
    s_gev = s_au/(aD*mu)**2
    return dict(sig_m=s_gev*hbarc_cm**2/(mH*GeV_g), R=R, E=E, out_of_range=out, mH_GeV=mH)
def sidm_control():
    import math
    D1 = dict(d_e=1.0, d_a=1.0, d_p=1.0)
    s = sidm(v_kms=1000, D=D1); me, mp, a = 0.51099895e-3, 0.93827209, 1/137.035999
    mu = me*mp/(me+mp); eps0 = a**2*mu; mH = mp+me-0.5*eps0
    Edirect = mH*(1000/299792.458)**2/eps0
    ok_a = abs(s['E']/Edirect-1) < 0.01
    ok_b = abs(sidm(v_kms=30, D=D1)['sig_m']/sidm(v_kms=30, D=D1, units='cgs')['sig_m']-1) < 1e-6
    c,_ = _clmx_coef(1.0); ok_c = abs(1/c[0] - 1/0.011) < 1e-9
    return dict(a=ok_a, b=ok_b, c=ok_c, E_ratio=s['E']/Edirect, all=ok_a and ok_b and ok_c)


# ---- C180 D1: leftover dark ions (Kaplan, Krnjaic, Rehermann, Wells 0909.0753 Eq.5 with C=1 -> lower bound on X_e) ----
from functools import lru_cache as _lru
@_lru(maxsize=4096)
def residual_ionization(d_e, d_a, d_p, xi, omega=0.120, C=1.0, gs=3.36):
    import math; from scipy.integrate import solve_ivp; import numpy as np
    xi = max(float(xi), 1e-6)   # C189: a (near-)cold dark sector - guard xi = 0
    aD=d_a/137.035999; meD=d_e*0.51099895e-3; mpD=d_p*0.93827209
    mu=meD*mpD/(meD+mpD); B=0.5*aD**2*mu; mH=mpD+meD-B; T0=2.348e-13; rho=8.096e-47; Mpl=1.2209e19
    def parts(x):
        Td=B/x; Tv=Td/xi; return Td, 1.66*math.sqrt(gs)*Tv**2/Mpl, omega*rho/mH*(Tv/T0)**3
    def rhs(x, L):
        X=math.exp(L[0]); Td,H,n=parts(x)
        sv=0.448*64*math.pi/math.sqrt(27*math.pi)*aD**2/mu**2*math.sqrt(x)*math.log(x)
        lb=math.log(sv)+1.5*math.log(B*meD/(2*math.pi*x))-x; beta=math.exp(lb) if lb>-700 else 0.0
        return [C/(H*x)*((1-X)**2*beta - X**2*n*sv)/X]
    def saha(x):   # C189: in logs (the plain form hit 0/0 and x/0 at large x)
        Td,H,n=parts(x); lK=1.5*math.log(mu*Td/(2*math.pi))-x-math.log(n)
        if lK > 18: return 1-math.exp(-lK)
        if lK < -60: return math.exp(lK/2)
        K=math.exp(lK); return (-K+math.sqrt(K*K+4*K))/2
    _xs=np.arange(2,300,0.05); _Td=B/_xs; _Tv=_Td/xi; _n=omega*rho/mH*(_Tv/T0)**3   # C240 speed: the same first-grid-point search, vectorised (was up to 6000 scalar saha calls)
    _lK=1.5*np.log(mu*_Td/(2*math.pi))-_xs-np.log(_n); _K=np.exp(np.clip(_lK,-700,700))
    _s=np.where(_lK>18, 1-np.exp(-np.clip(_lK,0,700)), np.where(_lK<-60, np.exp(np.clip(_lK,-1400,0)/2), (-_K+np.sqrt(_K*_K+4*_K))/2))
    _i=np.nonzero(_s<0.99)[0]; x0=float(_xs[_i[0]]) if len(_i) else 2.0
    s=solve_ivp(lambda u,L: [math.exp(u)*rhs(math.exp(u),L)[0]],(math.log(x0),math.log(5e4)),[math.log(saha(x0))],method='LSODA',rtol=1e-7,atol=1e-10)   # C242: integrate in ln x (x1.3, max rel err 4e-6)   # C229 speed: LSODA x18 vs Radau, max rel err 7e-6 on 5 test points
    return min(1.0, math.exp(s.y[0][-1]))
def coulomb_sigma_m(d_a, d_p, v_kms, lnL=30.0):   # lnL may be a number (C182 D1 passes the screened log)
    import math; aD=d_a/137.035999; mpD=d_p*0.93827209; b=v_kms/299792.458
    return 4*math.pi*aD**2/((mpD/2)**2*b**4)*lnL*0.3894e-27/(mpD*1.78266192e-24)
def ionization_control():
    X=residual_ionization(1.0,1.0,1.0,1.0,omega=0.0224)   # our hydrogen with C=1 must sit below the real 2e-4 (C<1 raises it)
    return dict(X_ours=X, ok=1e-6 < X < 2.5e-4)

# ---- C181 speed: X_e(r) table on the mirror line (all dark constants are functions of r), stored on disk ----
_XTAB = None
def _dN_allow():   # C204 (referee R1): the extra-radiation allowance comes from the registry N_eff at 2 sigma, not a hard-coded 0.3
    import json, os
    R = __import__('regcache').load(); return R['N_eff'][0] + 2*R['N_eff'][1] - 3.044   # C230 cached registry
def _xtab():
    global _XTAB
    if _XTAB is not None: return _XTAB
    import hashlib, inspect, os, pickle, numpy as np
    src = inspect.getsource(residual_ionization) + inspect.getsource(_dilations) + inspect.getsource(dark_radiation) + inspect.getsource(branching_max) + inspect.getsource(_xtab) + repr(round(_dN_allow(), 6))   # C204: the allowance is in the key
    key = hashlib.sha256(src.encode()).hexdigest()[:16]; fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', f'.xe_table_{key}.pkl')
    try: _XTAB = pickle.load(open(fn, 'rb')); return _XTAB
    except Exception: pass
    lr = np.linspace(0, 9, 361); X = []
    for l in lr:
        r = 10**l; D = dilations(r); xi = dark_radiation(r, branching_max(r, _dN_allow()))['xi_today']
        X.append(residual_ionization(D['d_e'], D['d_a'], D['d_p'], float('%.3g' % xi)))
    _XTAB = (lr, np.log(np.array(X)))
    try: os.makedirs(os.path.dirname(fn), exist_ok=True); pickle.dump(_XTAB, open(fn + '.tmp', 'wb')); os.replace(fn + '.tmp', fn)
    except Exception: pass
    return _XTAB
def ionization_at(r, d_e, d_a, d_p, xi=None):
    """X_e for the field: table lookup when the dark constants are the mirror line's, a direct solve otherwise."""
    import math, numpy as np
    D = dilations(r)
    if xi is not None:   # C204: the field's own dark temperature (from the fitted split)
        xi = max(float(xi), 1e-6)
        if 1 <= r <= 1e9 and 1e-4 <= xi <= 1.0 and all(abs(a/b - 1) < 1e-6 for a, b in ((d_e, D['d_e']), (d_a, D['d_a']), (d_p, D['d_p']))):
            return _x2_at(r, xi)   # C243 speed: on the mirror line, a stored (r, xi) table (bilinear in logs; checked against direct solves)
        return residual_ionization(d_e, d_a, d_p, float('%.3g' % xi))
    if 1 <= r <= 1e9 and all(abs(a/b - 1) < 1e-6 for a, b in ((d_e, D['d_e']), (d_a, D['d_a']), (d_p, D['d_p']))):
        lr, lX = _xtab(); return float(math.exp(np.interp(math.log10(r), lr, lX)))
    xi = dark_radiation(r, branching_max(r, _dN_allow()))['xi_today']; return residual_ionization(d_e, d_a, d_p, float('%.3g' % xi))   # C189: 3 significant figures (round(.,3) zeroed small xi)
_X2 = None
def _xtab2():   # C243: X_e on the mirror line over (log10 r, log10 xi), stored on disk; keyed on the solver source like _xtab
    global _X2
    if _X2 is not None: return _X2
    import hashlib, inspect, os, pickle, numpy as np
    src = inspect.getsource(residual_ionization) + inspect.getsource(_dilations) + inspect.getsource(_xtab2) + 'grid v1'
    key = hashlib.sha256(src.encode()).hexdigest()[:16]; fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', f'.xe2_table_{key}.pkl')
    try: _X2 = pickle.load(open(fn, 'rb')); return _X2
    except Exception: pass
    lr = np.linspace(0, 9, 181); lxi = np.linspace(-4, 0, 33); T = np.zeros((len(lr), len(lxi)))
    for i, a in enumerate(lr):
        D = dilations(10**a)
        for j, b in enumerate(lxi): T[i, j] = np.log(residual_ionization.__wrapped__(D['d_e'], D['d_a'], D['d_p'], 10**b))
    _X2 = (lr, lxi, T)
    try: os.makedirs(os.path.dirname(fn), exist_ok=True); pickle.dump(_X2, open(fn + '.tmp', 'wb')); os.replace(fn + '.tmp', fn)
    except Exception: pass
    return _X2
def _x2_at(r, xi):
    import math, numpy as np
    lr, lxi, T = _xtab2(); x, y = math.log10(r), math.log10(xi)
    i = min(max(int((x - lr[0])/(lr[1] - lr[0])), 0), len(lr) - 2); j = min(max(int((y - lxi[0])/(lxi[1] - lxi[0])), 0), len(lxi) - 2)
    tx = (x - lr[i])/(lr[i+1] - lr[i]); ty = (y - lxi[j])/(lxi[j+1] - lxi[j])
    v = (1 - tx)*(1 - ty)*T[i, j] + tx*(1 - ty)*T[i+1, j] + (1 - tx)*ty*T[i, j+1] + tx*ty*T[i+1, j+1]
    return min(1.0, float(math.exp(v)))
def ionization_table2_control():   # C243: the (r, xi) table vs direct solves at off-grid points
    import random; rnd = random.Random(243); errs = []
    for _ in range(12):
        r = 10**rnd.uniform(0.5, 8.5); xi = 10**rnd.uniform(-3.5, -0.05); D = dilations(r)
        a = _x2_at(r, xi); b = residual_ionization.__wrapped__(D['d_e'], D['d_a'], D['d_p'], xi); errs.append(abs(a/b - 1))
    return dict(max_rel_err=max(errs), ok=max(errs) < 0.03)
def ionization_table_control():   # table vs direct solve at off-grid points
    import numpy as np
    errs = []
    for r in (3.7e2, 4.6e4, 6.68e5, 4.89e7):
        D = dilations(r); xi = dark_radiation(r, branching_max(r, _dN_allow()))['xi_today']
        a = ionization_at(r, D['d_e'], D['d_a'], D['d_p']); b = residual_ionization.__wrapped__(D['d_e'], D['d_a'], D['d_p'], float('%.3g' % xi)); errs.append(abs(a/b - 1))
    return dict(max_rel_err=max(errs), ok=max(errs) < 0.02)

def plasma_wall_control():   # C182: the rule reproduces 2411.11958 at 1 TeV
    import math; a = 6.2e-29*1000**2; ref = (2.8e-14*1000)**2/(4*math.pi); return dict(ok=abs(a/ref-1) < 0.01, ratio=a/ref)

# ---- C199 (referee R3): ion-ion scattering through a massive dark photon - Tulin-Yu-Zurek classical (repulsive) / Born forms, not a Coulomb log ----
def yukawa_sigma_m(d_a, d_p, v_kms, m_g_eV):
    import math
    aD = d_a/137.035999; mX = d_p*0.93827209; v = v_kms/299792.458; mg = m_g_eV*1e-9
    if mg <= 0: return coulomb_sigma_m(d_a, d_p, v_kms)
    if mX*v >= mg:   # classical regime (TYZ 1302.3898, repulsive)
        b = 2*aD*mg/(mX*v*v)
        s = (2*math.pi/mg**2)*b*b*math.log(1 + b**-2) if b < 1 else (math.pi/mg**2)*(math.log(2*b) - math.log(max(math.log(2*b), 1e-9)))**2
    else:            # Born
        R = mX*v/mg; s = 8*math.pi*aD**2/(mX**2*v**4)*(math.log(1 + R*R) - R*R/(1 + R*R))
    return s*0.3894e-27/(mX*1.78266192e-24)
def yukawa_control():   # tiny m_g reproduces the Coulomb form with ln(Lambda) of the same order
    a = yukawa_sigma_m(1.07, 58.3, 30, 1e-15); b = coulomb_sigma_m(1.07, 58.3, 30); return dict(ratio=a/b, ok=0.3 < a/b < 3)
