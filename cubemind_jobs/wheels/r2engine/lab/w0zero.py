"""C393 L3: W0 = 0 SUSY flux orbits at P1 (sigma-odd, J-trivial characters; induced-CM test per Galois orbit)."""
import os; os.environ['SYMPY_GROUND_TYPES'] = 'python'
import sys, json, math, itertools; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from r2sys import algebra as AL
from fractions import Fraction as Fr
import sympy as sp
terms = [(0, 4, 1), (1, 15, None), (2, 2, 3), (3, 5, None), (4, 10, None)]
spec = AL.spec_of(terms); blocks = [AL.block(*b) for b in spec]; allv = [v for b in blocks for v in b.vars]
rows = [list(m) for m in sp.Poly(sum(b[0] for b in spec), *allv).monoms()]
G, det = AL.R.exponent_group(rows); w = [x for b in blocks for x in b.w]; d = 30
full = [tuple(x for e in combo for x in e) for combo in itertools.product(*[b.basis for b in blocks])]
y3 = 2
def ch(K1): return tuple(sum(Fr(a) * g[i] for i, a in enumerate(K1)) % 1 for g in G)
chars = {}
for e in full:
    deg = Fr(sum((a + 1) * wi for a, wi in zip(e, w)), d)
    if deg.denominator != 1 or e[y3] % 2: continue          # J-trivial and sigma-odd (e_3 even)
    chars[ch([a + 1 for a in e])] = (int(deg), e)
N = 60
def kron_sign(D, u):
    return sp.jacobi_symbol(D % (4 * abs(D)), u) if False else None
# quadratic subfields of Q(zeta_60): Q(sqrt D), D in {-1,-3,-15,-5,... }; index-2 subgroups of (Z/60)^* <-> quadratic characters mod 60
units = [u for u in range(1, N) if math.gcd(u, N) == 1]
def quad_char(D):
    from sympy.ntheory import legendre_symbol
    import sympy
    return {u: int(sympy.ntheory.residue_ntheory.jacobi_symbol(D % (4 * 60 * abs(D)) if False else D, u)) if D % 4 in (0, 1) else None for u in units}
seen, out = set(), []
for c, (deg, e) in chars.items():
    if c in seen: continue
    orb = {}
    for u in units:
        cu = tuple((u * x) % 1 for x in c); orb.setdefault(cu, u)
    for cu in orb: seen.add(cu)
    types = {u: chars[cu][0] if cu in chars else None for cu, u in orb.items()}
    if None in types.values(): out.append(dict(rep=e, size=len(orb), note='orbit leaves the sigma-odd J-trivial set')); continue
    hod = {k: sum(1 for t in types.values() if t == k) for k in (1, 2, 3, 4)}
    if hod[1] or hod[4]: out.append(dict(rep=e, size=len(orb), hodge=hod, note='contains Omega (W0 != 0 orbit)')); continue
    # base = an element of type 3 ((1,2)); forbidden relative set must be an index-2 subgroup of the orbit's Galois group
    ord_ = 1
    while any((ord_ * x) % 1 for x in c): ord_ += 1
    Gal = [u for u in range(1, ord_) if math.gcd(u, ord_) == 1]
    base = next(cu for cu, u in orb.items() if types[u] == 3)
    Fb = sorted(u for u in Gal if chars[tuple((u * x) % 1 for x in base)][0] == 3)
    induced = len(Fb) * 2 == len(Gal) and all((a * b) % ord_ in Fb for a in Fb for b in Fb)
    field = None
    if induced:
        for D in (-1, -3, -5, -15, -2, -6, -10, -30, 5, 3, 15, 2):
            disc = D if D % 4 == 1 else 4 * D
            if all((sp.jacobi_symbol(disc % (4 * ord_ * abs(disc)), u) if False else sp.ntheory.residue_ntheory.legendre_symbol(1, 2)) for u in []): pass
            ok = True
            for u in Gal:
                if math.gcd(u, abs(disc)) != 1: ok = False; break
                ks = sp.jacobi_symbol(disc % u, u) if u % 2 else None
                if ks is None: ok = False; break
                if (ks == 1) != (u in Fb): ok = False; break
            if ok: field = f'Q(sqrt({D}))'; break
    out.append(dict(rep=e, size=len(orb), char_order=ord_, hodge=hod, n21=hod[2], forbidden=Fb, induced=induced, tau_field=field))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'C393_w0zero.json'), 'w'), indent=1, default=str)
tot = sum(o['size'] for o in out)
print('sigma-odd J-trivial characters', len(chars), 'orbits', len(out), 'covered', tot)
for o in out: print(json.dumps(o, default=str))
