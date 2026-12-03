"""Agent S3: an S3/D6-breaking source for the three Higgs copies H_i = a_{i3} of the dP3 18-field quiver (dpsuper.py), and its effect on m2/m3.
Repo /home/claude/wheels_repo/cubemind_jobs/wheels is imported READ-ONLY (dpsuper, fermion); agentQ/lambda2.py and agentF/r_fi.py likewise.

Source examined: one exceptional curve of dP3 resolves = the SM-singlet bifundamental phi = a_{k4} (node k -> node 4) gets a VEV (agent F's tachyonic
bifundamental, r = <phi>/M_s).  a_{k4} is the ONLY colour- and SU(2)-neutral field (b: colour triplets, c: triplets, a_{i3}: the Higgs doublets), so the
resolution necessarily picks one node k of {0,1,2}: S3 -> S2.

(a) Anomalous-U(1) D-term soft masses (Arkani-Hamed-Dine-Martin hep-ph/9803432: dm_i^2 = g^2 q_i <D>) with a DYNAMICAL FI term
    (LVS, 1312.0014 eqs 4.6, 4.9, 4.11, 4.15: xi = 4 q tau_vs/Vol, V_F(C) = c2 m0^2|C|^2 + c4 lam |C|^4 - d4 tau_vs^2/Vol^3):
       V(x, s) = sum_n g_n^2/2 D_n^2 + c2 x + lamC x^2 + lamXi (s - s0)^2,  D_n = q_n,phi (x - s) + sum_i q_n,Hi n_i,  x = |phi|^2, xi_n = s q_n,phi.
    Stationarity in s gives the exact envelope result  g^2 d = dV_xi/ds  (d = x - s), hence
       dm^2_{H_i} = sum_n g_n^2 q_n,Hi D_n = delta_ik g_k^2 d       (H_k = a_{k3} shares node k with phi; no other copy is charged under U(1)_k or U(1)_4).
    1312.0014 (4.15): lamXi = -d4/(16 Vol) < 0 (tau_vs = Vol xi/4), s0 = 0  ->  d < 0 :  H_k is pushed DOWN by |dm^2| = |c2| m0^2 (g_k^2/G) d4'/(lamC+lamXi).
    Stiff xi (FI fixed by another sector) with a tachyon-driven phi (lamC = 0): g^2 d = -c2 m0^2 > 0 : H_k pushed UP.   The sign is NOT fixed by the quiver.
(b) Hypercharge Y = sum_n c_n Q_n (c3 = 0, c5 = -1/6 fixes Q_L = 1/6):  Y(H_i) = c_i,  Y(b_i) = c5 - c_i,  Y(a_i4) = c_i - c4,  Y(c_4k) = c4 - c5.
    Q H b is gauge invariant for any c_i; H_i is H_u iff c_i = +1/2 (b_i = u^c), H_d iff c_i = -1/2 (b_i = d^c).  phi = a_{k4} must be neutral: c4 = c_k.
    D6/S3-compatible (c0 = c1 = c2): every H_i has the same hypercharge -> only one quark sector gets masses.  Two sectors need c_i != c_j.
(c) Vacuum: doublet potential with SU(2), U(1)_Y D-terms, lambda1, lambda2 >= 0 (agent Q) and the soft masses of (a); global minimum by multistart,
    charge preservation = one massless gauge boson of SU(2)xU(1)_Y.
(d) m2/m3 with fermion.dp1 (read-only).  Mapping (assumption, stated): the dp1 distinguished index (Y, the copy that touches only the unsuppressed rows) is the
    copy on the resolved node k; X, Z are the two unresolved copies.  Any vacuum with Y = 0 gives m2/m3 = r exactly (agent H).
Usage: python3 s3break.py          (report)      python3 s3break.py test   (self-tests)"""
import sys, math, itertools, numpy as np
from scipy.optimize import minimize
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'
for p in (WH, '/tmp/claude-0/agentQ', '/tmp/claude-0/agentF'):
    if p not in sys.path: sys.path.insert(0, p)
import dpsuper as DS
import fermion as F
import lambda2 as L2
from r_fi import string_scale, m32_lvs

VOL, GS, W0, M32 = 6.74e4, 0.1065, 3.79, 8.9e12            # agent F inputs
HS = dict(c_t=3.26e-3, s_b=0.021, mu_tau=0.059)              # 2510.01312, SM at 1e16 GeV (task values)
FIDX = {f[:3]: n for n, f in enumerate(L2.FIELDS)}
Q = L2.u1_charges()                                          # 6 nodes x 18 fields, +1 tail / -1 head

# ------------------------------------------------------------------ (a) ADM D-term with dynamical FI
def adm(k, g=(0.7,)*6, c2=-1.0, lamC=1/VOL, lamXi=-1/(16*VOL), s0=0.0, nH=(0.0, 0.0, 0.0)):
    """minimise V(x, s) at fixed Higgs norms nH (exactly quadratic -> linear solve). Units m0^2 = 1. Returns x, s, D vector, Vmin."""
    g2 = np.array(g)**2; qp = Q[:, FIDX[('a', k, 4)]]; qH = np.array([Q[:, FIDX[('a', i, 3)]] for i in range(3)])  # 3 x 6
    h = qH.T @ np.array(nH)                                  # Higgs contribution to D_n
    # V = 1/2 sum g2 (qp (x - s) + h)^2 + c2 x + lamC x^2 + lamXi (s - s0)^2 ; variables u = (x, s)
    G = g2 @ (qp*qp); B = g2 @ (qp*h)
    A = np.array([[G + 2*lamC, -G], [-G, G + 2*lamXi]]); rhs = np.array([-c2 - B, B + 2*lamXi*s0])
    if np.linalg.eigvalsh(A).min() <= 0: raise ValueError('unbounded: net quartic <= 0')
    x, s = np.linalg.solve(A, rhs)
    D = qp*(x - s) + h; V = 0.5*g2 @ (D*D) + c2*x + lamC*x*x + lamXi*(s - s0)**2
    return dict(x=x, s=s, D=D, V=V, G=G)
def adm_shifts(k, **kw):
    """dm^2_{H_i} = sum_n g_n^2 q_n,Hi D_n at the phi/xi minimum (envelope theorem), plus a finite-difference check of dVmin/dn_i."""
    g2 = np.array(kw.get('g', (0.7,)*6))**2; r0 = adm(k, **kw)
    an = np.array([g2 @ (Q[:, FIDX[('a', i, 3)]]*r0['D']) for i in range(3)])
    eps = 1e-4; kw2 = {a: b for a, b in kw.items() if a != 'nH'}   # central difference (V is exactly quadratic in n -> exact up to rounding)
    fd = np.array([(adm(k, nH=tuple(eps*(np.arange(3) == i)), **kw2)['V'] - adm(k, nH=tuple(-eps*(np.arange(3) == i)), **kw2)['V'])/(2*eps) for i in range(3)])
    return an, fd, r0

# ------------------------------------------------------------------ heavy b_k: phi = a_{k4} pairs b_{k alpha} with c_{4k'}
def heavy_pairing():
    """over all toric W: rank of the b_k - c_4 mass block from <a_k4>, and the singular values of H_k's Yukawa to the LIGHT b_k left over."""
    out = {}
    for s in DS.solutions():
        for k in range(3):
            a1, k1, a2, k2 = s[(k, 4)]; M = np.zeros((2, 3)); M[a1, k1] += 1; M[a2, k2] -= 1
            U, sv, _ = np.linalg.svd(M); rk = int((sv > 1e-9).sum()); light = U[:, rk:]
            Yk = DS.yukawa(s, np.eye(3)[k])[:, 2*k:2*k + 2]
            svl = np.sort(np.linalg.svd(Yk @ light, compute_uv=False)) if light.shape[1] else np.zeros(1)
            key = (rk, 'H_k light-Yukawa rank %d' % int((svl > 1e-9).sum()))
            out[key] = out.get(key, 0) + 1
    return out

# ------------------------------------------------------------------ (b) hypercharge assignments
def nodeY(c): return {'H': [c[i] - c[3] for i in range(3)], 'b': [c[5] - c[i] for i in range(3)], 'a4': [c[i] - c[4] for i in range(3)], 'c4': c[4] - c[5], 'QL': c[3] - c[5]}
def hypercharges(k):
    """c_i in {+-1/2} (H_i = H_u/H_d), c3 = 0, c5 = -1/6, c4 = c_k (phi = a_k4 neutral)."""
    an = L2.nonabelian_anomalies(Q); rows = []
    for ci in itertools.product((0.5, -0.5), repeat=3):
        c = [ci[0], ci[1], ci[2], 0.0, ci[k], -1/6.]; y = nodeY(c)
        up = [i for i in range(3) if ci[i] > 0]; dn = [i for i in range(3) if ci[i] < 0]
        rows.append(dict(c=ci, S3=len(set(ci)) == 1, up=up, down=dn, Y_a4=y['a4'], Y_c4=y['c4'],
                         anom_SU2=float(np.dot(c, an[3])), anom_SU3=float(np.dot(c, an[5]))))
    return rows

# ------------------------------------------------------------------ (c) vacuum of the 3-doublet potential
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def Vdoublet(H, m2, y, g2=0.65, gp=0.36, l1=0.05, l2=0.07):
    n = np.einsum('ia,ia->i', H.conj(), H).real; S = n.sum()
    V = m2 @ n + l1*S*S + l2*(n*n).sum() + gp**2/2*(np.dot(y, n))**2
    V += g2**2/8*sum((np.einsum('ia,ab,ib->', H.conj(), s, H).real)**2 for s in SIG)
    return V
def gauge_zero_modes(H, y, g2=0.65, gp=0.36):
    T = [g2*s/2 for s in SIG]; M = np.zeros((4, 4))
    for i in range(3):
        Ti = T + [gp*y[i]*np.eye(2)]; v = [t @ H[i] for t in Ti]
        for A in range(4):
            for B in range(4): M[A, B] += 2*np.real(v[A].conj() @ v[B])
    ev = np.linalg.eigvalsh(M); return int((ev < 1e-7*max(ev.max(), 1e-30)).sum())
def vacuum(m2, y, nstart=80, seed=5, **kw):
    rng = np.random.default_rng(seed); best = None; m2 = np.array(m2, float)
    f = lambda x: Vdoublet((x[:6] + 1j*x[6:]).reshape(3, 2), m2, y, **kw)
    for _ in range(nstart):
        r = minimize(f, rng.normal(size=12), method='BFGS', options=dict(gtol=1e-11))
        if best is None or r.fun < best.fun: best = r
    H = (best.x[:6] + 1j*best.x[6:]).reshape(3, 2); n = np.einsum('ia,ia->i', H.conj(), H).real
    z = gauge_zero_modes(H, y, **{a: b for a, b in kw.items() if a in ('g2', 'gp')})
    sectors = {}
    for i in range(3): sectors.setdefault(y[i], []).append(i)
    axes = {yy: [i for i in idx if n[i] > 1e-6*n.max()] for yy, idx in sectors.items()}
    return dict(n=n/n.sum(), V=best.fun, charge_preserving=(z == 1), zero_modes=z, axes=axes)

# ------------------------------------------------------------------ (d) m2/m3 with fermion.dp1
def r_values():
    Ms = string_scale(VOL, GS); return {'Vol^-1/2': VOL**-0.5, 'm32/(sqrt2 Ms) [agent F]': M32/(math.sqrt(2)*Ms)}
DP1AX = {'Y': np.array([0, 1, 0], complex), 'X': np.array([1, 0, 0], complex), 'Z': np.array([0, 0, 1], complex)}
def m2m3(axis, r):
    s = np.sort(np.linalg.svd(F.dp1(DP1AX[axis], r), compute_uv=False)); return s[1]/s[2]
def pull(o, key): return math.log10(max(o, 1e-12)/HS[key])/0.15

def scenario(k, ci, sign, kappa=10.0):
    """ci: hypercharges of H_0..H_2.  Soft masses m^2 = m_H^2(S3) + sign*kappa*delta_ik; EW tuning (one light doublet per sector, as needed for EWSB
    without a mu/B_mu term - H_i H_j is not gauge invariant) sets the LIGHTEST copy of each sector to -1 (|m_EW^2| units); the rest of that sector keeps
    its splitting (+kappa above).  A degenerate pair stays degenerate."""
    base = np.zeros(3); base[k] = sign*kappa; m2 = np.empty(3)
    for yy in set(ci):
        idx = [i for i in range(3) if ci[i] == yy]; lo = min(base[i] for i in idx)
        for i in idx: m2[i] = -1 + (base[i] - lo)
    return vacuum(m2, np.array(ci))

def tests():
    # T1 envelope theorem: analytic dm^2 = g^2 q D equals finite difference of Vmin, both branches; only H_k shifted
    for k in range(3):
        for kw in (dict(), dict(lamC=0.0, lamXi=1e6, s0=50.0)):
            an, fd, r0 = adm_shifts(k, **kw)
            assert np.allclose(an, fd, rtol=1e-4, atol=1e-9), (an, fd)
            assert all(abs(an[i]) < 1e-12 for i in range(3) if i != k)
    an, _, _ = adm_shifts(0); assert an[0] < 0                       # 1312.0014 sign: H_k pushed down
    an, _, _ = adm_shifts(0, lamC=0.0, lamXi=1e6, s0=50.0); assert an[0] > 0   # stiff xi, tachyon-driven: pushed up
    # T2 analytic d for 1312.0014 branch, large-G limit: g^2 d = 2 lamXi s
    r0 = adm(1); assert abs(r0['G']*(r0['x'] - r0['s']) - 2*(-1/(16*VOL))*r0['s']) < 1e-9*abs(r0['s'])
    # T3 control: degenerate same-hypercharge pair -> charge breaking (agent Q); lifted pair partner -> single axis, charge preserving
    v = vacuum([-1, -1, 9], [0.5, 0.5, 0.5]); assert not v['charge_preserving']
    v = vacuum([-1, 9, 9], [0.5, 0.5, 0.5]); assert v['charge_preserving'] and v['n'][0] > 0.999
    # T4 dp1: X/Z axis gives r, Y axis gives 1
    assert abs(m2m3('X', 3.852e-3) - 3.852e-3) < 1e-12 and abs(m2m3('Y', 3.852e-3) - 1) < 1e-12
    # T5 r_F
    assert abs(r_values()['m32/(sqrt2 Ms) [agent F]'] - 8.9e12/(math.sqrt(2)*1.512e15)) < 2e-5
    return 'PASS'

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test': print(tests()); sys.exit()
    print('self-tests:', tests())
    print('\n(a) ADM D-term from the resolved curve phi = a_k4 (k = 0), units m0^2 = 1, c2 = -1, g_n = 0.7:')
    for name, kw in [('1312.0014 branch: lamC = c4/Vol, lamXi = -d4/(16Vol), d4 = 1', dict()),
                     ('                  d4 = 8 (tau_vs term ~ field quartic)', dict(lamXi=-8/(16*VOL))),
                     ('stiff-xi branch:  lamC = 0, xi pinned, phi tachyon-driven', dict(lamC=0.0, lamXi=1e6, s0=50.0))]:
        an, fd, r0 = adm_shifts(0, **kw)
        print('   %-58s dm^2(H_0,H_1,H_2) = %s  (FD check %s)' % (name, np.round(an, 4), np.round(fd, 4)))
    print('   -> only H_k moves; |dm^2| = O(|c2| m0^2) >> m_W^2; sign = sign(dV_xi/dxi): NEGATIVE with 1312.0014 (4.15) [d4 > 0], POSITIVE if xi is stiff.')
    hp = heavy_pairing(); tot = sum(hp.values())
    print('\n    <a_k4> also gives b_k-c_4 vector-like masses (W: b_k a_k4 c_4k\'). over all W x k (%d):' % tot)
    for kk, v in sorted(hp.items()): print('      b_k-c4 mass rank %d, %s : %d (%.0f%%)' % (kk[0], kk[1], v, 100*v/tot))
    print('    -> a VEV on H_k itself gives at most ONE light mass in its sector (m2/m3 = 0) and none in %.0f%% of cases.' % (100*sum(v for kk, v in hp.items() if kk[1].endswith('0'))/tot))
    print('\n(b) hypercharge (c3=0, c5=-1/6, c4=c_k so phi neutral), k = 0:')
    for row in hypercharges(0):
        print('   c=%s S3-compatible=%-5s up=%s down=%s  Y(a_i4)=%s  quiver-only anomalies SU2^2-Y %+.2f SU3^2-Y %+.2f' %
              (row['c'], row['S3'], row['up'], row['down'], row['Y_a4'], row['anom_SU2'], row['anom_SU3']))
    print('   -> S3/D6-compatible assignments (c0=c1=c2) leave one sector without a Higgs; two sectors need c_i != c_j.')
    print('      (quiver is SU(3)^3-anomalous anyway -> D7 flavour triplets needed; Y anomaly cancellation + masslessness is a global, CONDITIONAL question)')
    print('\n(c) vacuum (lightest copy per sector tuned to m^2 = -1, rest of sector +|dm_k^2| = 10 |m_EW^2| above (true ratio ~ m_soft^2/m_EW^2 >> 1); g2 .65, g\' .36, l1 .05, l2 .07):')
    rv = r_values()
    for (ci, lab) in [((0.5, 0.5, 0.5), 'S3 hypercharge (all H_u)'), ((-0.5, 0.5, -0.5), 'k=0 in down pair {0,2}, up {1}'),
                      ((0.5, 0.5, -0.5), 'k=0 in up pair {0,1}, down {2}'), ((0.5, -0.5, -0.5), 'k=0 alone up, down pair {1,2}')]:
        for sign in (-1, +1):
            v = scenario(0, ci, sign)
            sect = {('u' if yy > 0 else 'd'): ax for yy, ax in v['axes'].items()}
            # dp1 m2/m3 per sector (mapping: H_k -> Y, others -> X/Z); e follows d
            res = {}
            for sec in ('u', 'd'):
                ax = sect.get(sec, [])
                if not ax: res[sec] = 'massless'
                elif len(ax) > 1: res[sec] = 'multi-axis'
                else: res[sec] = m2m3('Y' if ax[0] == 0 else 'X', rv['Vol^-1/2'])
            print('   %-32s dm^2_k sign %+d: |H|^2 frac %s charge-preserving %-5s sectors %s  m2/m3 dp1(r=Vol^-1/2): u %s d,e %s' %
                  (lab, sign, np.round(v['n'], 3), v['charge_preserving'], sect, res['u'] if isinstance(res['u'], str) else '%.3g' % res['u'],
                   res['d'] if isinstance(res['d'], str) else '%.3g' % res['d']))
    print('\n(d) best branch (c_i != c_j on unresolved nodes, H_k lifted): every sector single-axis off Y -> m2/m3 = r universal')
    for nm, r in rv.items():
        print('   r = %.4g (%s):  c/t pull %+.1f   s/b pull %+.1f   mu/tau pull %+.1f   (log pull / 0.15 dex vs 1e16 GeV)' %
              (r, nm, pull(r, 'c_t'), pull(r, 's_b'), pull(r, 'mu_tau')))
    print('   1312.0014 sign (H_k pushed down): the sector containing H_k sits on H_k -> dp1 Y axis m2/m3 = 1 (pulls c/t %+.1f, s/b %+.1f, mu/tau %+.1f);'
          % (pull(1, 'c_t'), pull(1, 's_b'), pull(1, 'mu_tau')))
    print('   in the dpsuper tree Yukawa H_k gives m2/m3 = 0 or a massless sector.')
