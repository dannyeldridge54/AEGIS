"""C357 the geometry ladder (Danny 18:37: one point at the centre, then line, triangle, square ... the evolution of geometry through numbers, with a string
through the centre and strings out to the edge). The host's toric polytope read from its single interior point outward: faces of each dimension and their
shapes; every lattice point = a string from the centre = a divisor of the host; the mirror polytope is the same ladder turned inside out
(faces of dimension d <-> faces of dimension 3 - d). Toggle: any weights/degree (any host). Teeth: the duality counts must match exactly."""
import json, os
from collections import Counter

def ladder(w=(7, 2, 12, 6, 3), d=30):
    from cytools import Polytope, config; config.enable_experimental_features()
    from sieve import toric as TO
    M, _ = TO.wp_polytope(w, d); out = {}
    for name, P in (('host', Polytope(M.tolist()).dual()), ('mirror', Polytope(M.tolist()))):
        out[name] = dict(centre=P.interior_points().tolist(), points=len(P.points()), strings_from_centre=len(P.points()) - 1,
                         faces={k: dict(count=len(P.faces(k)), shapes=dict(sorted(Counter(len(f.vertices()) for f in P.faces(k)).items()))) for k in range(4)})
    dual = all(out['host']['faces'][k]['count'] == out['mirror']['faces'][3 - k]['count'] for k in range(4))
    return dict(weights=list(w), degree=d, **out, inside_out_duality=dual)

def teeth():
    r = ladder((1, 1, 1, 1, 1), 5)   # the quintic: its polytope is a 4-simplex, its mirror's polar is too: 5 points, 10 lines, 10 triangles, 5 tetrahedra
    h = r['host']['faces']; ok = r['inside_out_duality'] and [h[k]['count'] for k in range(4)] == [5, 10, 10, 5]
    return ok, dict(quintic=[h[k]['count'] for k in range(4)], duality=r['inside_out_duality'])

if __name__ == '__main__':
    import sys
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    r = ladder(); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json.dump(r, open(os.path.join(H, 'cloud_runs', 'C357_ladder.json'), 'w'), indent=1); print(json.dumps(r, indent=1))

# ---- C371 (Danny 19:24): the rung below - every reflexive POLYGON (one centre point), found by search, not typed in
def polygons(box=2):
    """all lattice polygons with vertices in [-box, box]^2 whose only interior lattice point is the origin and every edge at lattice distance 1 (reflexive),
    up to GL(2, Z) (CYTools normal form). Expected: 16."""
    import itertools, numpy as np
    from scipy.spatial import ConvexHull
    from cytools import Polytope
    pts = [(x, y) for x in range(-box, box + 1) for y in range(-box, box + 1) if (x, y) != (0, 0)]; grid = [(x, y) for x in range(-2*box, 2*box + 1) for y in range(-2*box, 2*box + 1)]
    seen, found = set(), []
    for k in range(3, 7):
        for S in itertools.combinations(pts, k):
            A = np.array(S, float)
            try: h = ConvexHull(A)
            except Exception: continue
            if len(h.vertices) != k: continue
            if any(c >= -1e-9 for c in h.equations[:, 2]): continue   # the origin must be strictly inside
            P = Polytope([list(map(int, v)) for v in A[h.vertices]])
            if not P.is_reflexive(): continue
            nf = tuple(map(tuple, P.normal_form()))
            if nf in seen: continue
            seen.add(nf); found.append(dict(vertices=[list(map(int, v)) for v in A[h.vertices]], corners=k, points=len(P.points()), boundary=len(P.boundary_points())))
    return found

def polygon_teeth(found):
    """16 reflexive polygons; boundary points of a polygon and its dual add to 12 (the '12 theorem')"""
    from cytools import Polytope
    ok12 = all(len(Polytope(f['vertices']).boundary_points()) + len(Polytope(f['vertices']).dual().boundary_points()) == 12 for f in found)
    return len(found) == 16 and ok12, dict(count=len(found), twelve_rule=ok12)

# ---- C373 (Danny 19:40): climb the ladder - one weighted hypersurface per rung, its Calabi-Yau's Hodge numbers from the same tool
RUNGS = [('elliptic curve (CY1)', (1, 1, 1), 3), ('K3 surface (CY2)', (1, 1, 1, 1), 4), ('threefold (CY3): our host', (7, 2, 12, 6, 3), 30), ('fourfold (CY4)', (1, 1, 1, 1, 1, 1), 6)]
def rungs():
    from cytools import Polytope, config; config.enable_experimental_features()
    from sieve import toric as TO
    out = []
    for name, w, d in RUNGS:
        M, _ = TO.wp_polytope(w, d); P = Polytope(M.tolist()); N = P.dual(); r = dict(rung=name, weights=list(w), degree=d, dim=P.dim(), reflexive=P.is_reflexive(), points=len(N.points()))
        if P.dim() >= 3: r['h11'] = int(N.h11(lattice='N'))
        if P.dim() == 4: r['h21'] = int(N.h21(lattice='N'))
        if P.dim() == 5: r['h31'] = int(N.h31(lattice='N')); r['chi'] = int(N.chi(lattice='N'))
        out.append(r)
    return out
def rung_teeth():
    R = {r['rung'].split()[0]: r for r in rungs()}
    ok = R['elliptic']['reflexive'] and R['K3']['h11'] == 20 and (R['threefold']['h11'], R['threefold']['h21']) == (13, 49) and (R['fourfold']['h31'], R['fourfold']['chi']) == (426, 2610)
    return ok, {k: {x: v for x, v in r.items() if x in ('h11', 'h21', 'h31', 'chi', 'dim')} for k, r in R.items()}
