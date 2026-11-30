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
    d_p = max(LD/L0*0.938, 3*MQ['u']*r)/0.938 if r != 1 else 1.0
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
