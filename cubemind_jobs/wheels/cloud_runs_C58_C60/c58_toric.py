import itertools, json, sys, numpy as np, sympy as sp
from cytools import Polytope, config
config.enable_experimental_features()
def newton_polytope(w, d):
    mons = []
    for m in itertools.product(*[range(d//wi + 1) for wi in w]):
        if sum(a*b for a, b in zip(m, w)) == d: mons.append(m)
    P = np.array(mons) - 1                                  # shift by (1,...,1): interior point = origin
    K = sp.Matrix([list(w)]).nullspace()                    # rational kernel -> integer lattice basis via HNF
    B = sp.Matrix.hstack(*K); B = B*sp.lcm([x.q for x in B])
    from sympy.matrices.normalforms import hermite_normal_form
    # integer basis of the lattice {m in Z^5 : w.m = 0}: Smith/HNF on the kernel generators
    L = sp.Matrix(B.T); H = hermite_normal_form(L.T).T
    basis = np.array([[int(x) for x in row] for row in sp.Matrix(B.T).rref()[0].tolist()])
    # solve coordinates of each point in a Z-basis of the kernel lattice (use lattice reduction via sympy's LLL-free approach: exact solve)
    Ksol = sp.Matrix(np.array(P).T)
    # choose Z-basis: integer kernel via Smith normal form of w
    import math
    return P, mons
def zbasis_kernel(w):
    # integer basis of {m : w.m = 0} by extended Euclid column operations on the 1x5 matrix w
    n = len(w); M = sp.eye(n); row = list(w)
    A = sp.Matrix([row]); U = sp.eye(n)
    a = list(row)
    for i in range(1, n):
        # make a[0] = gcd(a[0], a[i]) with unimodular column ops
        x, y, g = sp.gcdex(a[0], a[i]) if False else (None, None, None)
    # simpler: use sympy's smith normal form decomposition
    from sympy.matrices.normalforms import smith_normal_decomp
    D, Uu, V = smith_normal_decomp(sp.Matrix([w]))
    Vm = sp.Matrix(V); return Vm[:, 1:]                      # columns 2..5 of V span the kernel over Z
w, d = (11, 11, 13, 5, 4), 44
P, mons = newton_polytope(w, d)
try:
    Kb = zbasis_kernel(w)
except Exception as e:
    print('SNF decomposition failed', e); sys.exit()
C = []
for p in P:
    sol = sp.Matrix(Kb).solve_least_squares(sp.Matrix(p)) if False else None
# coordinates: solve Kb * c = p exactly (Kb is 5x4 integer, full column rank)
KbT = sp.Matrix(Kb)
pinv = (KbT.T*KbT).inv()*KbT.T
coords = []
for p in P:
    c = pinv*sp.Matrix(p)
    assert all(x.q == 1 for x in c), c
    assert KbT*c == sp.Matrix(p)
    coords.append([int(x) for x in c])
poly = Polytope(coords)
print('M-polytope points', len(coords), 'reflexive', poly.is_reflexive())
dual = poly.dual(); print('N-polytope vertices', len(dual.vertices()), 'points not interior to facets', len(dual.points(optimal=False)) if False else '')
t = dual.triangulate(); cy = t.get_cy()
print('h11, h21 =', cy.h11(), cy.h21(), '| chi', cy.chi())
json.dump(dict(coords=coords, h11=int(cy.h11()), h21=int(cy.h21())), open('C58_toric.json', 'w'))
