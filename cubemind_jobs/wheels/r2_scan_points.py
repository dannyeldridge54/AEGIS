"""C382 — every invertible point of the lead host. Locked: field_tests/rules/PREREG_C382_ALL_INVERTIBLE_POINTS.md.
Brute-force enumeration of invertible exponent matrices for weights (7,2,12,6,3), d = 30; per point the C380 rank and the C381 involution table."""
import os
os.environ.setdefault("SYMPY_GROUND_TYPES", "python")
import json, itertools, random
from fractions import Fraction as Fr
import sympy as sp
import r2_interior as R

W_ = (7, 2, 12, 6, 3); D = 30; n = 5

def enumerate_points():
    opts = []
    for i in range(n):
        o = []
        if D % W_[i] == 0: o.append((i, D // W_[i], None))
        for j in range(n):
            if j != i and (D - W_[j]) % W_[i] == 0 and (D - W_[j]) // W_[i] >= 2: o.append((i, (D - W_[j]) // W_[i], j))
        opts.append(o)
    pts = []
    for combo in itertools.product(*opts):
        tgt = [c[2] for c in combo if c[2] is not None]
        if len(tgt) != len(set(tgt)): continue                      # each variable pointed to at most once
        E = [[0] * n for _ in range(n)]
        for i, a, j in combo:
            E[i][i] = a
            if j is not None: E[i][j] = 1
        if sp.Matrix(E).det() == 0: continue
        pts.append((combo, E))
    return pts

def blocks_of(combo):
    adj = {i: set() for i in range(n)}
    for i, a, j in combo:
        if j is not None: adj[i].add(j); adj[j].add(i)
    seen, comps = set(), []
    for i in range(n):
        if i in seen: continue
        st, c = [i], []
        while st:
            u = st.pop()
            if u in seen: continue
            seen.add(u); c.append(u); st += list(adj[u])
        comps.append(sorted(c))
    return comps

def spec_of(combo):
    y = sp.symbols('y1:6'); spec = []
    for comp in blocks_of(combo):
        Wb = sum(y[i] ** a * (y[j] if j is not None else 1) for i, a, j in combo if i in comp)
        spec.append((Wb, tuple(y[i] for i in comp), tuple(W_[i] for i in comp)))
    return spec

def point_analysis(spec):
    blocks, allvars, w, Wp, rows = R.setup(spec, D, 49)
    G, det = R.exponent_group(rows); GSL = [q for q in G if sum(q) % 1 == 0]
    Jel = tuple(Fr(x, D) % 1 for x in w); ordJ = len({tuple((k * x) % 1 for x in Jel) for k in range(D)})
    basis = R.full_basis(blocks, D); nb = len(basis)
    expo = [[x for e in c for x in e] for c in basis]
    inv = [i for i, c in enumerate(basis) if all(R.character(c, q, blocks) == 0 for q in GSL)]
    Cinv = {}
    for c in inv:
        M = sp.zeros(nb, nb)
        for a in range(nb):
            for b in range(a, nb):
                v = R.yukawa(blocks, basis[a], basis[b], basis[c])
                if v != 0: M[a, b] = v; M[b, a] = v
        Cinv[c] = M
    rnd = random.Random(382)
    def rank_on(idx, flux):
        if not idx or not flux: return 0
        best = 0
        for _ in range(3):
            M = sp.zeros(len(idx), len(idx))
            for c in flux: M += (sp.Integer(rnd.randint(1, 10**6)) + sp.I * rnd.randint(1, 10**6)) * Cinv[c].extract(idx, idx)
            best = max(best, int(M.rank()))
        return best
    full = rank_on(list(range(nb)), inv)
    lam = tuple(Fr(wi, 2) % 1 for wi in w)
    def keeps(q): return all(sum(Fr(a) * qi for a, qi in zip(r, q)) % 1 == 0 for r in rows)
    def sgn(q, e): return 1 if sum(Fr(a) * qi for a, qi in zip(e, q)) % 1 == 0 else -1
    invs, seen = [], set()
    for q in itertools.product([Fr(0), Fr(1, 2)], repeat=len(w)):
        if not keeps(q): continue
        key = min(q, tuple((a + b) % 1 for a, b in zip(q, lam)))
        if key in seen: continue
        seen.add(key)
        if sum(q) % 1 != Fr(1, 2): continue                     # O3/O7 only
        par = [sgn(q, e) * -1 for e in expo]
        minus = [i for i in range(nb) if par[i] == -1]; fl = [c for c in inv if par[c] == -1]
        r = rank_on(minus, fl)
        flips = [str(v) for v, x in zip(allvars, q) if x]
        invs.append(dict(flip=flips, h21_minus_poly=len(minus), flux_dirs=len(fl), rank=r, massless=len(minus) - r))
    return dict(G_max=len(G), det=det, G_SL=len(GSL), G_SL_mod_J=len(GSL) // ordJ, dim_R30=nb, h_inv=len(inv), rank_no_orientifold=full,
                massless_no_orientifold=nb - full, involutions=invs)

if __name__ == '__main__':
    pts = enumerate_points(); out = []
    print('points found', len(pts), flush=True)
    for combo, E in pts:
        spec = spec_of(combo); poly = ' + '.join(str(b[0]) for b in spec)
        r = point_analysis(spec); r['W'] = poly; out.append(r); print(json.dumps(r), flush=True)
    p1 = [r for r in out if 'y2**15' in r['W'] and 'y5**10' in r['W'] and 'y4**5' in r['W']]
    teeth = bool(p1) and p1[0]['rank_no_orientifold'] == 35 and sorted(x['rank'] for x in p1[0]['involutions']) == [27, 32]
    print('teeth P1 reproduces C380/C381:', teeth)
    json.dump(dict(teeth=teeth, points=out), open('cloud_runs/C382_points.json', 'w'), indent=1)
