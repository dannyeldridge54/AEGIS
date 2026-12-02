"""C398 weight-only pattern screen: can a symmetric (Fermat-type / invertible) point of P(w)[d] carry an ISD flux with W0 != 0?
Omega's Galois partners u in (Z/d)^* have Hodge degree sum_i <u q_i> (q = w/d); forbidden set = degrees 1 (3,0) and 3 (1,2);
W0 != 0 possible iff that set is an index-2 subgroup (CM type induced from an imaginary quadratic field). A partner with some u q_i integral
leaves the untwisted ring ('twisted' flag: the simple test does not decide)."""
import math, json, sys
from fractions import Fraction as Fr

def screen(w, d):
    q = [Fr(x, d) for x in w]; units = [u for u in range(1, d) if math.gcd(u, d) == 1]
    deg, twisted = {}, False
    for u in units:
        fr = [(u * x) % 1 for x in q]
        if any(f == 0 for f in fr): twisted = True; deg[u] = None; continue
        deg[u] = sum(fr)
    Fb = sorted(u for u, g in deg.items() if g in (1, 3))
    induced = (not twisted) and len(Fb) * 2 == len(units) and all((a * b) % d in Fb for a in Fb for b in Fb)
    field = None
    if induced:
        for D in (-1, -2, -3, -5, -6, -7, -10, -11, -13, -14, -15, -19, -21, -30, -35):
            disc = D if D % 4 == 1 else 4 * D
            dd = d if (d % 4 == 0 or d % 2) else d // 2
            if dd % abs(disc) == 0 and all(math.gcd(u, abs(disc)) == 1 for u in units) and all((kron(disc, u) == 1) == (u in Fb) for u in units): field = f'Q(sqrt({D}))'; break
    return dict(induced=induced, twisted=twisted, forbidden=Fb, field=field)

def kron(a, n):
    """Kronecker symbol (a/n), n > 0"""
    import sympy as sp
    r = 1
    while n % 2 == 0:
        n //= 2
        if a % 2 == 0: return 0
        r *= 1 if a % 8 in (1, 7) else -1
    return r * (int(sp.jacobi_symbol(a % n, n)) if n > 1 else 1)

if __name__ == '__main__':
    T = {'lead a723 (7,2,12,6,3)[30]': ((7, 2, 12, 6, 3), 30, False), 'quintic': ((1,) * 5, 5, False), 'sextic (1,1,1,1,2)[6]': ((1, 1, 1, 1, 2), 6, True),
         'octic (1,1,1,1,4)[8]': ((1, 1, 1, 1, 4), 8, True), 'dectic (1,1,1,2,5)[10]': ((1, 1, 1, 2, 5), 10, False)}
    ok = True
    for name, (w, d, expect) in T.items():
        r = screen(w, d); ok &= (r['induced'] == expect); print(name, r)
    print('teeth (lead = full-ring result; quintic/sextic/octic/dectic = hand-derived ages)', 'PASS' if ok else 'FAIL')
