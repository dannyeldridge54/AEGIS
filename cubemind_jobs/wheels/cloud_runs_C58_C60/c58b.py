import itertools, json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); poly = Polytope(D['coords']); dual = poly.dual(); t = dual.triangulate(); cy = t.get_cy()
pts = dual.points_not_interior_to_facets(); print('rays (toric divisors, incl. origin row 0):', len(pts))
glsm = cy.glsm_charge_matrix(); print('GLSM charge matrix shape', glsm.shape)
basis = cy.divisor_basis(); print('divisor basis (indices of prime toric divisors):', basis)
kappa = cy.intersection_numbers(in_basis=False, format='dense') if True else None
print('kappa shape', np.array(kappa).shape)
c2 = cy.second_chern_class(in_basis=False); print('c2.D_i (toric):', [int(round(x)) for x in c2])
# which rays are the coordinate divisors x0..x4 (vertices) vs exceptional
verts = [tuple(v) for v in dual.vertices()]
lab = []
for i, p in enumerate(pts):
    lab.append('origin' if i == 0 else ('vertex' if tuple(p) in verts else 'exc'))
print('labels:', lab)
# triple self-intersections and Euler characteristics of each prime toric divisor: chi(D) = D^3 + c2.D  (CY: chi(D) = D^3 + c2.D)
K = np.array(kappa); n = K.shape[0]
info = []
for i in range(1, n):
    D3 = K[i, i, i]; chiD = D3 + c2[i - 1] if len(c2) == n - 1 else None
    info.append(dict(i=i, label=lab[i], point=[int(x) for x in pts[i]], D3=float(D3), c2D=float(c2[i - 1]) if len(c2) == n - 1 else None, chi=float(chiD) if chiD is not None else None))
for x in info: print(x)
json.dump(dict(labels=lab, points=[[int(v) for v in p] for p in pts], basis=[int(b) for b in basis], c2=[float(x) for x in c2], kappa=K.tolist(), divisors=info), open('C58_intersections.json', 'w'))
