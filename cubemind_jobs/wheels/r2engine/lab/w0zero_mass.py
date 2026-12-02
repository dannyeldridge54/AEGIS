"""C393 L3b: mass rank of the W0 = 0 SUSY fluxes at P1 (flux on the two induced orbits; G purely (2,1) along their type-2 monomials)."""
import os; os.environ['SYMPY_GROUND_TYPES'] = 'python'
import sys, json, random, itertools; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from r2sys import algebra as AL
from r2sys import interior as R
from fractions import Fraction as Fr
import sympy as sp
terms = [(0, 4, 1), (1, 15, None), (2, 2, 3), (3, 5, None), (4, 10, None)]
spec = AL.spec_of(terms); blocks = [AL.block(*b) for b in spec]; allv = [v for b in blocks for v in b.vars]
rows = [list(m) for m in sp.Poly(sum(b[0] for b in spec), *allv).monoms()]
G, det = AL.R.exponent_group(rows)
basis = R.full_basis(blocks, 30); nb = len(basis); expo = [[x for e in c for x in e] for c in basis]
minus = [i for i in range(nb) if expo[i][2] % 2 == 0]
def ch(K1): return tuple(sum(Fr(a) * g[i] for i, a in enumerate(K1)) % 1 for g in G)
reps = [[0, 3, 0, 0, 8], [0, 3, 0, 2, 4]]
orb = set()
for r in reps:
    c = ch([a + 1 for a in r])
    for u in range(1, 60):
        import math
        if math.gcd(u, 60) == 1: orb.add(tuple((u * x) % 1 for x in c))
flux = [i for i in minus if ch([a + 1 for a in expo[i]]) in orb]      # degree-30 (type (2,1)) members of the induced orbits
print('flux (2,1) directions', [expo[i] for i in flux])
C = {}
for c in flux:
    M = [[0] * len(minus) for _ in minus]
    for a, ia in enumerate(minus):
        for b, ib in enumerate(minus):
            if b < a: continue
            v = R.yukawa(blocks, basis[ia], basis[ib], basis[c])
            if v != 0: M[a][b] = M[b][a] = AL.modp(v)
    C[c] = M
rnd = random.Random(393); ranks = []
for _ in range(3):
    f = {c: rnd.randrange(1, AL.P) for c in flux}
    Mt = [[sum(f[c] * C[c][a][b] for c in flux) % AL.P for b in range(len(minus))] for a in range(len(minus))]
    ranks.append(AL.rank_modp(Mt))
out = dict(n_minus_poly=len(minus), flux_dirs=len(flux), mass_rank_draws=ranks, massless_poly=len(minus) - max(ranks), twisted_massless=6,
           note='W0 = 0: no m_3/2 lift; twisted 6 untouched by untwisted (2,1) flux at quadratic order')
print(json.dumps(out))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'C393_w0zero_mass.json'), 'w'))
