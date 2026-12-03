"""Agent B3: can the three exceptional curves E1, E2, E3 of dP3 get DIFFERENT blow-up parameters r_k = <a_k4>/M_s
(one per sector u, d, e) from agent F's r_fi mechanism?  Prediction was written to PREDICTION.txt BEFORE the comparison below.

Inputs read-only: wheels/dpsuper.py (18-field dP3 quiver, toric W), agentQ/lambda2.py (fields, U(1) charges), agentF/r_fi.py (VEV mechanism).
Steps
 (1) blow-up fields: SM-singlet candidates a_{k4}; check S3 (permute nodes 0,1,2) maps the field set and the toric-W solution set to itself
     -> a_{k4} <-> E_k by S3-equivariance (stated assumption: no explicit exceptional collection is used).
 (2) dP3 intersection form diag(+1,-1,-1,-1): blow-up Kahler potential sum_ij kappa_ij tau_i tau_j / Vol with kappa = E_i.E_j = -delta_ij
     -> joint potential of x_k = |a_k4| decouples; checked numerically (joint minimum = three independent r_fi minima; off-diagonal form would couple).
 (3) Vol / g_s / W0 dependence of r_k for each branch (p, c3) -> exponents; ratio r_i/r_j depends only on p_i - p_j.
 (4) hypercharge neutrality Y(a_k4) = c_k - c_4 over all assignments: how many curves can resolve with U(1)_Y intact.
 (5) comparison with data targets (pulls = log10 ratio / 0.15), trials counted.
Usage: python3 three_r.py   |   python3 three_r.py test"""
import sys, math, itertools, numpy as np
from scipy.optimize import minimize
for p in ('/home/claude/wheels_repo/cubemind_jobs/wheels', '/tmp/claude-0/agentQ', '/tmp/claude-0/agentF'):
    if p not in sys.path: sys.path.insert(0, p)
import dpsuper as DS
import lambda2 as L2
from r_fi import r_fi, string_scale, m32_lvs

VOL, GS, W0 = 6.74e4, 0.1065, 3.79
DATA = dict(u=3.0e-3, d=2.0e-2, e=5.9e-2)       # c/t, s/b, mu/tau at M_s (agent Y); m2/m3 = r (single-axis, agent S3/H)
SIG = 0.15

# ---------------------------------------------------------------- (1) fields, S3
def blowup_fields():
    Q = L2.u1_charges(); out = []
    for n, f in enumerate(L2.FIELDS):
        if f[0] == 'a' and f[2] == 4: out.append((f, Q[:, n].copy()))
    return out
_S = None
def s3_closed():
    """permuting nodes 0,1,2 maps every toric W solution to another solution. Uses the COMPLETE solution set (dpsuper default maxsol=2000 truncates;
    the full set has 33120 labelled solutions)."""
    global _S
    if _S is None: _S = DS.solutions(maxsol=10**7)
    key = lambda s: tuple(sorted(s.items()))
    C = {key(s) for s in _S}; bad = 0
    for perm in itertools.permutations(range(3)):
        for s in _S:
            if key({(perm[i], j): v for (i, j), v in s.items()}) not in C: bad += 1
    return len(_S), bad

# ---------------------------------------------------------------- (2) joint potential with an intersection form
def joint_min(kappa, c2=(-1, -1, -1), lam=(1, 1, 1), p=(0.5, 0.5, 0.5), m32=None, vol=VOL):
    """V = sum_k c2_k m0_k^2 x_k^2 + (1/Vol) sum_ij lam_ij x_i^2 x_j^2,  lam_ij = -kappa_ij * sqrt(lam_i lam_j)
    (quartic from -d4 sum kappa_ij tau_i tau_j / Vol^3 with tau_k ~ Vol x_k^2; kappa = E_i.E_j). Returns x (GeV)."""
    m32 = m32_lvs(vol, GS, W0) if m32 is None else m32
    kap = np.asarray(kappa, float); L = -kap*np.sqrt(np.outer(lam, lam))
    m0sq = np.array([c2[k]*(m32*vol**-p[k])**2 for k in range(3)])
    s = m32  # scale
    def V(y):
        x2 = (y*s)**2
        return (m0sq @ x2 + x2 @ L @ x2/vol)/(s**4/vol)
    best = None
    for y0 in itertools.product((0.3, 3.0), repeat=3):
        r = minimize(V, np.array(y0), method='L-BFGS-B', bounds=[(0, None)]*3, options=dict(ftol=1e-15, gtol=1e-12))
        if best is None or r.fun < best.fun: best = r
    return np.abs(best.x)*s
def r_formula(p, c2=-1.0, lam=1.0, vol=VOL, gs=GS, w0=W0):
    """quartic branch closed form: r = (1/2) sqrt(|c2|/lam) g_s^(1/4) W0 Vol^-p."""
    return 0.5*math.sqrt(abs(c2)/lam)*gs**0.25*w0*vol**-p

# ---------------------------------------------------------------- (3) exponents
def exponents():
    """d log r / d log Vol at fixed g_s, W0, using m32 = m32_lvs(Vol): for each (p, c3) branch."""
    out = {}
    for p, c3 in ((0.5, 0), (1.0, 0), (0.5, 1), (1.0, 1)):
        rs = []
        for v in (VOL/3, VOL*3):
            rs.append(r_fi(m32=m32_lvs(v, GS, W0), Vol=v, g_s=GS, W0=W0, seq_power=p, c3=c3)['r'])
        out[(p, c3)] = math.log(rs[1]/rs[0])/math.log(9)
    return out
def gs_w0_exponents(p=0.5):
    f = lambda g, w: r_fi(m32=m32_lvs(VOL, g, w), Vol=VOL, g_s=g, W0=w, seq_power=p)['r']
    return math.log(f(GS*2, W0)/f(GS, W0))/math.log(2), math.log(f(GS, W0*2)/f(GS, W0))/math.log(2)

# ---------------------------------------------------------------- (4) hypercharge
def neutral_curves():
    """for each c in {+-1/2}^3 (two quark sectors need c_i != c_j) and each choice c_4 in {c_0,c_1,c_2}: the a_k4 with Y = c_k - c_4 = 0."""
    rows = []
    for c in itertools.product((0.5, -0.5), repeat=3):
        if len(set(c)) == 1: continue
        for c4 in sorted(set(c)):
            neu = [k for k in range(3) if c[k] == c4]
            rows.append((c, c4, neu, 'u' if c4 > 0 else 'd'))
    return rows

# ---------------------------------------------------------------- (5) pulls
def pulls(r):
    """r = dict(u=, d=, e=); pulls on the three pairwise ratios and on the absolute values."""
    pr = {f'{a}/{b}': math.log10((r[a]/r[b])/(DATA[a]/DATA[b]))/SIG for a, b in (('d', 'u'), ('e', 'u'), ('e', 'd'))}
    pa = {k: math.log10(r[k]/DATA[k])/SIG for k in 'ude'}
    return pr, pa
def best_conditional():
    """conditional variant: Vol exponents per curve from the reachable set; best over p-patterns x 3! assignments (trials counted)."""
    E = sorted(set(round(x*2)/2 for x in exponents().values()))   # reachable r ~ Vol^e
    best, n = None, 0
    for es in itertools.product(E, repeat=3):
        for perm in itertools.permutations('ude'):
            n += 1; base = r_formula(0.5)*VOL**0.5             # normalise so e=-1/2 gives the F value
            r = {perm[k]: base*VOL**es[k] for k in range(3)}
            pr, _ = pulls(r); chi = sum(v*v for v in pr.values())
            if best is None or chi < best[0]: best = (chi, es, perm, pr)
    return best, n, E

def report():
    bf = blowup_fields()
    print('(1) blow-up singlet candidates a_k4 and U(1)_node charges (nodes 0..5):')
    for f, q in bf: print('     ', f[:3], q.astype(int))
    nS, bad = s3_closed(); print(f'    toric W solutions {nS}; S3 node-permutation images not in the set: {bad}  -> S3 is a quiver symmetry; a_k4 <-> E_k by equivariance')
    print('    note: all three a_k4 share node 4 (head); they also Higgs U(1)_4, but with dynamical xi this only fixes tau_k, not |a_k4|.')
    print('(2) joint minimum, quartic branch, p=1/2, c2=-1, lam=1:')
    for name, kap in (('dP3  E_i.E_j = -delta', -np.eye(3)), ('test off-diagonal (not dP3)', -np.eye(3) + 0.4*(np.ones((3, 3)) - np.eye(3)))):
        x = joint_min(kap); print(f'     {name:30s} r_k = {np.round(x/string_scale(VOL, GS), 6)}')
    print(f'     single-field r_fi: {r_fi(m32=m32_lvs(VOL, GS, W0))["r"]:.6f}   closed form {r_formula(0.5):.6f}')
    x = joint_min(-np.eye(3), c2=(-1, -2, -0.5)); print(f'     dP3 with c2 = (-1,-2,-0.5): r ratios {np.round(x/x[0], 4)} (= sqrt|c2| ratio, Vol-free)')
    ex = exponents(); gse = gs_w0_exponents()
    print('(3) d ln r / d ln Vol per branch (p, c3):', {k: round(v, 3) for k, v in ex.items()}, '  d ln r/d ln g_s, d ln W0 (p=1/2,c3=0):', tuple(round(v, 3) for v in gse))
    print('    ratio r_i/r_j at equal p (derived: same singularity, S3): Vol^0 g_s^0 W0^0; reachable unequal-p ratios Vol^{+-1/2, +-1}; Vol^1/2 =', round(VOL**0.5, 1))
    print('(4) hypercharge-neutral blow-up fields (Y(a_k4) = c_k - c_4), assignments with two quark sectors:')
    for c, c4, neu, sec in neutral_curves(): print(f'     c={c} c4={c4:+.1f}: resolvable curves {neu} (all on {sec}-type nodes); others Y=+-1 -> r=0')
    print('    -> max 2 of 3 curves, both in ONE quark sector; no lepton fields in the quiver. Three sector r (u,d,e): BLOCKED in this quiver.')
    print('(5) comparison (AFTER PREDICTION.txt):')
    r0 = r_formula(0.5); pr, pa = pulls(dict(u=r0, d=r0, e=r0))
    print(f'     derived (universal r = {r0:.4f}): ratio pulls', {k: round(v, 1) for k, v in pr.items()}, ' absolute pulls', {k: round(v, 1) for k, v in pa.items()})
    best, n, E = best_conditional()
    print(f'     conditional (Vol exponents {E} per curve, {n} trials = {len(E)}^3 x 3!): best chi2 {best[0]:.1f} at exps {best[1]} -> {best[2]}, pulls',
          {k: round(v, 1) for k, v in best[3].items()})
    print('     required log10 ratios: d/u %.2f, e/u %.2f, e/d %.2f dex; nearest reachable step 0 or 2.41 dex' % tuple(
        math.log10(DATA[a]/DATA[b]) for a, b in (('d', 'u'), ('e', 'u'), ('e', 'd'))))
    print('VERDICT: BLOCKED (three distinct r from E1,E2,E3 not available in the 18-field dP3 quiver; where allowed, ratios are Vol-free O(1))')

def test():
    bf = blowup_fields(); assert len(bf) == 3
    for f, q in bf: assert q[f[1]] == 1 and q[4] == -1 and abs(q).sum() == 2
    nS, bad = s3_closed(); assert nS > 0 and bad == 0
    x = joint_min(-np.eye(3)); rr = x/string_scale(VOL, GS)
    assert np.allclose(rr, r_fi(m32=m32_lvs(VOL, GS, W0))['r'], rtol=1e-3) and abs(rr[0]/r_formula(0.5) - 1) < 1e-3
    xo = joint_min(-np.eye(3) + 0.4*(np.ones((3, 3)) - np.eye(3)))
    assert not np.allclose(xo, x, rtol=1e-2)                       # off-diagonal form would couple them: diagonal is load-bearing
    x2 = joint_min(-np.eye(3), c2=(-1, -4, -1)); assert abs(x2[1]/x2[0] - 2) < 1e-3
    ex = exponents()
    assert abs(ex[(0.5, 0)] + 0.5) < 0.02 and abs(ex[(1.0, 0)] + 1.0) < 0.02
    a, b = gs_w0_exponents(); assert abs(a - 0.25) < 0.02 and abs(b - 1) < 0.02
    for c, c4, neu, sec in neutral_curves(): assert 1 <= len(neu) <= 2
    best, n, E = best_conditional(); assert n == len(E)**3*6 and best[0] > 9
    print('three_r tests: PASS')

if __name__ == '__main__':
    test() if sys.argv[1:] == ['test'] else report()
