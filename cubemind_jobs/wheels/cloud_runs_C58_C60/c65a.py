"""C65a: fold f3bb510d7d6a = P(25,10,9,11,55)[110] for the fold wheel. Polytope (same construction as C58), Hodge numbers,
the ray of each coordinate x_i (v_i = row i of the kernel basis), and the non-favourable clusters: a ray interior to an edge of the
N-polytope splits into l*(dual 2-face) + 1 copies in X. h21_+- from the Jacobian ring split by x4 parity (polynomial deformations)."""
import itertools, json, sys, numpy as np, sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp
from cytools import Polytope, config
config.enable_experimental_features()
w, d, o7 = (25, 10, 9, 11, 55), 110, 4
mons = [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
P = np.array(mons) - 1
Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
pinv = (Kb.T*Kb).inv()*Kb.T; coords = []
for p in P:
    c = pinv*sp.Matrix(p); assert all(x.q == 1 for x in c) and Kb*c == sp.Matrix(p); coords.append([int(x) for x in c])
poly = Polytope(coords); print('reflexive', poly.is_reflexive())
dual = poly.dual(); cy = dual.triangulate().get_cy(); print('h11, h21, chi =', cy.h11(), cy.h21(), cy.chi())
pts = np.array(cy.triangulation().points()); rays = {i: [int(x) for x in np.array(Kb.tolist(), dtype=int)[i]] for i in range(5)}
ray_of = {i: int(np.where((pts == np.array(v)).all(1))[0][0]) for i, v in rays.items()}
print('coordinate -> ray index:', ray_of, '| O7 x4 -> ray', ray_of[o7])
# clusters: points of the N-polytope interior to an edge; copies = l*(dual face) + 1
clusters = {}
for e in dual.faces(2):
    inner = [tuple(p) for p in e.interior_points()]
    if not inner: continue
    k = len(e.dual_face().interior_points()) + 1
    if k > 1:
        for p in inner: clusters[int(np.where((pts == np.array(p)).all(1))[0][0])] = k
print('clusters (ray -> copies):', clusters, '| extra classes', sum(k - 1 for k in clusters.values()), '| toric divisors', len(pts) - 1, '| h11 - (rays - 4) =', cy.h11() - (len(pts) - 1 - 4))
json.dump(dict(coords=coords, h11=int(cy.h11()), h21=int(cy.h21()), ray_of=ray_of, clusters=clusters), open('C65_f3bb_toric.json', 'w'))
