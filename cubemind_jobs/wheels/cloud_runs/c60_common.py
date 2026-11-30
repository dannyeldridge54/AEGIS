import json, itertools, numpy as np
from scipy.optimize import linprog
from cytools import Polytope, config
config.enable_experimental_features()
z = np.load('C59_ring.npz'); Ke, c2e, lab, P, sig = z['Ke'], z['c2e'], [tuple(map(int, x)) for x in z['lab']], z['P'], z['sig']; m = len(lab)
D = json.load(open('C58_toric.json')); cy = Polytope(D['coords']).dual().triangulate().get_cy()
basis = list(cy.divisor_basis()); rays = np.array(cy.toric_kahler_cone().rays()); Jgen = (P[basis].T @ rays.T).T
I = np.eye(m); S = np.zeros((m, m)); S[sig, range(m)] = 1; Pe = (I + S)/2
CL = range(14, 19); cop = {(r, k): lab.index((r, k)) for r in CL for k in range(4)}
def Bfield(beta, k0=0):            # B = 1/2 sum_r beta_r (E_r^k0 - E_r^k0+1)
    B = np.zeros(m)
    for r, b in zip(CL, beta):
        if b: B += 0.5*(I[cop[(r, k0)]] - I[cop[(r, k0 + 1)]])
    return B
def lat(a):
    sel, R = [], []
    for x in range(m):
        rr = Ke[a] @ I[x]
        if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(I[x])
    return np.array(sel)
def dterm_ok_vec(a, F): v = (F @ Ke[a]) @ Jgen.T; return (v.min(-1) < -1e-9) & (v.max(-1) > 1e-9) | np.all(np.abs(v) < 1e-9, axis=-1)
def joint_J(pairs):
    A = np.vstack([Jgen @ (F @ Ke[a]) for a, F in pairs])
    lp = linprog(np.zeros(len(Jgen)), A_eq=A, b_eq=np.zeros(len(A)), bounds=[(1e-3, None)]*len(Jgen), method='highs')
    return lp.status == 0, (lp.x if lp.status == 0 else None)
def curly(a, B, rng=(-2, -1, 0, 1, 2)):
    """all curly F = D_a/2 + L - B on stack a (L integral, coefficients in rng over a restriction basis); cost, D-term ok."""
    G = lat(a); C = np.array(list(itertools.product(rng, repeat=len(G))), dtype=float)
    F = C @ G + 0.5*I[a] - B; MF = F @ Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
    ok = (F2 <= 1e-9) & dterm_ok_vec(a, F)
    return [(float(-0.5*f2), f) for f, f2 in zip(F[ok], F2[ok])]
EVEN_BLOW = [I[cop[(r, k)]] + I[cop[(r, k + 1)]] for r in CL for k in (0, 2)]
def joint_J_ext(pairs, frac=0.25):
    """J = sum lam_r Jgen_r + sum mu_i (E^k + E^k+1): blow-up moduli allowed within |mu_i| <= frac * sum lam (approximate cone).
    Post-checks: vol(D) = J^2 D / 2 > 0 for every stack divisor and every copy; J|_D^2 > 0 on each stack (necessary for ample)."""
    nl, nm = len(Jgen), len(EVEN_BLOW); G = np.vstack([Jgen, np.array(EVEN_BLOW)])
    A = np.vstack([G @ (F @ Ke[a]) for a, F in pairs])
    ub = np.hstack([np.zeros((nm, nl)) - frac, np.eye(nm)]); lb = np.hstack([np.zeros((nm, nl)) - frac, -np.eye(nm)])
    ub[:, :nl] = -frac; lb[:, :nl] = -frac
    rng = np.random.default_rng(1)
    for _ in range(6):
        c = rng.normal(size=nl + nm)
        lp = linprog(c, A_eq=A, b_eq=np.zeros(len(A)), A_ub=np.vstack([ub, lb]), b_ub=np.zeros(2*nm),
                     bounds=[(1e-3, 1.0)]*nl + [(None, None)]*nm, method='highs')
        if lp.status != 0: return False, None
        J = lp.x @ G
        vols = [J @ Ke[x] @ J for x in range(m)]
        if all(v > 1e-9 for x, v in enumerate(vols) if lab[x][0] != 1) and all(J @ Ke[a] @ J > 1e-9 for a, F in pairs): return True, J
    return False, None
PRIME = [x for x in range(m) if lab[x][0] != 0]
CURVES = [(i, j) for i, j in itertools.combinations(PRIME, 2) if np.any(np.abs(Ke[i, j]) > 1e-9)]
GJ = np.vstack([P[basis], np.array(EVEN_BLOW)])              # sigma-even J space: toric basis + 10 blow-up pairs (coefficients free)
CURVE_ROWS = np.array([GJ @ Ke[i, j] for i, j in CURVES])
def joint_J_curve(pairs, eps=1e-2):
    """Necessary Kahler-cone test: J.(D_i.D_j) >= eps on every curve where two prime divisors meet; D-terms exactly zero."""
    A = np.vstack([GJ @ (F @ Ke[a]) for a, F in pairs]) if pairs else np.zeros((0, GJ.shape[0]))
    lp = linprog(np.zeros(GJ.shape[0]), A_ub=-CURVE_ROWS, b_ub=-eps*np.ones(len(CURVES)), A_eq=A if len(A) else None,
                 b_eq=np.zeros(len(A)) if len(A) else None, bounds=[(None, None)]*GJ.shape[0], method='highs')
    return lp.status == 0, (lp.x @ GJ if lp.status == 0 else None)
