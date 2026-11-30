"""C67a: automatic fold-wheel inputs for a fold (weights, d, O7 coordinate).
clusters: Batyrev 2-face rule (validated: 467f, f3bb). pairing: along the dual edge of each cluster, the O7 exponent e_o7 is linear in the
edge position j; a sigma-even W keeps only even e_o7, so if the step is odd the edge polynomial is a polynomial in t^2 and sigma (t -> -t)
swaps the k roots in k//2 pairs (k even); if the step is even, sigma fixes every copy. h11_- = number of swapped pairs.
h21_+-: Jacobian ring at degree d split by the parity of x_o7 (C53 convention: even deformations pair with odd (2,1)-forms)."""
import itertools, json, sys, numpy as np, sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp
from cytools import Polytope, config
config.enable_experimental_features()
def inputs(w, d, o7c, jac=True):
    mons = [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
    P = np.array(mons) - 1; Dm, U, V = smith_normal_decomp(sp.Matrix([w])); Kb = sp.Matrix(V)[:, 1:]
    pinv = (Kb.T*Kb).inv()*Kb.T; coords = [[int(x) for x in pinv*sp.Matrix(p)] for p in P]
    poly = Polytope(coords); cy = poly.dual().triangulate().get_cy(); D = cy.polytope(); pts = np.array(cy.triangulation().points())
    Kn = np.array(Kb.tolist(), dtype=int); ray_of = {i: int(np.where((pts == Kn[i]).all(1))[0][0]) for i in range(5)}
    cmap = {tuple(c): mons[i] for i, c in enumerate(coords)}
    clusters, pairing = {}, {}
    for f in D.faces(2):
        inner = [tuple(p) for p in f.interior_points()]
        if not inner: continue
        fd = f.dual_face(); k = len(fd.interior_points()) + 1
        if k < 2: continue
        ep = sorted([tuple(p) for p in fd.points()]); v0, v1 = np.array(ep[0]), np.array(ep[-1]); step = (v1 - v0)//(len(ep) - 1)
        e = [cmap[tuple(v0 + j*step)][o7c] if tuple(v0 + j*step) in cmap else None for j in range(len(ep))]
        de = (e[1] - e[0]) if None not in e[:2] else None
        swap = (de is not None and de % 2 == 1)
        for p in inner:
            hit = np.where((pts == np.array(p)).all(1))[0]
            if len(hit): clusters[int(hit[0])] = k; pairing[int(hit[0])] = 'swap' if swap else 'fixed'
    h11m = sum(k//2 for r, k in clusters.items() if pairing[r] == 'swap')
    out = dict(coords=coords, h11=int(cy.h11()), h21=int(cy.h21()), o7_ray=ray_of[o7c], clusters=clusters, pairing=pairing, h11_minus=h11m,
               nontoric_check=int(cy.h11() - (len(pts) - 1 - 4)) == sum(k - 1 for k in clusters.values()))
    if jac:
        src = open('/home/claude/wheels/cloud_runs/fold_agent_chi.py').read(); exec(src.split("out = {'validation': {}}")[0], globals())
        fn = src[src.index('def jac_dim_parity'):src.index('he = jac_dim_parity')]; exec(fn, globals())
        Wp = generic_poly(tuple(w), d, allowed=lambda m: m[o7c] % 2 == 0, seed=7)
        he = jac_dim_parity(Wp, tuple(w), d, 0); ho = jac_dim_parity(Wp, tuple(w), d, 1); out.update(h21_minus=he, h21_plus=ho, h21_poly=he + ho)
    return out
if __name__ == '__main__':
    # validation on f3bb (C65: clusters {21,25,26,27,28: 2}, swap, h11_- 5, h21_- 14)
    r = inputs((25, 10, 9, 11, 55), 110, 4); print({k: v for k, v in r.items() if k != 'coords'})
