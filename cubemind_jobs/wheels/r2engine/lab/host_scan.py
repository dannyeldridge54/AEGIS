"""C396: symmetric-point scan for any host: every invertible point, its O7-flip compatibility, the Omega-orbit CM test (W0 != 0 directly possible?),
and the induced (W0 = 0 base) orbits among sigma-odd J-trivial characters. usage: host_scan.py w1,..,w5 d flip_index"""
import os; os.environ['SYMPY_GROUND_TYPES'] = 'python'
import sys, json, math, itertools; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from r2sys import algebra as AL
from fractions import Fraction as Fr
import sympy as sp
w_in = tuple(int(x) for x in sys.argv[1].split(',')); d_in = int(sys.argv[2]); flip = int(sys.argv[3])
AL.W_ = w_in; AL.D = d_in
def scan(terms):
    if any(i == flip and a % 2 or (j == flip) for i, a, j in terms if True) and False: pass
    spec = AL.spec_of(terms); blocks = [AL.block(*b) for b in spec]; allv = [v for b in blocks for v in b.vars]
    Wp = sp.Poly(sum(b[0] for b in spec), *allv); rows = [list(m) for m in Wp.monoms()]
    vidx = [int(str(v)[1:]) - 1 for v in allv]                       # map block-ordered variables to original indices
    fpos = vidx.index(flip)
    o7_ok = all(r[fpos] % 2 == 0 for r in rows)                        # W invariant under x_flip -> -x_flip
    G, det = AL.R.exponent_group(rows); w = [w_in[i] for i in vidx]
    full = [tuple(x for e in combo for x in e) for combo in itertools.product(*[b.basis for b in blocks])]
    def ch(K1): return tuple(sum(Fr(a) * g[i] for i, a in enumerate(K1)) % 1 for g in G)
    chmap = {}
    for e in full: chmap.setdefault(ch([a + 1 for a in e]), []).append((Fr(sum((a + 1) * wi for a, wi in zip(e, w)), d_in), e))
    def orbit_info(c):
        ordr = 1
        while any((ordr * x) % 1 for x in c): ordr += 1
        units = [u for u in range(1, ordr) if math.gcd(u, ordr) == 1]
        types = {}
        for u in units:
            cu = tuple((u * x) % 1 for x in c); t = chmap.get(cu)
            types[u] = None if not t else (t[0][0] if len(t) == 1 else 'mult')
        return ordr, units, types
    om = ch([1] * len(w)); ordr, units, types = orbit_info(om)
    Fb = sorted(u for u, t in types.items() if t in (1, 3))
    induced = len(Fb) * 2 == len(units) and all((a * b) % ordr in Fb for a in Fb for b in Fb) and 'mult' not in types.values()
    # sigma-odd J-trivial characters and their induced orbits (W0 = 0 base candidates)
    odd = {c: v for c, v in chmap.items() if len(v) == 1 and v[0][0].denominator == 1 and v[0][1][fpos] % 2 == 0}
    seen, ind_orbits = set(), []
    for c, v in odd.items():
        if c in seen: continue
        o, us, ty = orbit_info(c)
        orb = {tuple((u * x) % 1 for x in c) for u in us}; seen |= orb
        if any(t in (1, 4) for t in ty.values()) or None in ty.values() or 'mult' in ty.values(): continue
        base = next(u for u in us if ty[u] == 3)
        Fo = sorted((u * pow(base, -1, o)) % o for u in us if ty[u] == 3)
        if len(Fo) * 2 == len(us) and all((a * b) % o in Fo for a in Fo for b in Fo):
            ind_orbits.append(dict(rep=v[0][1], size=len(orb), n21=sum(1 for t in ty.values() if t == 2)))
    return dict(W=' + '.join(str(b[0]) for b in spec), O7_compatible=o7_ok, G_max=len(G), omega_order=ordr,
                omega_hodge={k: sum(1 for t in types.values() if t == k) for k in (1, 2, 3, 4)}, forbidden=Fb, W0_direct=induced and o7_ok,
                induced_base_orbits=ind_orbits if o7_ok else 'n/a')
pts = AL.enumerate_points(); out = []
for i, p in enumerate(pts):
    try: r = scan(p)
    except Exception as ex: r = dict(error=repr(ex)[:120])
    r['point'] = f'P{i + 1}'; out.append(r); print(json.dumps(r, default=str), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'C396_scan_{sys.argv[1].replace(",", "_")}_x{flip}.json'), 'w'), indent=1, default=str)
