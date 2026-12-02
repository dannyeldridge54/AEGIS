"""C393: CM-type test at every invertible point: can an ISD flux with W0 != 0 exist? (Omega-orbit Hodge types must be induced from an imaginary quadratic field)"""
import os; os.environ['SYMPY_GROUND_TYPES'] = 'python'
import sys, json, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from r2sys import algebra as AL
from fractions import Fraction as Fr
import sympy as sp

def analyse(terms):
    spec = AL.spec_of(terms); blocks = [AL.block(*b) for b in spec]; allv = [v for b in blocks for v in b.vars]
    rows = [list(m) for m in sp.Poly(sum(b[0] for b in spec), *allv).monoms()]
    G, det = AL.R.exponent_group(rows)
    import itertools
    # Milnor basis of the full ring (all degrees): products of block bases
    full = [tuple(x for e in combo for x in e) for combo in itertools.product(*[b.basis for b in blocks])]
    w = [x for b in blocks for x in b.w]; d = AL.D
    def ch(K1): return tuple(sum(Fr(a) * g[i] for i, a in enumerate(K1)) % 1 for g in G)
    chmap = {}
    for e in full:
        c = ch([a + 1 for a in e]); chmap.setdefault(c, []).append(Fr(sum((a + 1) * wi for a, wi in zip(e, w)), d))
    om = ch([1] * 5); order = 1
    while any((order * x) % 1 for x in om): order += 1
    types = {}
    for u in range(1, order):
        if math.gcd(u, order) != 1: continue
        c = tuple((u * x) % 1 for x in om); types[u] = chmap.get(c)
    mult = {u: len(t) for u, t in types.items() if t and len(t) > 1}
    types = {u: (t[0] if t and len(t) == 1 else (tuple(t) if t else None)) for u, t in types.items()}       # degree/d of e+1: 1 (3,0), 2 (2,1), 3 (1,2), 4 (0,3)
    Fb = sorted(u for u, t in types.items() if t in (1, 3))
    units = sorted(types)
    sub = all(((a * b) % order) in Fb for a in Fb for b in Fb) and len(Fb) * 2 == len(units)
    hodge = {k: sum(1 for t in types.values() if t == k) for k in (1, 2, 3, 4)}
    return dict(W=' + '.join(str(b[0]) for b in spec), G_max=len(G), omega_char_order=order, orbit_hodge=hodge, forbidden=Fb, induced=sub, orbit_multiplicity=mult, multfree_elsewhere=sum(1 for v in chmap.values() if len(v) > 1),
                missing=[u for u, t in types.items() if t is None])

if __name__ == '__main__':
    pts = AL.enumerate_points(); out = []
    for i, p in enumerate(pts):
        r = analyse(p); r['point'] = f'P{i + 1}'; out.append(r); print(json.dumps(r, default=str), flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'C393_cmtype.json'), 'w'), indent=1, default=str)
