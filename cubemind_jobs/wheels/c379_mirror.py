"""C379 arm A: rebuild host P(7,2,12,6,3)[30] and its mirror from the weights (Newton polytope), check against C375_mirror.npz, compute GV invariants beyond degree 1."""
import itertools, json, numpy as np, warnings, sys, time; warnings.filterwarnings('ignore')
from cytools import Polytope, config; config.enable_experimental_features()
W = np.array([7, 2, 12, 6, 3]); D = 30
def newton_points():
    pts = [a for a in itertools.product(*[range(D//w + 1) for w in W]) if np.dot(a, W) == D]
    A = np.array(pts) - 1                                   # shift by (1,...,1): interior point -> origin
    # integer basis of {x in Z^5 : W.x = 0} via HNF of the kernel (LLL on [W*big | I])
    from fpylll import IntegerMatrix, LLL
    B = IntegerMatrix.from_matrix([[int(W[i])*10**6] + [1 if j == i else 0 for j in range(5)] for i in range(5)]); LLL.reduction(B)
    K = np.array([[B[i, j] for j in range(6)] for i in range(5)]); K = K[K[:, 0] == 0][:, 1:]   # 4 kernel vectors
    coords = np.linalg.lstsq(K.T.astype(float), A.T.astype(float), rcond=None)[0].T
    return np.rint(coords).astype(int), A, K
def build():
    c, A, K = newton_points(); assert np.allclose(c @ K, A), 'lattice map failed'
    P = Polytope(c); out = {}
    for name, poly in (('newton', P), ('dual', P.dual())):
        cy = poly.triangulate().get_cy(); out[name] = cy; print(name, 'h11', cy.h11(), 'h21', cy.h21(), 'chi', cy.chi(), flush=True)
    return out
if __name__ == '__main__':
    t = time.time(); cys = build(); print('%.0fs' % (time.time() - t))

def full_data(max_deg=3, out='cloud_runs/C379'):
    cys = build(); cy = [c for c in cys.values() if c.h11() >= 40][0]
    kap = cy.intersection_numbers(in_basis=True, format='dense'); c2 = cy.second_chern_class(in_basis=True)
    cone = cy.toric_kahler_cone(); H = np.array(cone.hyperplanes()); tip = np.array(cone.tip_of_stretched_cone(1.0))
    np.savez(out + '_mirror.npz', kap=kap, c2=c2, H=H, tip=tip); t = time.time()
    gv = cy.compute_gvs(max_deg=max_deg); Q, N = [], []
    for q, n in gv.dok.items() if hasattr(gv, 'dok') else gv.items():
        if n != 0: Q.append([int(x) for x in q]); N.append(int(n))
    json.dump(dict(Q=Q, N=N, max_deg=max_deg, seconds=round(time.time() - t)), open(out + '_gv_full.json', 'w'))
    deg1 = [(q, n) for q, n in zip(Q, N) if sum(abs(np.array(q) @ np.ones(len(q)))) and n]
    return dict(h11=cy.h11(), n_curves=len(Q), seconds=round(time.time() - t), N_values=sorted(set(N))[:10], tip_cone_min=float((H @ tip).min()))

def graded_gvs(max_deg=3, out='cloud_runs/C379'):
    """GVs graded by volume at (twice) the stretched-cone tip: the lines have the smallest volume there; max_deg in units of the smallest line volume"""
    cys = build(); cy = [c for c in cys.values() if c.h11() >= 40][0]
    kap = cy.intersection_numbers(in_basis=True, format='dense'); c2 = cy.second_chern_class(in_basis=True)
    cone = cy.toric_kahler_cone(); H = np.array(cone.hyperplanes()); tip = np.array(cone.tip_of_stretched_cone(1.0)); g = np.rint(2*tip).astype(int)
    if (H @ g).min() <= 0: g = np.ceil(2*tip).astype(int)
    mori = cy.toric_mori_cone(in_basis=True); gens = np.array(mori.extremal_rays()); lmin = int((gens @ g).min())
    np.savez(out + '_mirror.npz', kap=kap, c2=c2, H=H, tip=tip); t = time.time()
    gv = cy.compute_gvs(grading_vec=g, max_deg=max_deg*lmin)
    items = gv.dok.items() if hasattr(gv, 'dok') else gv.items()
    Q, N = zip(*[([int(x) for x in q], int(n)) for q, n in items if n != 0]) if items else ([], [])
    json.dump(dict(Q=list(Q), N=list(N), grading=g.tolist(), max_deg=max_deg, line_volume=lmin, seconds=round(time.time() - t)), open(out + '_gv_full.json', 'w'))
    vols = sorted(set(int(np.dot(q, g)) for q in Q)); return dict(n_curves=len(Q), seconds=round(time.time() - t), volumes=vols[:10], line_volume=lmin, N_values=sorted(set(N))[:12])
