"""Agent H: can the Higgs VEV direction (X,Y,Z) in the dP texture dp1(v, r, delta) be derived?
Symmetry analysis (see report):
  dP0 = C^3/Z3: SU(3) flavour on (X,Y,Z) -> soft mass ~ 1, no direction.
  dP3 (toric hexagon, D6 automorphism) acting on the three Higgs copies: monomial group  U(1)^2 x| S3
    -> invariant soft-mass matrix m^2 * 1 (degenerate);  invariant quartic  l1 (sum|H_i|^2)^2 + l2 sum|H_i|^4
    -> l2 > 0: democratic |X|=|Y|=|Z|  (vertex A);  l2 < 0: single axis, e.g. (1,0,0) (vertex B).  Sign of l2 not computed -> branch CONDITIONAL.
  dP1 residual (one blow-up, U(2)xU(1) on (X,Z)|Y): m^2 = diag(a,b,a): b>a -> Y=0 plane (any angle) ; b<a -> pure Y (degenerate, no hierarchy).
Exact: in dp1, for Y=0 (incl. single-axis X or Z) the singular values are |v|(1, r, 0): m2/m3 = r independent of the angle in the X-Z plane.
Usage: python higgs_dir.py   (imports fermion.py read-only)"""
import sys, math, numpy as np
sys.path.insert(0, '/home/claude/wheels_repo/cubemind_jobs/wheels')
import fermion as F

VOL = 6.74e4
HS = dict(c_t=3.3e-3, u_t=6.4e-6, s_b=0.021, d_b=1.1e-3, mu_tau=0.059, th12=0.22708, th23=0.04743, th13=4.19e-3, delta=1.139)  # 2510.01312 Table 2, SM 1e16 GeV
AX = dict(X=np.array([1, 0, 0], complex), Y=np.array([0, 1, 0], complex), Z=np.array([0, 0, 1], complex),
          dem=np.ones(3, complex)/math.sqrt(3), XZ45=np.array([1, 0, 1], complex)/math.sqrt(2))

def sv(M): return np.sort(np.linalg.svd(M, compute_uv=False))
def checks():
    rng = np.random.default_rng(3)
    for _ in range(5):   # Y=0 plane, random complex X,Z and r: sv ratio must be exactly r
        X, Z = rng.normal(size=2) + 1j*rng.normal(size=2); rr = rng.uniform(1e-3, 0.5)
        s = sv(F.dp1((X, 0, Z), rr)); assert abs(s[1]/s[2] - rr) < 1e-12 and s[0] < 1e-12
    for rr in (0.0, 3.85e-3, 0.1):  # democratic: (m2/m3) analytic
        s = sv(F.dp1(AX['dem'], rr)); P = (1 + 2*rr*rr)/3; T = (4 + 2*rr*rr)/3
        lam = (T - math.sqrt(T*T - 4*P))/2, (T + math.sqrt(T*T - 4*P))/2
        assert abs(s[1]/s[2] - math.sqrt(lam[0]/lam[1])) < 1e-12
    return 'PASS'

def scen(du, dd, de, ru, rd, re, delu=0.0, deld=0.0, dele=0.0, b_tau=None):
    """directions du, dd, de (unit), r per sector, optional delta per sector; norms fixed so y_b/y_tau = b_tau (default: anchor, free normalisation)."""
    bt = b_tau if b_tau else F.anchors()[0]['b_tau']
    Yu = F.dp1(du, ru, delu); Yd = F.dp1(dd, rd, deld)*bt; Ye = F.dp1(de, re, dele); Yn = F.dp1(de, re, dele)
    return F.observables(Yu, Yd, Ye, Yn @ Yn.T)

def show(name, o):
    P = F.pulls(o); chi = sum(p*p for p in P.values())
    print(f'\n== {name}   chi2(15, M_Z anchors) = {chi:.0f}')
    print('   pulls:', ' '.join(f'{k} {v:+.1f}' for k, v in P.items()))
    print('   obs  : c/t %.3g s/b %.3g mu/tau %.3g u/t %.2g | th12 %.3g th23 %.3g th13 %.3g' % (o['c_t'], o['s_b'], o['mu_tau'], o['u_t'], o['th12'], o['th23'], o['th13']))
    hp = {k: (math.log10(max(o[k], 1e-12)/HS[k])/0.15) for k in ('c_t', 's_b', 'mu_tau')}
    print('   high-scale (1e16 GeV, log pull /0.15dex):', ' '.join(f'{k} {v:+.1f}' for k, v in hp.items()))
    return chi

if __name__ == '__main__':
    print('controls:', F.control()['PASS'], checks())
    r0 = VOL**-0.5
    print(f'r = Vol^-1/2 = {r0:.3e};  y_c/y_t(1e16) = {HS["c_t"]:.2e}, y_s/y_b = {HS["s_b"]}, y_mu/y_tau = {HS["mu_tau"]}')
    show('A  democratic X=Y=Z (dP3 vertex, l2>0), r=Vol^-1/2, all sectors', scen(AX['dem'], AX['dem'], AX['dem'], r0, r0, r0))
    show('B1 single axis X, aligned u,d,e (dP3 vertex, l2<0), r=Vol^-1/2 universal', scen(AX['X'], AX['X'], AX['X'], r0, r0, r0))
    show('B2 single axis Y (the degenerate axis), r=Vol^-1/2', scen(AX['Y'], AX['Y'], AX['Y'], r0, r0, r0))
    show('B3 single axis, H_u on X, H_d/H_e on Z (misaligned), r=Vol^-1/2', scen(AX['X'], AX['Z'], AX['Z'], r0, r0, r0))
    show('C  Y=0 plane 45deg, aligned, r=Vol^-1/2', scen(AX['XZ45'], AX['XZ45'], AX['XZ45'], r0, r0, r0))
    # r free per sector (3 numbers set equal to 3 ratios: no prediction) at the derived single-axis direction
    a = F.anchors()[0]
    show('D  single axis X aligned, r_u,r_d,r_e = M_Z anchors (fitted, k=3 for 3 ratios)', scen(AX['X'], AX['X'], AX['X'], a['c_t'], a['s_b'], a['mu_tau']))
    # numerology probe (NOT derived): r_u=Vol^-1/2, r_d=Vol^-1/3, r_e=Vol^-1/4
    print('\nnumerology (no mechanism): Vol^-1/2 %.3g vs c/t %.3g | Vol^-1/3 %.3g vs s/b %.3g | Vol^-1/4 %.3g vs mu/tau %.3g'
          % (VOL**-0.5, HS['c_t'], VOL**(-1/3), HS['s_b'], VOL**-0.25, HS['mu_tau']))
    show('E  single axis X, r = Vol^-(1/2,1/3,1/4) (numerology, not derived)', scen(AX['X'], AX['X'], AX['X'], VOL**-0.5, VOL**(-1/3), VOL**-0.25))
