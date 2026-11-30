"""C137 brane-tiling (dimer) superpotential solver, general for quivers whose superpotential loops are triangles.
Rules: (1) toric: every field in exactly one + term and one - term (two exact covers of the fields by triangles); (2) Euler on the torus: #terms = #fields - #nodes;
(3) faces: around every gauge node, link the incoming and outgoing field of each term passing through it; the links must form ONE closed cycle (the face).
Control (E21): the C^3/Z3 quiver (3 nodes, 3 arrows on each edge) must give W = eps_ijk X_i Y_j Z_k: masses from <Z_k> are (|v|, |v|, 0).
Then dP3 (18-field phase, C122): the unique tilings, and their Yukawa matrices."""
import itertools, numpy as np, json, sys
def triangles(arrows):
    """arrows: list of (name, tail, head). all directed triangles a->b->c->a as triples of arrow indices."""
    out = []
    for i, (_, t1, h1) in enumerate(arrows):
        for j, (_, t2, h2) in enumerate(arrows):
            if t2 != h1: continue
            for k, (_, t3, h3) in enumerate(arrows):
                if t3 == h2 and h3 == t1 and i < j and i < k: out.append((i, j, k))
    return out
def exact_covers(n, tris, limit=100000):
    by = {f: [t for t in tris if f in t] for f in range(n)}; sols = []
    def rec(used, chosen):
        if len(sols) >= limit: return
        free = [f for f in range(n) if f not in used]
        if not free: sols.append(tuple(sorted(chosen))); return
        f = min(free, key=lambda x: len(by[x]))
        for t in by[f]:
            if not any(x in used for x in t): rec(used | set(t), chosen + [t])
    rec(set(), []); return sols
def faces_ok(arrows, plus, minus, nodes):
    for v in nodes:
        links = {}
        for t in list(plus) + list(minus):
            for a in t:
                if arrows[a][2] == v:           # a enters v; the next arrow in the loop leaves v
                    b = [x for x in t if arrows[x][1] == v][0]; links.setdefault(a, []).append(b); links.setdefault(b, []).append(a)
        inc = [a for a in range(len(arrows)) if v in (arrows[a][1], arrows[a][2])]
        if any(len(links.get(a, [])) != 2 for a in inc): return False
        seen, stack = set(), [inc[0]]
        while stack:
            x = stack.pop()
            if x in seen: continue
            seen.add(x); stack += links[x]
        if len(seen) != len(inc): return False
    return True
def tilings(arrows, nodes):
    tris = triangles(arrows); C = exact_covers(len(arrows), tris); out = []; nt = len(arrows) - len(nodes)
    for p in C:
        if 2*len(p) != nt: continue
        for m in C:
            if set(p) & set(m) or len(m) != len(p): continue
            if faces_ok(arrows, p, m, nodes): out.append((p, m))
    return out, len(tris), len(C)
def control():
    arrows = [(f'X{i}', 0, 1) for i in range(3)] + [(f'Y{i}', 1, 2) for i in range(3)] + [(f'Z{i}', 2, 0) for i in range(3)]
    T, nt, nc = tilings(arrows, [0, 1, 2])
    # mass matrix of X-Y pairs from <Z_k>: coefficient of X_i Y_j Z_k (+1 / -1)
    pats = set()
    for p, m in T:
        rng = np.random.default_rng(0); v = rng.normal(size=3) + 1j*rng.normal(size=3); M = np.zeros((3, 3), complex)
        for sgn, terms in ((1, p), (-1, m)):
            for t in terms:
                x = [a for a in t if a < 3][0]; y = [a for a in t if 3 <= a < 6][0] - 3; z = [a for a in t if a >= 6][0] - 6; M[x, y] += sgn*v[z]
        s = np.sort(np.linalg.svd(M, compute_uv=False)); pats.add((round(s[0]/s[2], 6), round(s[1]/s[2], 6)))
    ok = len(T) > 0 and pats == {(0.0, 1.0)}
    return dict(tilings=len(T), triangles=nt, covers=nc, mass_patterns=sorted(pats), PASS=ok)
def dp3():
    arrows = []
    for i in (0, 1, 2):
        for j in (3, 4): arrows.append((f'a{i}{j}', i, j))
    for i in (0, 1, 2):
        for al in (0, 1): arrows.append((f'b{i}_{al}', 5, i))
    for j in (3, 4):
        for k in (0, 1, 2): arrows.append((f'c{j}_{k}', j, 5))
    T, nt, nc = tilings(arrows, [0, 1, 2, 3, 4, 5]); return arrows, T, nt, nc
def yukawa_from(arrows, p, m, vev):
    """SM assignment (C122): Q_L = c3_k (node 3 -> 5), Higgs H_i = a_i3, right quarks = b_i_al. Y[k, (i, al)] = sign x <H_i>."""
    idx = {a[0]: n for n, a in enumerate(arrows)}; Y = np.zeros((3, 6), complex)
    for sgn, terms in ((1, p), (-1, m)):
        for t in terms:
            names = [arrows[a][0] for a in t]
            c = [x for x in names if x.startswith('c3_')]; h = [x for x in names if x.startswith('a') and x.endswith('3')]; b = [x for x in names if x.startswith('b')]
            if c and h and b:
                k = int(c[0][-1]); i = int(h[0][1]); i2, al = int(b[0][1]), int(b[0][-1]); Y[k, 2*i2 + al] += sgn*vev[i]
    return Y
if __name__ == '__main__':
    c = control(); print('CONTROL C^3/Z3:', c)
    if not c['PASS']: sys.exit('control failed - no verdict')
    arrows, T, nt, nc = dp3(); print(f'dP3 18-field: {nt} triangles, {nc} exact covers, tilings passing the face rule: {len(T)}')
    rng = np.random.default_rng(3); pats = {}
    for p, m in T:
        rs = []
        for _ in range(20):
            v = rng.normal(size=3) + 1j*rng.normal(size=3); Y = yukawa_from(arrows, p, m, v)
            best = None
            for up in itertools.combinations(range(6), 3):
                dn = [x for x in range(6) if x not in up]
                su = np.sort(np.linalg.svd(Y[:, list(up)], compute_uv=False)); sd = np.sort(np.linalg.svd(Y[:, dn], compute_uv=False))
                if su[2] > 0 and sd[2] > 0:
                    key = (up, round(su[0]/su[2], 3), round(sd[0]/sd[2], 3))
                    best = key if best is None or key[1] + key[2] < best[1] + best[2] else best
            rs.append(best)
        pats.setdefault(str(sorted(set((r[1] == 0.0, r[2] == 0.0) for r in rs if r))), []).append((p, m))
    print('zero-mode pattern over random vevs (lightest up massless?, lightest down massless?):', {k: len(v) for k, v in pats.items()})
    p, m = T[0]
    print('example tiling: + terms', [[arrows[a][0] for a in t] for t in p]); print('                 - terms', [[arrows[a][0] for a in t] for t in m])
    json.dump(dict(control=c, n_tilings=len(T), example=dict(plus=[[arrows[a][0] for a in t] for t in p], minus=[[arrows[a][0] for a in t] for t in m]),
                   patterns={k: len(v) for k, v in pats.items()}), open('cloud_runs/C137_dimer.json', 'w'), indent=1, default=str)

def sm_yukawa_ranks(arrows, p, m, nodes, rng_seed=0):
    """every SM assignment (U3 node, U2 node; the rest U(1)s): up and down Yukawas need cubic terms Q_L x q_R x H, where Q_L joins U3-U2, q_R joins U3 to a U(1)
    node u (up) or d (down, u != d: hypercharge tells them apart only by their U(1) node), H joins U2 to a U(1) node. Rank of Y_u, Y_d for random vevs."""
    rng = np.random.default_rng(rng_seed); res = []
    for i3, i2 in itertools.permutations(nodes, 2):
        ones = [n for n in nodes if n not in (i3, i2)]
        QL = [a for a, (_, t, h) in enumerate(arrows) if {t, h} == {i3, i2}]
        if len(QL) != 3: continue
        for nu, nd in itertools.permutations(ones, 2):
            R = {}
            for which, node in (('u', nu), ('d', nd)):
                qr = [a for a, (_, t, h) in enumerate(arrows) if {t, h} == {i3, node}]
                Y = np.zeros((3, max(len(qr), 1)), complex); vev = {a: rng.normal() + 1j*rng.normal() for a in range(len(arrows))}
                for sgn, terms in ((1, p), (-1, m)):
                    for t in terms:
                        q = [a for a in t if a in QL]; r = [a for a in t if a in qr]; hh = [a for a in t if a not in QL and a not in qr]
                        if q and r and hh and {arrows[hh[0]][1], arrows[hh[0]][2]} & {i2}: Y[QL.index(q[0]), qr.index(r[0])] += sgn*vev[hh[0]]
                R[which] = (len(qr), int(np.linalg.matrix_rank(Y, tol=1e-9)))
            res.append(dict(U3=i3, U2=i2, up_node=nu, down_node=nd, n_uR=R['u'][0], rank_u=R['u'][1], n_dR=R['d'][0], rank_d=R['d'][1]))
    return res
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'sm':
    arrows, T, _, _ = dp3(); p, m = T[0]
    S = sm_yukawa_ranks(arrows, p, m, [0, 1, 2, 3, 4, 5])
    best = sorted(S, key=lambda s: -(min(s['rank_u'], 3) + min(s['rank_d'], 3)))
    print('SM assignments with 3 quark doublets:', len(S)); [print(' ', s) for s in best[:8]]
    print('max rank_u + rank_d:', max(min(s['rank_u'], 3) + min(s['rank_d'], 3) for s in S) if S else None)
    # are the 576 tilings one tiling relabelled? invariant: sorted singular values of the full 3x6 matrix for a fixed vev
    v = np.array([0.3 + 0.1j, 1.0, 2.2 - 0.4j]); inv = set(tuple(np.round(np.sort(np.linalg.svd(yukawa_from(arrows, pp, mm, v), compute_uv=False)), 8)) for pp, mm in T)
    print('distinct tilings up to relabelling (singular-value invariant):', len(inv))
