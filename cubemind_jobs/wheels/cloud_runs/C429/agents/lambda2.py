"""Agent Q: sign of lambda2 in  V4 = l1 (sum|H_i|^2)^2 + l2 sum|H_i|^4  for the three Higgs copies of the dP3 18-field quiver (dpsuper.py, read-only).
Quiver (dpsuper): nodes 0,1,2,4 = U(1); 3 = U(2) (SU(2)_L); 5 = U(3) (colour).  a_ij: i->j (i=0,1,2; j=3,4), b_ia: 5->i, c_jk: j->5.
W = sum_terms s * b_{i a} a_{i j} c_{j k}  (12 cubic terms, every term = exactly one a, one b, one c).
Higgs (dpsuper docstring + yukawa()): H_i = a_{i3}  (doublet of U(2), charge +1 under U(1)_i only);  Q_L = c_{3k};  right quarks = b_{ia}.
Sources read: hep-ph/0309149 (Batra-Delgado-Kaplan-Tait, non-decoupling D-terms: quartic x (1 + M^2/2m^2)^-1),
              hep-ph/9803432 (Arkani-Hamed-Dine-Martin: heavy U(1)_X integrated out -> dK = -(g^2/M^2) q_i q_j |phi_i|^2|phi_j|^2, soft m_i^2 = -q_i <D>).
Usage: python3 lambda2.py"""
import sys, math, itertools, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, '/home/claude/wheels_repo/cubemind_jobs/wheels')
import dpsuper as DS
import fermion as F

RANK = {0: 1, 1: 1, 2: 1, 3: 2, 4: 1, 5: 3}
FIELDS = [('a', i, j, 0) for i in (0, 1, 2) for j in (3, 4)] + [('b', i, a, 0) for i in (0, 1, 2) for a in (0, 1)] + [('c', j, k, 0) for j in (3, 4) for k in (0, 1, 2)]
def ends(f):  # (tail, head) of the arrow
    t, x, y, _ = f
    return (x, y) if t == 'a' else ((5, x) if t == 'b' else (x, 5))

# ---------------------------------------------------------------- (a) F-terms
def fterm_check(S):
    """V_F = sum_X |dW/dX|^2 with random complex values for ALL a-fields (Higgs + a_i4 singlets) and b = c = 0, for every superpotential.
    Also: b = c = 0 solves dV/db = dV/dc = 0 identically (each term is linear in b and in c), so integrating b,c out at tree level adds nothing."""
    rng = np.random.default_rng(0); worst = 0.0
    for sol in S:
        a = {(i, j): rng.normal() + 1j*rng.normal() for i in (0, 1, 2) for j in (3, 4)}
        b = {(i, al): 0j for i in (0, 1, 2) for al in (0, 1)}; c = {(j, k): 0j for j in (3, 4) for k in (0, 1, 2)}
        terms = [(i, j, a1, k1, +1) for (i, j), (a1, k1, a2, k2) in sol.items()] + [(i, j, a2, k2, -1) for (i, j), (a1, k1, a2, k2) in sol.items()]
        dW = {}
        for (i, j, al, k, s) in terms:   # dW/da = s b c, dW/db = s a c, dW/dc = s b a
            dW[('a', i, j)] = dW.get(('a', i, j), 0) + s*b[i, al]*c[j, k]
            dW[('b', i, al)] = dW.get(('b', i, al), 0) + s*a[i, j]*c[j, k]
            dW[('c', j, k)] = dW.get(('c', j, k), 0) + s*b[i, al]*a[i, j]
        worst = max(worst, sum(abs(v)**2 for v in dW.values()))
    return worst

# ---------------------------------------------------------------- (b) D-terms
def u1_charges():
    """charge matrix q[node, field] for the trace U(1) of each node (field = tail-fundamental: +1 at tail, -1 at head)."""
    q = np.zeros((6, len(FIELDS)))
    for n, f in enumerate(FIELDS):
        t, h = ends(f); q[t, n] += 1; q[h, n] -= 1
    return q
def nonabelian_anomalies(q):
    """U(1)_node - SU(N)^2 anomaly for N = 2 (node 3) and 3 (node 5): sum over fields charged under that SU(N) of charge x (multiplicity of the other end)."""
    out = {}
    for G in (3, 5):
        row = np.zeros(6)
        for n, f in enumerate(FIELDS):
            t, h = ends(f)
            if G in (t, h):
                other = h if t == G else t; row += q[:, n]*RANK[other]
        out[G] = row
    return out

def VD_tree(H, g, Delta):
    """tree D-term potential for doublets H (3x2 complex), only H_i = a_i3 nonzero.
    U(1)_i (i=0,1,2), coupling g1, split into S3-singlet (Delta_s) and S3-doublet (Delta_d) combinations (massive -> suppression Delta, BDKT);
    U(1)_3 (trace of U(2)) coupling g3 (Delta_3); SU(2) coupling g2 (unbroken)."""
    n = np.einsum('ia,ia->i', H.conj(), H).real; S = n.sum()
    V = g['g1']**2/2*(Delta['s']*S*S/3 + Delta['d']*((n - S/3)**2).sum())
    V += g['g3']**2/2*Delta['3']*S*S
    rho = np.einsum('ia,ib->ab', H, H.conj())      # sum_i H_i H_i^dag
    sig = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    V += g['g2']**2/8*sum(np.trace(rho @ s).real**2 for s in sig)
    return V
def l1l2_aligned(g, Delta):
    """fit V on aligned (neutral) configs H_i = (0, v_i): V = l1 S^2 + l2 sum n_i^2."""
    rng = np.random.default_rng(1); A = []; y = []
    for _ in range(40):
        v = rng.normal(size=3) + 1j*rng.normal(size=3); H = np.stack([np.zeros(3), v], 1)
        n = abs(v)**2; A.append([n.sum()**2, (n*n).sum()]); y.append(VD_tree(H, g, Delta))
    sol, res, *_ = np.linalg.lstsq(np.array(A), np.array(y), rcond=None)
    return sol
def global_min(g, Delta, mu2=1.0, nstart=60):
    """minimise -mu2 S + V_D over ALL doublet configurations (charge-breaking allowed). Returns branch label + V."""
    rng = np.random.default_rng(2); best = None
    f = lambda x: -mu2*np.sum(x**2) + VD_tree((x[:6] + 1j*x[6:]).reshape(3, 2), g, Delta)
    for _ in range(nstart):
        r = minimize(f, rng.normal(size=12), method='BFGS', options=dict(gtol=1e-10))
        if best is None or r.fun < best.fun: best = r
    H = (best.x[:6] + 1j*best.x[6:]).reshape(3, 2); n = np.einsum('ia,ia->i', H.conj(), H).real
    rho = np.einsum('ia,ib->ab', H, H.conj()); ev = np.linalg.eigvalsh(rho)
    lab = ('flat (lambda2~0, direction undetermined at tree level)' if Delta['d'] < 1e-12 else 'single-axis' if np.sort(n)[1] < 1e-6*n.max() else ('democratic' if np.ptp(n) < 1e-4*n.max() else 'mixed'))
    lab += ', charge-BREAKING (rank-2 rho)' if ev[0] > 1e-6*ev[1] else ', charge-preserving'
    return lab, best.fun, n/n.sum()

# ---------------------------------------------------------------- one loop (top/stop Coleman-Weinberg)
def loop_K(sol):
    """Y(v) = sum_i v_i C_i, columns of C_i disjoint -> Y Y^dag = sum_i |v_i|^2 P_i exactly (phase independent).
    CW leading log: V1 = (3/16pi^2) log(m_st^2/m_t^2) Tr[(YY^dag)^2] = c sum_ij K_ij |v_i|^2|v_j|^2, K_ij = Tr(P_i P_j); c > 0."""
    P = []
    for i in range(3):
        v = np.zeros(3); v[i] = 1; Y = DS.yukawa(sol, v); P.append(Y @ Y.conj().T)
    T2 = [np.trace(p).real for p in P]
    K = np.array([[np.trace(P[i] @ P[j]).real for j in range(3)] for i in range(3)])
    return K, T2
def simplex_min(K):
    """minimise x^T K x on the simplex x_i = |v_i|^2/S >= 0, sum = 1 (the loop quartic at fixed S)."""
    best = None
    for supp in [s for r in (1, 2, 3) for s in itertools.combinations(range(3), r)]:
        Ks = K[np.ix_(supp, supp)]; one = np.ones(len(supp))
        try: x = np.linalg.solve(Ks, one); x = x/x.sum()
        except np.linalg.LinAlgError: continue
        if (x < -1e-12).any(): continue
        val = x @ Ks @ x
        if best is None or val < best[0] - 1e-12: best = (val, supp, x)
    return best

def sv_ratio(Y):
    s = np.sort(np.linalg.svd(Y, compute_uv=False)); return s[1]/s[2], s[0]/s[2]

if __name__ == '__main__':
    S = DS.solutions()
    print('dP3 18-field quiver: %d toric superpotentials (dpsuper.solutions)' % len(S))
    print('Higgs doublets: H_i = a_{i3} (i=0,1,2) -> U(2) node 3; charge +1 under U(1)_i only; Q_L = c_{3k}; right quarks b_{i alpha}.')
    # (a)
    w = fterm_check(S)
    print('\n(a) F-terms: max over all %d W of V_F(a random, b=c=0) = %.1e  -> F-term quartic in H (and a_i4) = 0 EXACTLY at tree level' % (len(S), w))
    print('    (every term is b*a*c: dW/da ~ bc, dW/db ~ ac, dW/dc ~ ab; b=c=0 solves their EOMs, so integrating them out gives no pure-Higgs operator;')
    print('     holomorphic H_i H_j is not gauge invariant (U(1)_3 charge -2) -> no mu-type or NMSSM-type F-term quartic either)')
    # (b)
    q = u1_charges(); an = nonabelian_anomalies(q)
    print('\n(b) D-terms.  U(1)_node - SU(N)^2 anomaly coefficients (nodes 0..5):')
    for G, row in an.items(): print('    SU(%d)^2 :' % RANK[G], row.astype(int))
    combos = {'Q0': [1, 0, 0, 0, 0, 0], 'Q0+Q1+Q2 (S3 singlet)': [1, 1, 1, 0, 0, 0], 'Q0-Q1 (S3 doublet)': [1, -1, 0, 0, 0, 0], 'Q1-Q2 (S3 doublet)': [0, 1, -1, 0, 0, 0]}
    for k, c in combos.items():
        print('    %-24s SU(2)^2 %+d  SU(3)^2 %+d  H-charges %s' % (k, an[3] @ c, an[5] @ c, (np.array(c) @ q)[[0, 2, 4]].astype(int)))
    print('    -> each U(1)_i alone is anomalous (Stueckelberg-massive); the S3-DOUBLET combos Q_i - Q_j are free of SU(2)^2, SU(3)^2 anomalies:')
    print('       massless iff the dual 2-cycles (E_i - E_j of dP3) are trivial in the compact CY (global question; not fixed by the local quiver).')
    print('    Analytic: sum_i (g1^2/2) D_i^2 with D_i = |H_i|^2 = (g1^2/6) Delta_s S^2 + (g1^2/2) Delta_d (sum n_i^2 - S^2/3)')
    print('       => lambda2(tree) = (g1^2/2) Delta_d >= 0 ;  lambda1(tree) = g2^2/8 [aligned] + g3^2/2 Delta_3 + g1^2 (Delta_s - Delta_d)/6')
    print('       Delta = (1 + M^2/(2 m^2))^-1 (BDKT hep-ph/0309149; m = soft mass of the field that makes the U(1) heavy, here the saxion of the Stueckelberg axion)')
    print('    General theorem: V_D = sum_X (g_X^2 Delta_X/2)(sum_i x_i^X n_i)^2 is a Gram (PSD) form; S3 symmetry -> eigenvalue on (1,-1,0) is lambda2 >= 0.')
    g = dict(g1=0.7, g2=0.65, g3=0.5); Ms, ms = 1e16, 1e3
    Dheavy = 1/(1 + Ms**2/(2*ms**2))
    for name, Dl in [('all U(1)_i massless (S3-doublet cycles trivial)', dict(s=Dheavy, d=1.0, **{'3': Dheavy})),
                     ('all U(1) Stueckelberg-heavy, M=1e16, m_soft=1 TeV', dict(s=Dheavy, d=Dheavy, **{'3': Dheavy})),
                     ('toy: Delta_d = 0.3', dict(s=Dheavy, d=0.3, **{'3': Dheavy}))]:
        l1, l2 = l1l2_aligned(g, Dl); lab, V, n = global_min(g, Dl)
        print('    [%s] g1=%.2f g2=%.2f g3=%.2f:  lambda1 = %.4g  lambda2 = %.4g  (analytic l2 %.4g)' % (name, g['g1'], g['g2'], g['g3'], l1, l2, g['g1']**2/2*Dl['d']))
        print('        global min over all doublet configs (incl. charge breaking): %s, |H_i|^2/S = %s' % (lab, np.round(n, 3)))
    # one loop
    print('\n(c) one-loop top/stop CW (leading log), V1 = c Tr[(YY^dag)^2], c = 3/(16pi^2) y^4 log(m_stop^2/m_t^2) > 0;  YY^dag = sum_i |v_i|^2 P_i (exact)')
    stats = {}; lam2s = []
    for sol in S:
        K, T2 = loop_K(sol); assert np.allclose(T2, 2.0)        # Tr P_i = 2: one-loop MASS term is S3 symmetric (2 y^2 S) for every W
        offd = K[~np.eye(3, dtype=bool)]; lam2s.append(np.diag(K).mean() - offd.mean())
        b = simplex_min(K); key = 'vertex (single-axis)' if len(b[1]) == 1 else ('edge (two-axis)' if len(b[1]) == 2 else 'interior (democratic-type)')
        stats[key] = stats.get(key, 0) + 1
    lam2s = np.array(lam2s)
    print('    Tr P_i = 2 for all i, all W -> loop mass term isotropic; direction set by the loop quartic.')
    print('    lambda2(loop)/c = <K_ii> - <K_ij>: min %.3f  median %.3f  max %.3f  (Cauchy-Schwarz: K_ij <= sqrt(K_ii K_jj) -> >= 0)' % (lam2s.min(), np.median(lam2s), lam2s.max()))
    print('    minimiser of the loop quartic on the simplex, over all W:', stats)
    print('    (convexity: sum_f m_f^4 log(m_st^2/m_f^2) is convex in m_f^2 for m_f << m_st -> spreads VEV over copies -> favours democratic)')
    # dp1 texture (the phenomenological texture used in fermion.py) - not S3 symmetric
    r0 = 6.74e4**-0.5
    print('\n(d) dp1 texture (fermion.dp1, r = Vol^-1/2 = %.3e): Tr(YY^dag) = (1+r^2)|X|^2 + 2|Y|^2 + (1+r^2)|Z|^2  (check below)' % r0)
    for nm, v in [('X', (1, 0, 0)), ('Y', (0, 1, 0)), ('Z', (0, 0, 1)), ('dem', np.ones(3)/math.sqrt(3))]:
        Y = F.dp1(np.array(v, complex), r0); M = Y @ Y.conj().T
        print('    %-4s Tr YY^dag = %.6f  Tr(YY^dag)^2 = %.6f  m2/m3 = %.4g' % (nm, np.trace(M).real, np.trace(M @ M).real, sv_ratio(Y)[0]))
    print('    -> top loop dm^2 = -(3y^2/8pi^2) m_st^2 log(..) x Tr: most negative on the Y axis (coefficient 2 vs 1+r^2) -> pure-Y vacuum, m2/m3 = 1 (degenerate)')
    # branch summary
    print('\nRESULT: lambda2(tree F) = 0 exactly; lambda2(tree D) = (g1^2/2) Delta_d >= 0 (= 0.245 if the S3-doublet U(1)s are massless, ~2 m_soft^2/M^2 ~ 1e-26 if Stueckelberg-heavy);')
    print('        lambda2(1-loop top) = c (<K_ii>-<K_ij>) >= 0 for every one of the %d W.  => lambda2 >= 0 at every order computed -> DEMOCRATIC branch.' % len(S))
    dem = np.ones(3, complex)/math.sqrt(3)
    print('        m2/m3 on the democratic branch: dp1 texture %.4f (r = Vol^-1/2), vs single-axis (needed) r = %.3e;' % (sv_ratio(F.dp1(dem, r0))[0], r0))
    rat = [sv_ratio(DS.yukawa(s, dem))[0] for s in S]
    print('        dpsuper unit-coupling Yukawa (3x6), democratic: m2/m3 median %.3f (range %.3f..%.3f)' % (np.median(rat), min(rat), max(rat)))
    print('        Same-hypercharge doublets: with SU(2) D-term the tree minimum of the democratic branch is charge-breaking (rho ~ 1), see (b).')
    print('VERDICT: DERIVED (negative) - the good single-axis branch (m2/m3 = r) is NOT selected; it needs an S3-breaking or lambda2<0 source absent from this quiver.')
