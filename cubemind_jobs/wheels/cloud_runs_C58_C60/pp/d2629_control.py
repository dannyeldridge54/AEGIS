"""D2629 positive control: 0811.2936 Sec. 5 toy GUT on M2 (dP9^2 phase), GLSM eq. (83). Expected: h11 4, h21 214, chi -420;
I3 eq. (86); SU(5) on D_a = x5 (dP9: chi 12, c1^2 0); 10s net chiral 2 (eq. 154: h1 4 vs 6)."""
import numpy as np, sympy as sp, itertools, warnings; warnings.filterwarnings('ignore')
from cytools import Polytope
Q = np.array([[3,2,0,0,0,1,0,0],[0,0,1,0,1,-1,0,-1],[0,0,0,1,1,-1,-1,0],[0,0,0,0,-1,-1,1,1]])
def int_kernel(A):   # column reduction A U = [H | 0], U unimodular; kernel lattice = last columns of U
    A = [list(map(int, r)) for r in A]; m, n = len(A), len(A[0]); U = [[int(i == j) for j in range(n)] for i in range(n)]; c = 0
    def colop(j, k, q):   # col_k -= q col_j
        for r in A: r[k] -= q*r[j]
        for r in U: r[k] -= q*r[j]
    def swap(j, k):
        for r in A: r[j], r[k] = r[k], r[j]
        for r in U: r[j], r[k] = r[k], r[j]
    for i in range(m):
        while True:
            nz = [k for k in range(c, n) if A[i][k] != 0]
            if len(nz) <= 1: break
            j = min(nz, key=lambda k: abs(A[i][k]))
            for k in nz:
                if k != j: colop(j, k, A[i][k]//A[i][j])
        nz = [k for k in range(c, n) if A[i][k] != 0]
        if nz: swap(c, nz[0]); c += 1
    return np.array([[U[r][k] for k in range(c, n)] for r in range(n)])
V = int_kernel(Q); assert not np.any(Q @ V)
# reduce to a lattice basis via LLL-free Smith: use sympy's hermite on rows
from sympy.matrices.normalforms import hermite_normal_form
H = np.array(hermite_normal_form(sp.Matrix(V.T)).T, dtype=int) if False else V
P = Polytope(V.tolist()); print('reflexive', P.is_reflexive(), 'npts', len(P.points()))
pts = [tuple(p) for p in P.points()]; idx = [pts.index(tuple(v)) for v in V]
T = P.triangulate(include_points_interior_to_facets=False); cy = T.get_cy()
print('h11 h21 chi', cy.h11(), cy.h21(), cy.chi(), 'ray index of x1..x8', idx)
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False))
D = lambda i: idx[i-1]
def tri(a,b,c): return K[D(a),D(b),D(c)]
for i in (3,4,5,6,7,8):
    d=D(i); print(f'D{i}: D^3={K[d,d,d]:.0f} c2.D={c2[d]:.0f} chi(D)={K[d,d,d]+c2[d]:.0f}')
print('check eq86: D6^3=7?', tri(6,6,6), ' D5^2 D6=-1?', tri(5,5,6), ' D5 D6 D7=+1?', tri(5,6,7), ' D5^3=0?', tri(5,5,5))
np.save('K.npy', K); np.save('c2.npy', c2); open('idx.txt','w').write(str(idx))
# --- pick the phase with the paper's SR ideal (eq. 93) ---
SR93 = {frozenset(s) for s in [(3,5),(3,7),(4,5),(4,8),(7,8),(1,2,6)]}
inv = {r: i+1 for i, r in enumerate(idx)}
for T in P.all_triangulations(include_points_interior_to_facets=False, only_fine=True, only_regular=True, only_star=True):
    sr = {frozenset(inv[r] for r in s) for s in T.sr_ideal()}
    if sr == SR93:
        cy = T.get_cy(); K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False)); break
else: raise SystemExit('no phase with SR93')
print('dP9^2 phase found'); 
for i in (3,5,6,7,8):
    d=D(i); print(f'D{i}: D^3={K[d,d,d]:.0f} c2.D={c2[d]:.0f} chi={K[d,d,d]+c2[d]:.0f}')
print('eq86: D6^3=7?', tri(6,6,6), ' D5^2D6=-1?', tri(5,5,6), ' D5D6D7=+1?', tri(5,6,7), ' D5^3=0?', tri(5,5,5), ' D6^2D5=-1?', tri(6,6,5))
np.save('K93.npy', K); np.save('c293.npy', c2)
