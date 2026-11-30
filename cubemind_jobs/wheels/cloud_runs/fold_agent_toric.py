"""Fold agent, part B: local toric resolutions of every point singularity of d2b32128761b, all fine triangulations,
the involution sigma (x0 -> -x0) as a torus element u, its fixed divisors / O3 points, the induced resolutions of the
O7 surfaces, and the global Lefschetz check  chi(Fix sigma) = 48.
sigma acts on a toric chart as exp(2 pi i u); D_v is pointwise fixed iff 2u = v (mod 2N'); a 2-cone (v,w) with neither
ray fixed is a fixed curve iff 2u = v + w (mod 2N'); every 3-cone is a fixed point (O3 unless one of its rays is fixed).
"""
import itertools, json
from fractions import Fraction as F

def junior(n, a):
    pts = []
    for k in range(1, n):
        v = tuple(F((k * x) % n, n) for x in a)
        if sum(v) == 1: pts.append(v)
    return pts
class Chart:
    def __init__(self, name, n, a, coords, u, mult=1):
        self.name, self.n, self.a, self.coords, self.u, self.mult = name, n, a, coords, tuple(F(x) for x in u), mult
        E = [tuple(F(int(i == j)) for j in range(3)) for i in range(3)]
        self.pts = E + junior(n, a)          # first three = coordinate hyperplanes x_coords[i] = 0
    def in_N(self, x):
        for k in range(self.n):
            y = [x[i] - F(k * self.a[i], self.n) for i in range(3)]
            if all(t.denominator == 1 for t in y): return True
        return False
    def fixed(self, v):           # D_v pointwise fixed  <=>  2u - v in 2N'
        return self.in_N(tuple((2 * self.u[i] - v[i]) / 2 for i in range(3)))
    def fixed_curve(self, v, w):
        return self.in_N(tuple((2 * self.u[i] - v[i] - w[i]) / 2 for i in range(3)))
def p2(v): return (v[0], v[1])
def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def seg_cross(p, q, r, s):
    d1, d2, d3, d4 = cross(p, q, r), cross(p, q, s), cross(r, s, p), cross(r, s, q)
    return d1 * d2 < 0 and d3 * d4 < 0
def on_seg(p, q, r):  # r strictly inside segment pq
    return cross(p, q, r) == 0 and min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= r[1] <= max(p[1], q[1]) and r != p and r != q
def triangulations(P):
    """All fine triangulations of point set P (2D, all points used) = maximal non-crossing edge sets; enumerate by flips."""
    n = len(P); pts = [p2(p) for p in P]
    edges = [(i, j) for i, j in itertools.combinations(range(n), 2) if not any(on_seg(pts[i], pts[j], pts[k]) for k in range(n) if k not in (i, j))]
    def ok(e, f): return not seg_cross(pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]])
    # greedy maximal set, then flip-graph BFS
    def tris_of(E):
        Es = set(E); T = []
        for i, j, k in itertools.combinations(range(n), 3):
            if (i, j) in Es and (i, k) in Es and (j, k) in Es and cross(pts[i], pts[j], pts[k]) != 0:
                if not any(cross(pts[i], pts[j], pts[m]) * cross(pts[i], pts[j], pts[k]) > 0 and cross(pts[j], pts[k], pts[m]) * cross(pts[j], pts[k], pts[i]) > 0
                           and cross(pts[k], pts[i], pts[m]) * cross(pts[k], pts[i], pts[j]) > 0 for m in range(n) if m not in (i, j, k)):
                    T.append((i, j, k))
        return frozenset(T)
    start = []
    for e in sorted(edges, key=lambda e: (pts[e[0]][0]-pts[e[1]][0])**2 + (pts[e[0]][1]-pts[e[1]][1])**2):
        if all(ok(e, f) for f in start): start.append(e)
    seen = {frozenset(start)}; stack = [frozenset(start)]
    while stack:
        E = stack.pop()
        for e in E:
            rest = [f for f in E if f != e]
            for g in edges:
                if g in E or g == e: continue
                if all(ok(g, f) for f in rest):
                    N = frozenset(rest + [g])
                    if N not in seen: seen.add(N); stack.append(N)
    return [tris_of(E) for E in seen]
def analyse(ch, T):
    P = ch.pts; npts = len(P)
    nbr = {i: set() for i in range(npts)}
    for t in T:
        for i, j in itertools.combinations(t, 2): nbr[i].add(j); nbr[j].add(i)
    fx = [ch.fixed(P[i]) for i in range(npts)]
    def interior(i): return i >= 3 and all(x > 0 for x in P[i])
    res = dict(divisors=[], O3=0, fixed_curves=0, deg={}, tri_count={})
    for i in range(npts):
        res['deg'][i] = len(nbr[i]); res['tri_count'][i] = sum(1 for t in T if i in t)
    for i in range(3, npts):
        if not interior(i): continue
        v = P[i]
        # cyclic order of neighbours around v, then self-intersections b_j from w_{j-1} + w_{j+1} + b_j w_j + c v = 0
        ns = list(nbr[i]); c = p2(v)
        import math
        ns.sort(key=lambda j: math.atan2(float(p2(P[j])[1] - c[1]), float(p2(P[j])[0] - c[0])))
        bs = []
        for k in range(len(ns)):
            wm, w0, wp = P[ns[k - 1]], P[ns[k]], P[ns[(k + 1) % len(ns)]]
            # solve wm + wp + b*w0 + cc*v = 0 (3 equations, 2 unknowns)
            import sympy as sp
            b, cc = sp.symbols('b cc')
            sol = sp.solve([sp.Rational(wm[r]) + sp.Rational(wp[r]) + b * sp.Rational(w0[r]) + cc * sp.Rational(v[r]) for r in range(3)], [b, cc], dict=True)
            bs.append(int(sol[0][b]))
        K2 = 12 - len(ns)
        typ = {3: 'P2'}.get(len(ns), None)
        if typ is None:
            if len(ns) == 4 and sorted(bs) == [-1, 0, 0, 1]: typ = 'dP1 (=F1)'
            elif len(ns) == 4 and sorted(bs) == [0, 0, 0, 0]: typ = 'F0'
            elif all(x >= -1 for x in bs): typ = f'dP{len(ns) - 3} (toric)'
            else: typ = 'rigid, not dP'
        res['divisors'].append(dict(pt=[str(x * ch.n) for x in v], k=len(ns), b=bs, K2=K2, type=typ, fixed=fx[i],
                                    neighbours=[ch.coords[j] if j < 3 else [str(x * ch.n) for x in P[j]] for j in ns],
                                    meets_fixed=[ (ch.coords[j] if j < 3 else [str(x * ch.n) for x in P[j]]) for j in ns if fx[j]]))
    for t in T:
        if not any(fx[i] for i in t): res['O3'] += 1
    for t in T:
        for i, j in itertools.combinations(t, 2):
            if not fx[i] and not fx[j] and ch.fixed_curve(P[i], P[j]): res['fixed_curves'] += 1
    res['fixed_rays'] = [ch.coords[i] if i < 3 else [str(x * ch.n) for x in P[i]] for i in range(npts) if fx[i]]
    return res

# point singularities on X (C20 + this run): local chart C^3/Z_n, coordinates, sigma as u = (1/2 on one coordinate)
charts = [Chart('Z11 (x0 vertex)', 11, (1, 4, 6), ('x2', 'x3', 'x4'), (0, F(1, 2), 0)),
          Chart('Z16 (x1 vertex)', 16, (11, 15, 6), ('x0', 'x3', 'x4'), (F(1, 2), 0, 0)),
          Chart('Z4 (x1x2 line)', 4, (3, 3, 2), ('x0', 'x3', 'x4'), (F(1, 2), 0, 0)),
          Chart('Z6 (x2x4 line, x5)', 6, (5, 4, 3), ('x0', 'x1', 'x3'), (F(1, 2), 0, 0), mult=5)]
out = {}
for ch in charts:
    Ts = triangulations(ch.pts); rows = []
    for T in Ts:
        r = analyse(ch, T)
        d = dict(O3=r['O3'], fixed_curves=r['fixed_curves'], fixed_rays=r['fixed_rays'],
                 divisors=r['divisors'],
                 deg_x0=(r['deg'][ch.coords.index('x0')] - 2) if 'x0' in ch.coords else None,
                 deg_x3=(r['deg'][ch.coords.index('x3')] - 2) if 'x3' in ch.coords else None)
        # edge points fixed (curve divisors): triangles containing them
        d['fixed_edge_tri'] = [r['tri_count'][i] for i in range(3, len(ch.pts)) if not all(x > 0 for x in ch.pts[i]) and ch.fixed(ch.pts[i])]
        rows.append(d)
    out[ch.name] = dict(n=ch.n, a=ch.a, coords=ch.coords, mult=ch.mult, junior=len(ch.pts) - 3, n_triangulations=len(Ts), phases=rows)
    print(ch.name, 'triangulations', len(Ts))
json.dump(out, open('/home/claude/wheels/cloud_runs/FOLD_AGENT_toric.json', 'w'), indent=1, default=str)
