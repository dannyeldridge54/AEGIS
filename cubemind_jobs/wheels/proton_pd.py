"""Proton stability for the dP3 SM-like D3 quiver (C122/C126, 18-field phase; U3 = node 5, U2 = node 3), LVS high-scale SUSY.

DERIVED (quiver algebra, this file):
  * U(1)_5 (the U(3) node) acts on SU(3) triplets with charge +1, antitriplets -1, everything else 0  ->  Q_5 = 3B on the D3-D3 spectrum.
    Every SU(3)-invariant built with an epsilon tensor (all B-violating operators: UDD, QQQL, UUDE, any dim-6 qqql) has Q_5 = +-3.
  * Every node U(1) is either the massless hypercharge combination or massive (Stueckelberg / GS) and survives as a PERTURBATIVE global symmetry
    (hep-ph/9908305; hep-th/0609191; hep-th/0610007). Open/closed string tree and loop amplitudes, Regge and KK towers all conserve Q_5
    (each string endpoint on node 5 carries it), so perturbatively tau_p = infinity: no UDD, no QQQL/UUDE, no dim-6 from M_s or M_KK.
  * U(1)_5 is anomalous: mixed U(1)_5-SU(2)_3^2 coefficient N_5 A_53 = -9 != 0 -> GS-massive -> global (not gauged by hypercharge alone).
  * Non-perturbative: a (fractional) instanton of class m (m_b on node b) shifts Q_a by N_a sum_b m_b A_ab for a not in supp(m)
    (= the mixed anomaly / GS axion shift; control: SU(2) node instanton gives dQ_5 = -9 -> dB = 3, 't Hooft's 3-family electroweak vertex).
    dB = sum_b m_b A_5b = 2(m0+m1+m2) - 3(m3+m4): dB = +-1 needs e.g. m = e_i + e_j (i in 0,1,2; j in 3,4) - a two-node bound state.
CONDITIONAL: the node couplings of the rank-1 (U(1)) nodes; whether the extra neutral zero modes of an unorientifolded U(1)-node instanton are lifted
  (needed for a superpotential term, hep-th/0609213 / hep-th/0610003); flavour structure; lepton doublet = one of the a_{i3} (then QLD = the cubic
  C126 term with unit coefficient, lambda' ~ 1).
Lifetimes: dim-6 4-fermion rate with lattice W0 (arXiv:1705.01338, MSbar 2 GeV): <pi0|(ud)_R u_L|p> = -0.131, (ud)_L u_L 0.134;
  <K+|(us)_L d_L|p> 0.041, (ud)_L s_L 0.139 GeV^2.  Limits: Super-K e+pi0 2.4e34 yr (arXiv:2010.16098), K+nubar 5.9e33 yr (arXiv:1408.1195;
  8.2e33 quoted in the Lepton-Photon 2025 SK summary), Hyper-K 10-yr 90% sensitivity 7.8e34 / 3.2e34 yr (arXiv:1805.04163)."""
import math, itertools
import numpy as np

# 18-field dP3 quiver (cloud_runs/C122_dPn_quivers.json, first dP3 entry); A_ij > 0: A_ij arrows i -> j
A = np.array([[0, 0, 0, 1, 1, -2], [0, 0, 0, 1, 1, -2], [0, 0, 0, 1, 1, -2],
              [-1, -1, -1, 0, 0, 3], [-1, -1, -1, 0, 0, 3], [2, 2, 2, -3, -3, 0]])
N = np.array([1, 1, 1, 2, 1, 3]); C3, C2 = 5, 3
LIM = dict(epi=2.4e34, Knu=5.9e33); HK = dict(epi=7.8e34, Knu=3.2e34)
MP, MPI, MK = 0.93827, 0.13498, 0.49368
W_PI = (0.131, 0.134); W_K = (0.041, 0.139)
GEV_YR = 6.582119569e-25/3.15576e7          # hbar in GeV*yr
A_L, A_S = 1.25, 1.5                         # long- and short-distance enhancement (estimate grade)
IN, EDGE, OUT = 0, 1, 2                      # board convention (live_board.L)

def fields():
    """arrow types X: (tail, head, multiplicity); field charge under U(1)_a = +1 at tail, -1 at head (fund of tail, antifund of head)."""
    return [(i, j, int(A[i, j])) for i in range(6) for j in range(6) if A[i, j] > 0]
def q(X): v = np.zeros(6, int); v[X[0]] += 1; v[X[1]] -= 1; return v
def colour(X): return (1 if X[0] == C3 else 0) - (1 if X[1] == C3 else 0)   # +1 triplet, -1 antitriplet (per component)

def baryon_is_U1_colour():
    """DERIVED check: Q_5 equals the triality-carrying colour charge on every field, so Q_5/3 = B for quarks and 0 for colour singlets."""
    return all(q(X)[C3] == colour(X) for X in fields())

def bnv_monomials(deg, conj=False):
    """monomials of `deg` quiver fields (optionally with conjugates, for Kaehler/dim-6 terms) with colour sum +-3 (epsilon contraction): B-violating.
    Returns list of (fields, charge vector)."""
    F = fields(); F = F + ([(h, t, m) for (t, h, m) in F] if conj else []); out = []
    for combo in itertools.combinations_with_replacement(range(len(F)), deg):
        Xs = [F[k] for k in combo]; col = sum(colour(X) for X in Xs)
        if abs(col) == 3: out.append((Xs, sum(q(X) for X in Xs)))
    return out

def instanton_shift(m):
    """charge of e^{-S} under U(1)_a for a NOT in supp(m): N_a sum_b m_b A_ab (GS / mixed-anomaly shift). Nodes in supp(m) get D3-D7 contributions: left free."""
    m = np.array(m); return N*(A @ m), set(np.nonzero(m)[0])

def control_thooft():
    d, supp = instanton_shift([0, 0, 0, 1, 0, 0]); return dict(dQ5=int(d[C3]), dB=int(d[C3])//3, ok=int(d[C3]) == -9)

def alpha_inv_at(mu, m_soft):
    """1-loop SM below m_soft, MSSM above; alpha_1 GUT normalised. Returns (a1, a2, a3, aY) inverse couplings at mu."""
    MZ = 91.1876; a0 = np.array([59.0, 29.6, 8.47]); bSM = np.array([41/10, -19/6, -7]); bMS = np.array([33/5, 1, -3])
    t1 = math.log(min(mu, m_soft)/MZ); t2 = math.log(max(mu/m_soft, 1.0))
    a = a0 - bSM/(2*math.pi)*t1 - bMS/(2*math.pi)*t2; return float(a[0]), float(a[1]), float(a[2]), float(a[0]*5/3)

def best_instanton(node_ainv, deg, conj=False, mmax=2, any_match=False):
    """minimal action S = 2 pi sum m_b alpha_b^-1 over classes m (nodes 0..4, m_b <= mmax) with dB = +-1 whose shift matches some B-violating monomial
    of degree `deg` on every node outside supp(m) (and on the colour node). Returns (S, m, example monomial) or (inf, None, None)."""
    mons = bnv_monomials(deg, conj); best = (math.inf, None, None)
    for m in itertools.product(range(mmax + 1), repeat=5):
        m = list(m) + [0]
        if not any(m): continue
        d, supp = instanton_shift(m)
        if abs(d[C3]) != 3: continue
        S = 2*math.pi*sum(mb*node_ainv[b] for b, mb in enumerate(m))
        if S >= best[0]: continue
        if any_match: best = (S, m, 'any (D3-D7 fields absorb charges)'); continue
        free = supp - {C3}
        for Xs, Q in mons:
            if all(Q[a] + d[a] == 0 for a in range(6) if a not in free):
                best = (S, m, [(int(t), int(h)) for (t, h, _) in Xs]); break
    return best

def gamma6(C, ch, n_flav=1):
    """width (GeV) for an effective four-fermion coefficient C (GeV^-2), both chiralities, lattice W0."""
    if ch == 'epi': ps, W = (1 - (MPI/MP)**2)**2, W_PI
    else: ps, W = (1 - (MK/MP)**2)**2, W_K
    return n_flav*MP/(32*math.pi)*ps*(A_L*A_S)**2*C*C*sum(w*w for w in W)

def tau_yr(C, ch, n_flav=1):
    g = gamma6(C, ch, n_flav); return math.inf if g == 0 else GEV_YR/g

def proton(M_s=1.5e15, m_soft=1e10, g_s=0.1065, alpha_U1_inv=None, lifted=False, lam_prime=1.0, r_gaugino=1.0, mmax=2, any_match=False):
    """alpha_U1_inv: inverse coupling of the rank-1 nodes 0,1,2,4 at M_s. None -> quiver-point value zeta/g_s with zeta = 1/6 (regular D3 split evenly
    over the six nodes, sum_a alpha_a^-1 = 1/g_s) - the worst case; pass e.g. 40 for SM-like node couplings.
    lifted: True if the U(1)-node instanton's extra neutral zero modes are lifted (orientifold-like), so it can generate superpotential terms."""
    a1, a2, a3, aY = alpha_inv_at(M_s, m_soft)
    aU = (1/(6*g_s)) if alpha_U1_inv is None else alpha_U1_inv
    node = [aU, aU, aU, a2, aU, a3]
    out = dict(B_is_U1_colour=baryon_is_U1_colour(), perturbative_tau='infinite', thooft=control_thooft(), alpha2_inv_Ms=a2, alpha3_inv_Ms=a3, alpha_U1_inv=aU)
    kw = dict(mmax=mmax, any_match=any_match)
    S4, m4, op4 = best_instanton(node, 3, **kw); S5, m5, op5 = best_instanton(node, 4, **kw); S6, m6, op6 = best_instanton(node, 4, conj=True, **kw)
    out.update(S_dim4=S4, m_dim4=m4, op_dim4=op4, S_dim5=S5, m_dim5=m5, op_dim5=op5, S_dim6=S6, m_dim6=m6, op_dim6=op6)
    C = []
    if lifted:
        lam2 = math.exp(-S4) if S4 < math.inf else 0.0                     # UDD coefficient from the instanton (W term)
        C.append(('dim4 UDD x QLD squark exchange', lam_prime*lam2/m_soft**2))
        c5 = (math.exp(-S5)/M_s) if S5 < math.inf else 0.0                  # QQQL / UUDE in W
        C.append(('dim5 QQQL dressed', c5*(1/a2 + 1/a3)/(4*math.pi)*r_gaugino/m_soft))
    c6 = (math.exp(-S6)/M_s**2) if S6 < math.inf else 0.0                  # non-holomorphic 4-fermion (always allowed, no theta-counting)
    C.append(('dim6 instanton Kaehler', c6))
    Cmax = max(C, key=lambda c: c[1]); out['channels'] = {k: v for k, v in C}; out['dominant'] = Cmax[0]
    te, tk = tau_yr(Cmax[1], 'epi'), tau_yr(Cmax[1], 'Knu', n_flav=3)
    out.update(tau_epi_yr=te, tau_Knu_yr=tk)
    # minimal action that keeps the dominant channel above Super-K (for the report)
    r = min(te/LIM['epi'], tk/LIM['Knu'])
    out['margin'] = r
    out['light_proton'] = IN if r >= 10 else (EDGE if r >= 1 else OUT)
    out['protected_by'] = ('U(1)_5 = 3B (anomalous U(1) of the U(3) node, perturbative global); broken only by dB=1 two-node instantons '
                           f'(class {m6 if not lifted else m4}), e^-S')
    out['verdict'] = ('DERIVED: perturbatively stable; CONDITIONAL non-perturbatively: ' +
                      ('safe' if r >= 1 else 'EXCLUDED') + f' ({Cmax[0]}, tau_epi {te:.2e} yr, tau_Knu {tk:.2e} yr) at alpha_U1^-1 = {aU:.2f}, lifted = {lifted}, any_match = {any_match}')
    return out

def S_needed(M_s=1.5e15, m_soft=1e10, lam_prime=1.0):
    """instanton action needed to meet the Super-K limits in each mechanism (closed form, by bisection on S)."""
    a1, a2, a3, aY = alpha_inv_at(M_s, m_soft); res = {}
    mech = {'dim4': lambda S: lam_prime*math.exp(-S)/m_soft**2,
            'dim5': lambda S: math.exp(-S)/M_s*(1/a2 + 1/a3)/(4*math.pi)/m_soft,
            'dim6': lambda S: math.exp(-S)/M_s**2}
    for k, f in mech.items():
        lo, hi = 0.0, 400.0
        for _ in range(100):
            mid = (lo + hi)/2
            ok = tau_yr(f(mid), 'epi') >= LIM['epi'] and tau_yr(f(mid), 'Knu', 3) >= LIM['Knu']
            lo, hi = (lo, mid) if ok else (mid, hi)
        res[k] = hi
    return res

if __name__ == '__main__':
    import json
    print('control (GUT dim-6, M_X 1e16, alpha_G 1/40): tau_epi =', f"{tau_yr(4*math.pi/40/1e32, 'epi'):.2e}", 'yr (literature ~1e35-36)')
    print('B = Q_5/3:', baryon_is_U1_colour(), ' thooft:', control_thooft())
    print('S needed (M_s 1.5e15, m_soft 1e10):', S_needed())
    for ms in (1e9, 1e12):
        print('S needed m_soft', ms, S_needed(m_soft=ms))
    for aU in (None, 5.0, 40.0):
        for lifted, am in ((False, False), (True, False), (True, True)):
            r = proton(alpha_U1_inv=aU, lifted=lifted, any_match=am); print('any_match', am)
            print(json.dumps({k: r[k] for k in ('alpha_U1_inv', 'S_dim4', 'm_dim4', 'op_dim4', 'S_dim5', 'S_dim6', 'm_dim6', 'op_dim6', 'dominant', 'tau_epi_yr', 'tau_Knu_yr', 'light_proton', 'verdict')}, default=str))

def aU1_threshold(M_s=1.5e15, m_soft=1e10, lifted=True, any_match=True):
    """smallest alpha_U1^-1 (rank-1 node inverse coupling at M_s) for which the proton is above Super-K (bisection)."""
    lo, hi = 0.05, 40.0
    for _ in range(60):
        mid = (lo + hi)/2; ok = proton(M_s, m_soft, alpha_U1_inv=mid, lifted=lifted, any_match=any_match)['margin'] >= 1
        lo, hi = (lo, mid) if ok else (mid, hi)
    return hi

def u86(M_s_in=1.5e15, m32=8.9e12, Vol=6.74e4, seq_power=0.75, gs_m=0.1065, alpha_G_inv=0.0):
    """C430 U86 (PROTON, REF3 P1/P2): default node coupling = board alpha_G_inv; worst case (1/(6 g_s), lifted, any_match) in values; light EDGE if the worst case fails."""
    ms = m32*Vol**(-seq_power); a = alpha_G_inv if alpha_G_inv and alpha_G_inv == alpha_G_inv else None
    r = proton(M_s=M_s_in, m_soft=ms, g_s=gs_m, alpha_U1_inv=a)
    w = proton(M_s=M_s_in, m_soft=ms, g_s=gs_m, lifted=True, any_match=True)
    l = float(r['light_proton']); l = max(l, 1.0) if (l == 0.0 and float(w['light_proton']) >= 2.0) else l
    return dict(tau_epi_yr=min(float(r['tau_epi_yr']), 1e300), tau_Knu_yr=min(float(r['tau_Knu_yr']), 1e300), tau_epi_worst_yr=min(float(w['tau_epi_yr']), 1e300), light_proton=l)
