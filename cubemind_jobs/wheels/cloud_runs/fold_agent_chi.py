"""Fold agent, part A: Euler characteristics of quasi-smooth weighted surfaces, two independent ways.
Method J (Griffiths-Steenbrink): chi = 3 + sum_q dim R_{(q+1)d - sum w}, R = Jacobian ring of a generic member (mod-p ranks).
Method O (orbifold Gauss-Bonnet): chi = (d/prod w)(e2 - d e1 + d^2) + sum_p (1 - 1/|G_p|), well-formed, isolated points only.
"""
import itertools, random, math, json
from fractions import Fraction as F
P = 1000003
def monos(w, deg):
    n = len(w); out = []
    def rec(i, rem, cur):
        if i == n - 1:
            if rem % w[i] == 0: out.append(tuple(cur + [rem // w[i]]))
            return
        for e in range(rem // w[i] + 1): rec(i + 1, rem - e * w[i], cur + [e])
    if deg >= 0: rec(0, deg, [])
    return out
def rank_mod(rows, ncols):
    rows = [dict(r) for r in rows if r]; rank = 0; piv = {}
    M = [r for r in rows]
    basis = []  # list of (pivot col, row dict)
    for r in M:
        r = dict(r)
        for pc, br in basis:
            if pc in r and r[pc]:
                c = r[pc]
                for k, v in br.items(): r[k] = (r.get(k, 0) - c * v) % P
                r = {k: v for k, v in r.items() if v}
        if r:
            pc = min(r); inv = pow(r[pc], P - 2, P)
            r = {k: v * inv % P for k, v in r.items()}
            # reduce existing basis rows
            nb = []
            for qc, qr in basis:
                if pc in qr and qr[pc]:
                    c = qr[pc]
                    for k, v in r.items(): qr[k] = (qr.get(k, 0) - c * v) % P
                    qr = {k: v for k, v in qr.items() if v}
                nb.append((qc, qr))
            basis = nb + [(pc, r)]
    return len(basis)
def generic_poly(w, d, allowed=lambda m: True, seed=1):
    rnd = random.Random(seed)
    return {m: rnd.randrange(1, P) for m in monos(w, d) if allowed(m)}
def deriv(f, i):
    out = {}
    for m, c in f.items():
        if m[i]:
            mm = list(m); mm[i] -= 1; out[tuple(mm)] = (out.get(tuple(mm), 0) + c * m[i]) % P
    return out
def jac_dim(f, w, deg):
    if deg < 0: return 0
    basis = monos(w, deg); idx = {m: k for k, m in enumerate(basis)}
    rows = []
    for i in range(len(w)):
        g = deriv(f, i); dg = sum(a * b for a, b in zip(next(iter(g)), w)) if g else None
        if not g: continue
        for m in monos(w, deg - dg):
            r = {}
            for mg, c in g.items():
                key = tuple(a + b for a, b in zip(m, mg)); r[idx[key]] = (r.get(idx[key], 0) + c) % P
            rows.append(r)
    return len(basis) - rank_mod(rows, len(basis))
def chi_J(f, w, d):
    s = sum(w); dims = [jac_dim(f, w, (q + 1) * d - s) for q in range(3)]
    return 3 + sum(dims), dims
def chi_O(w, d, points):
    e1 = sum(w); e2 = sum(a * b for a, b in itertools.combinations(w, 2))
    return F(d, math.prod(w)) * (e2 - d * e1 + d * d) + sum(1 - F(1, g) for g in points)

out = {'validation': {}}
cases = [('quartic K3 in P3', (1, 1, 1, 1), 4, [], 24),
         ('sextic K3 in P(1,1,1,3)', (1, 1, 1, 3), 6, [], 24),
         ('P(1,1,4,6)[12], one A1 (24 - 1)', (1, 1, 4, 6), 12, [2], 23),
         ('quintic surface in P3 (chi = 55)', (1, 1, 1, 1), 5, [], 55)]
for name, w, d, pts, exp in cases:
    f = generic_poly(w, d); cj, dims = chi_J(f, w, d); co = chi_O(w, d, pts)
    out['validation'][name] = dict(chi_J=cj, jac_dims=dims, chi_O=str(co), expected=exp, ok=(cj == exp and co == exp))

# D0 = {x0=0} on X: degree 60 in P(16,12,15,6) == degree 10 in P(8,2,5,1) (y1=x1^3, y3=x3^2); singular points Z8 (x1 vertex) + one A1.
w0, d0 = (8, 2, 5, 1), 10
f0 = generic_poly(w0, d0); cj0, dims0 = chi_J(f0, w0, d0); co0 = chi_O(w0, d0, [8, 2])
# D3 = {x3=0}: degree 60 in P(11,16,12,6), generic sigma-even member (x0 exponent even) == degree 30 in P(11,8,6,3) (y0=x0^2).
w3, d3 = (11, 8, 6, 3), 30
f3 = generic_poly(w3, d3); cj3, dims3 = chi_J(f3, w3, d3); co3 = chi_O(w3, d3, [11, 8, 2, 3, 3, 3, 3, 3])
out['D0'] = dict(model='P(8,2,5,1)[10]', chi_J=cj0, jac_dims=dims0, chi_O=str(co0), sing_points='Z8 (1/8)(1,5) + A1')
out['D3'] = dict(model='P(11,8,6,3)[30]', chi_J=cj3, jac_dims=dims3, chi_O=str(co3), sing_points='Z11 (1/11)(1,6), Z8 (1/8)(1,1), A1, 5 x (1/3)(1,1)')
# list singular points of the normalized surfaces directly (vertices / edges of the weighted P3 meeting the surface)
def sing_report(f, w, d):
    rep = []
    for k in (1, 2):
        for I in itertools.combinations(range(4), k):
            g = math.gcd(*[w[i] for i in I]) if k > 1 else w[I[0]]
            if g == 1: continue
            # is the stratum met?  vertex: no pure power; edge: count points of f restricted
            fI = {m: c for m, c in f.items() if all(m[j] == 0 for j in range(4) if j not in I)}
            rep.append(dict(stratum=[i for i in I], order=g, restricted_monomials=[list(m) for m in fI]))
    return rep
out['D0']['strata'] = sing_report(f0, w0, d0); out['D3']['strata'] = sing_report(f3, w3, d3)

# h21 parity on X: Jacobian ring of W at degree 60 split by x0 parity (generic sigma-even W)
wX, dX = (11, 16, 12, 15, 6), 60
W = generic_poly(wX, dX, allowed=lambda m: m[0] % 2 == 0, seed=7)
def jac_dim_parity(f, w, deg, parity):
    basis = [m for m in monos(w, deg)]; idx = {m: k for k, m in enumerate(basis)}
    rows = []
    for i in range(len(w)):
        g = deriv(f, i)
        if not g: continue
        dg = sum(a * b for a, b in zip(next(iter(g)), w))
        for m in monos(w, deg - dg):
            r = {}
            for mg, c in g.items():
                key = tuple(a + b for a, b in zip(m, mg)); r[idx[key]] = (r.get(idx[key], 0) + c) % P
            rows.append(r)
    # split by x0-parity of monomials (derivative rows are homogeneous in parity because W is even)
    sel = [k for k, m in enumerate(basis) if m[0] % 2 == parity]
    sub = [{k: v for k, v in r.items()} for r in rows if r and all(basis[k][0] % 2 == parity for k in r)]
    return len(sel) - rank_mod(sub, len(basis))
he = jac_dim_parity(W, wX, dX, 0); ho = jac_dim_parity(W, wX, dX, 1)
out['X_jacobian_deg60'] = dict(even_x0=he, odd_x0=ho, total=he + ho, h21=16,
                               note='even-x0 deformations pair with odd (2,1)-forms (Omega contains dx0): h21_- >= even count')
json.dump(out, open('/home/claude/wheels/cloud_runs/FOLD_AGENT_chi.json', 'w'), indent=1)
for k, v in out['validation'].items(): print(k, v)
print('D0', cj0, dims0, co0); print('D3', cj3, dims3, co3); print('Jac60', he, ho)
