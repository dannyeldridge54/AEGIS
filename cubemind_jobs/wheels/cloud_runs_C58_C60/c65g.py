import json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
T = json.load(open('C65_f3bb_toric.json')); cy = Polytope(T['coords']).dual().triangulate().get_cy(); D = cy.polytope(); pts = np.array(cy.triangulation().points())
def minface(idx):
    for dim in range(0, 4):
        for f in D.faces(dim):
            fp = {tuple(p) for p in f.points()}
            if all(tuple(pts[i]) in fp for i in idx): return dim, f
    return 4, None
for a, b in ((7, 13), (13, 14), (14, 15), (15, 16), (8, 16), (5, 10), (5, 9)):
    dim, f = minface([a, b]); fd = f.dual_face() if f is not None else None
    lint = len(fd.interior_points()) if fd is not None else None
    kind = {1: 'irreducible, genus = l*(dual 2-face) = %s' % lint, 2: '%s disjoint P1' % (lint + 1 if lint is not None else '?'), 3: 'empty in X'}.get(dim, 'vertex?')
    print('D%d-D%d: min face dim %d -> %s' % (a, b, dim, kind))
