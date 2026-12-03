"""A2 count for the lead LG model  W = y1^4 y2 + y2^15 + y3^2 y4 + y4^5 + y5^10,
weights (7,2,12,6,3), degree 30  (WP4[7,2,12,6,3][30]),  orbifold Z30 = <J>,  O7: y3 -> -y3.

(1) polynomial complex-structure moduli = dim of degree-30 monomials modulo the degree-30 part of the Jacobian ideal
    (= modulo infinitesimal weighted reparametrisations y_i -> y_i + p_i(y), deg p_i = w_i), done by explicit integer linear algebra;
    cross-checked against a Groebner standard-monomial basis of the Jacobian ring.
(2) Vafa / Intriligator-Vafa (= Krawitz FJRW) state space of W/Z30: sector h = J^k, theta_i = {k q_i}; states = Jac(W|Fix h) monomials m
    with J-invariance  sum_{i fixed} (a_i + 1) q_i in Z;  (c,c) charges
       q_L = sum_{moved} (theta_i - 1/2) + sum_{moved} (1/2 - q_i) + q(m),   q_R = -sum_{moved}(theta_i - 1/2) + sum_{moved}(1/2 - q_i) + q(m).
    h21 = #(1,1), h11 = #(1,2).  Control: Fermat quintic -> (101, 1).
Run: python3 count.py
"""
import itertools
from fractions import Fraction as Fr
import sympy as sp

W_EXP = [(4, 1, 0, 0, 0), (0, 15, 0, 0, 0), (0, 0, 2, 1, 0), (0, 0, 0, 5, 0), (0, 0, 0, 0, 10)]
WTS, D = (7, 2, 12, 6, 3), 30
SIG = 2                                                     # O7 flips y3


def monos(wts, deg):
    n = len(wts); out = []
    def rec(i, left, cur):
        if i == n - 1:
            if left % wts[i] == 0: out.append(tuple(cur + [left // wts[i]]))
            return
        for a in range(left // wts[i] + 1): rec(i + 1, left - a * wts[i], cur + [a])
    rec(0, deg, []); return out


def jac_ring_degree_count(wexp, wts, deg):
    """#monomials of degree deg minus rank of {m * dW/dy_i : deg m = deg - (D - w_i)}  (exact, over Q)"""
    n = len(wts); base = monos(wts, deg); idx = {m: k for k, m in enumerate(base)}; rows = []
    dW = []
    for i in range(n):                                       # dW/dy_i as {exponent: coeff}
        t = {}
        for e in wexp:
            if e[i] > 0:
                f = list(e); f[i] -= 1; t[tuple(f)] = t.get(tuple(f), 0) + e[i]
        dW.append(t)
    for i in range(n):
        dd = sum(wts[j] * next(iter(dW[i]))[j] for j in range(n)) if dW[i] else None
        if dd is None or deg - dd < 0: continue
        for m in monos(wts, deg - dd):
            r = {}
            for e, c in dW[i].items():
                k = idx[tuple(a + b for a, b in zip(m, e))]; r[k] = r.get(k, 0) + c
            rows.append(r)
    if not rows: return len(base), len(base), 0, base
    M = sp.zeros(len(rows), len(base))
    for a, r in enumerate(rows):
        for k, c in r.items(): M[a, k] = c
    rk = M.rank()
    return len(base) - rk, len(base), rk, base


def block_jac_basis(block_exp, wts, deg):
    """Groebner standard monomials of Jac(W); enumerated up to the socle degree sum(D - 2 w_i); size checked = Milnor number prod(D/w_i - 1)"""
    nvar = len(wts); y = sp.symbols(f'z1:{nvar + 1}')
    W = sum(sp.prod([v ** a for v, a in zip(y, e)]) for e in block_exp)
    G = sp.groebner([sp.diff(W, v) for v in y], *y, order='grevlex')
    lead = [sp.Poly(g, *y).monoms(order='grevlex')[0] for g in G.exprs]
    top = sum(deg - 2 * w for w in wts); out = []
    for dd in range(top + 1):
        out += [e for e in monos(wts, dd) if not any(all(a >= b for a, b in zip(e, L)) for L in lead)]
    mu = 1
    for w in wts: mu *= Fr(deg, w) - 1
    assert len(out) == mu, ('Milnor number mismatch', len(out), mu)
    return out


def restrict(wexp, fixed):
    return [e for e in wexp if all(e[i] == 0 for i in range(len(e)) if i not in fixed)]


def jac_basis_fixed(wexp, n, fixed):
    """monomial basis of Jac(W|Fix) on the fixed variables (Groebner standard monomials)"""
    if not fixed: return [()]
    Wf = restrict(wexp, fixed)
    sub = [tuple(e[i] for i in fixed) for e in Wf]
    # nondegeneracy: W|Fix must have an isolated singularity (checked: basis finite)
    return block_jac_basis(sub, [WTS_CUR[i] for i in fixed], D_CUR)


WTS_CUR, D_CUR = None, None
def vafa(wexp, wts, deg, sig=None):
    global WTS_CUR, D_CUR; WTS_CUR, D_CUR = wts, deg
    n = len(wts); q = [Fr(w, deg) for w in wts]
    h = {}; per_sector = {}
    for k in range(deg):
        th = [(k * qi) % 1 for qi in q]
        fixed = [i for i in range(n) if th[i] == 0]; moved = [i for i in range(n) if th[i] != 0]
        base = sum((1 - 2 * q[i]) / 2 for i in moved)
        shift = sum(th[i] - Fr(1, 2) for i in moved)
        for m in jac_basis_fixed(wexp, n, fixed):
            if sum((a + 1) * q[i] for a, i in zip(m, fixed)) % 1 != 0: continue
            qm = sum(a * q[i] for a, i in zip(m, fixed))
            ch = (base + shift + qm, base - shift + qm)
            h[ch] = h.get(ch, 0) + 1
            if ch == (1, 1):
                full = [0] * n
                for a, i in zip(m, fixed): full[i] = a
                per_sector.setdefault(k, []).append((tuple(full), moved))
    return h, per_sector


if __name__ == '__main__':
    # ---- control: Fermat quintic
    hq, _ = vafa([tuple(5 if j == i else 0 for j in range(5)) for i in range(5)], (1,) * 5, 5)
    pq = jac_ring_degree_count([tuple(5 if j == i else 0 for j in range(5)) for i in range(5)], (1,) * 5, 5)[0]
    print(f'control quintic: polynomial {pq}, Vafa h21 {hq.get((1, 1), 0)}, h11 {hq.get((1, 2), 0)}  (expect 101, 101, 1)')

    # ---- (1) polynomial moduli of the lead model
    tot, nb, rk, _ = jac_ring_degree_count(W_EXP, WTS, D)
    print(f'degree-30 monomials: {nb};  rank of Jacobian-ideal part (= reparametrisations): {rk};  polynomial moduli: {tot}')
    # parity split: count standard monomials of the Jacobian ring in degree 30 by y3-parity
    hv, sect = vafa(W_EXP, WTS, D)
    unt = sect.get(0, [])
    ev = sum(1 for m, _ in unt if m[SIG] % 2 == 0)
    print(f'untwisted (1,1) from Vafa sector 0: {len(unt)}  (sigma-even {ev}, sigma-odd {len(unt) - ev})')
    tw = {k: v for k, v in sect.items() if k != 0}
    ntw = sum(len(v) for v in tw.values())
    # O7 parity of a sector state m * prod_{fixed} dy_i |moved>: sigma flips y3 and dy3; sigma does not act on moved variables here.
    # untwisted modulus m (all fixed) kept iff m even in y3  <=>  (a3 + 1) odd;  same rule for every sector
    kept = sum(1 for v in tw.values() for m, moved in v if (m[SIG] + (SIG not in moved)) % 2 == 1)
    print(f'twisted kept by the O7 (same parity class as the sigma-even polynomial moduli): {kept} of {sum(len(v) for v in tw.values())}')
    print(f'twisted (1,1): {ntw}  by sector: ' + ', '.join(f'{k}: ' + ' '.join('y^' + ''.join(map(str, m)) for m, _ in v) for k, v in sorted(tw.items())))
    h21, h11 = hv.get((1, 1), 0), hv.get((1, 2), 0)
    print(f'Vafa: h21 = {h21}, h11 = {h11}, chi = {2 * (h11 - h21)}')
    print(f'check: polynomial {tot} + twisted {ntw} = {tot + ntw}  vs h21 49 -> {"OK" if tot + ntw == 49 == h21 else "MISMATCH"}')
    print('full (c,c) Hodge table (q_L,q_R): count ->', {f'({a},{b})': c for (a, b), c in sorted(hv.items())})
