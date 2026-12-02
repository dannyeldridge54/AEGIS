"""C381 — orientifold involutions at the invertible point. Locked: field_tests/rules/PREREG_C381_INVOLUTIONS.md. Reuses r2_interior."""
import json, itertools, random
from fractions import Fraction as Fr
import os
os.environ.setdefault("SYMPY_GROUND_TYPES", "python")   # python-flint makes sympy switch backends, which breaks Poly.monoms(order=...)
import sympy as sp
import r2_interior as R

def main():
    y = sp.symbols('y1:6'); d = 30
    spec = [(y[0]**4*y[1] + y[1]**15, (y[0], y[1]), (7, 2)), (y[2]**2*y[3] + y[3]**5, (y[2], y[3]), (12, 6)), (y[4]**10, (y[4],), (3,))]
    blocks, allvars, w, W, rows = R.setup(spec, d, 49)
    G, _ = R.exponent_group(rows); GSL = [q for q in G if sum(q) % 1 == 0]
    basis = R.full_basis(blocks, d); nb = len(basis)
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
    lam = tuple(Fr(wi, 2) % 1 for wi in w)
    def keeps_W(q): return all(sum(Fr(a) * qi for a, qi in zip(r, q)) % 1 == 0 for r in rows)
    def sign(q, e): return 1 if sum(Fr(a) * qi for a, qi in zip(e, q)) % 1 == 0 else -1
    teeth_lam = all(sign(lam, e) == 1 for e in expo) and keeps_W(lam)
    seen = set(); out = []; rnd = random.Random(381)
    for q in itertools.product([Fr(0), Fr(1, 2)], repeat=5):
        if not keeps_W(q): continue
        key = min(q, tuple((a + b) % 1 for a, b in zip(q, lam)))
        if key in seen: continue
        seen.add(key)
        om = -1 if sum(q) % 1 == Fr(1, 2) else 1
        par = [sign(q, e) * om for e in expo]                    # parity of the (2,1) direction
        minus = [i for i in range(nb) if par[i] == -1]; plus = [i for i in range(nb) if par[i] == 1]
        fl = [c for c in inv if par[c] == -1]
        rank = 0
        if minus and fl:
            best = 0
            for _ in range(3):
                M = sp.zeros(len(minus), len(minus))
                for c in fl:
                    f = sp.Integer(rnd.randint(1, 10**6)) + sp.I * rnd.randint(1, 10**6)
                    M += f * Cinv[c].extract(minus, minus)
                best = max(best, int(M.rank()))
            rank = best
        out.append(dict(q=[str(x) for x in q], omega_sign=om, type='O3/O7' if om == -1 else ('identity' if all(x == 0 for x in key) else 'O5/O9'),
                        h21_minus_poly=len(minus), h21_plus_poly=len(plus), flux_dirs=len(fl), mass_rank=rank,
                        massless_poly=len(minus) - rank))
    # identity tooth: parity with omega sign +1 is 'all +' by construction; C380 convention counts all 43 as needing flux
    ident = sp.zeros(nb, nb)
    for c in inv: ident += sp.Integer(rnd.randint(1, 10**6)) * Cinv[c]
    teeth = dict(lambda_trivial=teeth_lam, identity_rank=int(ident.rank()), identity_rank_ok=int(ident.rank()) == 35)
    return teeth, out

if __name__ == '__main__':
    T, out = main(); print(json.dumps(T)); assert T['lambda_trivial'] and T['identity_rank_ok'], 'teeth failed'
    for r in out: print(json.dumps(r))
    json.dump(dict(teeth=T, involutions=out), open('cloud_runs/C381_involutions.json', 'w'), indent=1)
