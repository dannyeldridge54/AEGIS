"""Exact algebra at invertible points (Milnor rings, Yukawas, characters) with RAM caching; ranks mod p = 2^61 - 1 (exact over F_p)."""
import os
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
import itertools, random, functools
from fractions import Fraction as Fr
import sympy as sp
from . import interior as R
P = (1 << 61) - 1
W_ = (7, 2, 12, 6, 3); D = 30; N = 5

def modp(x):
    x = sp.Rational(x); return (int(x.p) % P) * pow(int(x.q) % P, P - 2, P) % P

def rank_modp(M):
    M = [row[:] for row in M]; r = 0; rows = len(M); cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], P - 2, P)
        M[r] = [v * inv % P for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % P for a, b in zip(M[i], M[r])]
        r += 1
    return r

def enumerate_points():
    opts = []
    for i in range(N):
        o = [(i, D // W_[i], None)] if D % W_[i] == 0 else []
        o += [(i, (D - W_[j]) // W_[i], j) for j in range(N) if j != i and (D - W_[j]) % W_[i] == 0 and (D - W_[j]) // W_[i] >= 2]
        opts.append(o)
    pts = []
    for combo in itertools.product(*opts):
        tgt = [c[2] for c in combo if c[2] is not None]
        if len(tgt) != len(set(tgt)): continue
        E = [[0] * N for _ in range(N)]
        for i, a, j in combo:
            E[i][i] = a
            if j is not None: E[i][j] = 1
        if sp.Matrix(E).det() != 0: pts.append([list(c) for c in combo])
    return pts

def spec_of(terms):
    y = sp.symbols('y1:6'); adj = {i: set() for i in range(N)}
    for i, a, j in terms:
        if j is not None: adj[i].add(j); adj[j].add(i)
    seen, spec = set(), []
    for s in range(N):
        if s in seen: continue
        st, comp = [s], []
        while st:
            u = st.pop()
            if u in seen: continue
            seen.add(u); comp.append(u); st += list(adj[u])
        comp.sort(); Wb = sum(y[i] ** a * (y[j] if j is not None else 1) for i, a, j in terms if i in comp)
        spec.append((Wb, tuple(y[i] for i in comp), tuple(W_[i] for i in comp)))
    return spec

_BLOCKS = {}
def block(Wb, vars_, w):
    k = (str(Wb), tuple(map(str, vars_)), w)
    if k not in _BLOCKS: _BLOCKS[k] = R.Block(Wb, vars_, w)      # RAM cache: one Groebner basis per block shape, shared by every point
    return _BLOCKS[k]

def point_scan(terms, seed=383):
    spec = spec_of(terms); blocks = [block(*b) for b in spec]
    allvars = [v for b in blocks for v in b.vars]; w = [x for b in blocks for x in b.w]
    rows = [list(m) for m in sp.Poly(sum(b[0] for b in spec), *allvars).monoms()]
    G, det = R.exponent_group(rows); GSL = [q for q in G if sum(q) % 1 == 0]
    Jel = tuple(Fr(x, D) % 1 for x in w); ordJ = len({tuple((k * x) % 1 for x in Jel) for k in range(D)})
    basis = R.full_basis(blocks, D); nb = len(basis); expo = [[x for e in c for x in e] for c in basis]
    inv = [i for i, c in enumerate(basis) if all(R.character(c, q, blocks) == 0 for q in GSL)]
    C = {c: [[0] * nb for _ in range(nb)] for c in inv}
    for c in inv:
        for a in range(nb):
            for b in range(a, nb):
                v = R.yukawa(blocks, basis[a], basis[b], basis[c])
                if v != 0: C[c][a][b] = C[c][b][a] = modp(v)
    rnd = random.Random(seed)
    def rank_on(idx, flux):
        if not idx or not flux: return 0, True
        rs = []
        for _ in range(2):
            f = {c: rnd.randrange(1, P) for c in flux}
            M = [[sum(f[c] * C[c][a][b] for c in flux) % P for b in idx] for a in idx]
            rs.append(rank_modp(M))
        return max(rs), rs[0] == rs[1]
    full, agree0 = rank_on(list(range(nb)), inv)
    lam = tuple(Fr(wi, 2) % 1 for wi in w)
    def keeps(q): return all(sum(Fr(a) * qi for a, qi in zip(r, q)) % 1 == 0 for r in rows)
    def sgn(q, e): return 1 if sum(Fr(a) * qi for a, qi in zip(e, q)) % 1 == 0 else -1
    invs, seen, agree = [], set(), [agree0]
    for q in itertools.product([Fr(0), Fr(1, 2)], repeat=len(w)):
        if not keeps(q): continue
        kq = min(q, tuple((a + b) % 1 for a, b in zip(q, lam)))
        if kq in seen or sum(q) % 1 != Fr(1, 2): seen.add(kq); continue
        seen.add(kq)
        minus = [i for i in range(nb) if sgn(q, expo[i]) == 1]          # parity of (2,1) direction = sign(m) * sign(Omega), sign(Omega) = -1
        fl = [c for c in inv if c in minus]
        r, ag = rank_on(minus, fl); agree.append(ag)
        invs.append(dict(flip=[str(v) for v, x in zip(allvars, q) if x], h21_minus_poly=len(minus), flux_dirs=len(fl), rank=r, massless=len(minus) - r))
    return dict(W=' + '.join(str(b[0]) for b in spec), G_max=len(G), det=det, G_SL=len(GSL), G_SL_mod_J=len(GSL) // ordJ, dim_R30=nb,
                h_inv=len(inv), rank=full, massless=nb - full, involutions=invs, draws_agree=all(agree))
