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
