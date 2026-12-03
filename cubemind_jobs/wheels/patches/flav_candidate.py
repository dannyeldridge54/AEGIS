"""FLAVOUR candidate: tree-level Yukawas of D3-branes at a toric del Pezzo singularity
(Krippendorf, Dolan, Maharana, Quevedo, arXiv:1002.1790, Sec. 4-5, eqs. (9)-(11), (17)-(21), (26)-(31))
plus an OPTIONAL non-perturbative (fractional D-instanton) mass for the tree-level massless family (CONDITIONAL).

Mechanism (LITERATURE): holomorphic Yukawas at the toric point are pure +-1 dimer couplings (no complex-structure moduli);
Y_ij = sum_k eps_ijk <H^k> for dP0; Higgsing/embedding into dP1..dP3 multiplies some entries by <Phi>/Lambda (higher-order
superpotential terms).  Result: masses (0, m, M), m/M set by vev ratios <Phi>/Lambda  -> KNOB; CKM set by vev ratios -> KNOB.
Nothing at leading order depends on g_s, Vol, W0, tau_s (holomorphic Yukawas are Kaehler-independent; the singular point has
tau_blowup = 0). Run: python3 candidate.py   (imports repo fermion.py read-only)"""
import sys, math, json
import numpy as np
sys.path.insert(0, '/home/claude/wheels_repo/cubemind_jobs/wheels')
import fermion as F          # read-only use: observables, pulls, light, dp1, svd_asc, angles

LEAD = dict(g_s=0.1065, W0=3.79, Vol=6.74e4, M_s=1.51e15, m32=8.9e12)

def Y_dP0(X, Yv, Z):
    """1002.1790 eq.(9): dP0 (C^3/Z3) Yukawa, eps_ijk H^k."""
    return np.array([[0, Z, -Yv], [-Z, 0, X], [Yv, -X, 0]], complex)

def Y_dP1(X, Yv, Z, r):
    """dP1 embedding: row 2 suppressed by r = <Phi61>/Lambda (same form as engine fermion.dp1)."""
    return F.dp1(np.array([X, Yv, Z], complex), r)

def selfcheck(seed=3):
    rng = np.random.default_rng(seed); out = {}
    X, Yv, Z = rng.normal(size=3) + 1j*rng.normal(size=3)
    s = abs(X)**2 + abs(Yv)**2 + abs(Z)**2
    ev = np.sort(np.linalg.eigvalsh(Y_dP0(X, Yv, Z) @ Y_dP0(X, Yv, Z).conj().T))
    out['eq10_dP0_(0,s,s)'] = bool(abs(ev[0]) < 1e-12 and abs(ev[1] - s) < 1e-10 and abs(ev[2] - s) < 1e-10)
    # eq.(11): dP1 eigenvalues (0, |Y|^2 + r^2(|X|^2+|Z|^2), |X|^2+|Y|^2+|Z|^2) in the hierarchical limit r,|Y| << |X|,|Z|... test:
    # (i) exact trace identity, (ii) zero mode, (iii) leading-order agreement of the middle eigenvalue as r -> 0
    errs = []
    for r in (1e-1, 1e-2, 1e-3):
        M = Y_dP1(X, 1e-1*r*Yv, Z, r); ev = np.sort(np.linalg.eigvalsh(M @ M.conj().T)); Yy = 1e-1*r*Yv
        pred = [0, abs(Yy)**2 + r*r*(abs(X)**2 + abs(Z)**2), abs(X)**2 + abs(Yy)**2 + abs(Z)**2]
        tr_ok = abs(ev.sum() - (2*abs(Yy)**2 + abs(X)**2 + abs(Z)**2 + r*r*(abs(X)**2 + abs(Z)**2))) < 1e-10
        errs.append((r, tr_ok, ev[0] < 1e-12, abs(ev[1]/pred[1] - 1), abs(ev[2]/pred[2] - 1)))
    out['eq11_dP1'] = [dict(r=e[0], trace=bool(e[1]), zero_mode=bool(e[2]), rel_err_m=round(e[3], 4), rel_err_M=float(f'{e[4]:.1e}')) for e in errs]
    out['eq11_dP1_PASS'] = bool(all(e[1] and e[2] and e[3] < 1e-2 and e[4] < 1e-2 for e in errs))
    return out

def lead_prediction():
    """At the lead with no knobs: the holomorphic couplings are +-1 and all vevs O(1) -> the dP0 point (r=1)."""
    rng = np.random.default_rng(11); v = rng.normal(size=3) + 1j*rng.normal(size=3)
    Yu = Y_dP1(*v, 1.0); Yd = Y_dP1(*(rng.normal(size=3) + 1j*rng.normal(size=3)), 1.0)
    return Yu, Yd

def knob_best(eps=None):
    """Best the tree-level mechanism allows: r_u, r_d tuned to c/t, s/b (KNOBS), down vevs aligned (KDMQ eq.(31) style)."""
    a, _ = F.anchors(); ru, rd, re = a['c_t'], a['s_b'], a['mu_tau']
    eps = eps or a['th12']
    u = np.array([1.0, eps*ru, eps**3], complex)   # (X,Y,Z): Lambda Y/(X Phi) ~ eps, Z/X ~ eps^3  (eq.31)
    d = np.array([1.0, 0.0, 0.0], complex)
    e = np.array([1.0, 0.0, 0.0], complex)
    return F.dp1(u, ru), F.dp1(d, rd), F.dp1(e, re)

def instanton_first_family(g_s, frac=1/6, A=1.0):
    """CONDITIONAL / ESTIMATE: a fractional D-instanton on a node with fraction q of a full D(-1): S = 2 pi q / g_s.
    q = 1/6 assumes the symmetric point of the 6-node dP3 quiver (inconsistent with SM node couplings alpha ~ 1/25, see REPORT).
    Prefactor A = KNOB. Returns delta Y_11 / Y_33."""
    return A*math.exp(-2*math.pi*frac/g_s)

def score(Yu, Yd, Ye):
    mn = np.diag([0.0, 0.0086, 0.05]).astype(complex)   # nu sector: mechanism silent -> placeholder; nu lights not scored by this term
    o = F.observables(Yu, Yd, Ye, mn); P = F.pulls(o)
    W = lambda ks: max(abs(P[k]) for k in ks)
    return o, dict(up_masses=F.light(W(['u_t', 'c_t'])), down_masses=F.light(W(['d_b', 's_b'])), lepton_masses=F.light(W(['e_tau', 'mu_tau'])),
                   CKM=F.light(W(['th12', 'th23', 'th13', 'delta'])), nu_split='not addressed', PMNS='not addressed'), P

if __name__ == '__main__':
    R = {'selfcheck': selfcheck()}
    print('SELF-CHECK 1002.1790 eqs.(10),(11):', json.dumps(R['selfcheck'], indent=0))
    a, _ = F.anchors()
    Yu, Yd = lead_prediction(); o, Lt, P = score(Yu, Yd, Yd.copy())
    R['lead_no_knobs'] = dict(c_t=o['c_t'], u_t=o['u_t'], s_b=o['s_b'], lights=Lt)
    print('\nLEAD (no knobs, DERIVED from the texture alone): u/t %.1e c/t %.3f  s/b %.3f ->' % (o['u_t'], o['c_t'], o['s_b']), Lt)
    Yu, Yd, Ye = knob_best(); o, Lt, P = score(Yu, Yd, Ye)
    R['knob_best'] = dict(obs={k: o[k] for k in ('u_t', 'c_t', 'd_b', 's_b', 'e_tau', 'mu_tau', 'th12', 'th23', 'th13', 'delta')}, pulls={k: round(v, 1) for k, v in P.items()}, lights=Lt)
    print('\nKNOB-TUNED tree level (r_f = anchors, eq.31 vev pattern; KNOBS):')
    for k in ('u_t', 'c_t', 'd_b', 's_b', 'e_tau', 'mu_tau', 'th12', 'th23', 'th13', 'delta'): print(f'   {k:7s} pred {o[k]:.3e}  anchor {a[k]:.3e}  pull {P[k]:+.1f}')
    print('   lights:', Lt)
    g = LEAD['g_s']; x = instanton_first_family(g)
    need = dict(u_t=a['u_t'], d_b=a['d_b'], e_tau=a['e_tau'])
    R['instanton'] = dict(S=2*math.pi/6/g, eps_inst=x, A_needed={k: v/x for k, v in need.items()})
    print(f'\nINSTANTON (CONDITIONAL, q=1/6): S = {2*math.pi/6/g:.2f}, e^-S = {x:.2e}; prefactor A needed (KNOB):', {k: f'{v/x:.2g}' for k, v in need.items()})
    print('   with SM-node coupling 1/alpha~25: e^-(2pi*25) = %.1e (useless)' % math.exp(-2*math.pi*25))
    R['sequestered_scales'] = dict(inv_Vol=1/LEAD['Vol'], Vol_m23=LEAD['Vol']**(-2/3), Vol_m13=LEAD['Vol']**(-1/3))
    print('\nLVS volume factors (ESTIMATE, no published flavour coefficient):', R['sequestered_scales'])
    json.dump(R, open('/tmp/claude-0/agentFLAV/candidate_out.json', 'w'), indent=1, default=str)
