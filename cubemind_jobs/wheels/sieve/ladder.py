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
