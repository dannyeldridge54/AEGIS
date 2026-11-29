"""Hodge numbers of transverse weighted-P4 CY hypersurfaces with ISOLATED AND NON-ISOLATED quotient singularities (goalpost U21a).
Reid's count: h11 = 1 + sum over singular strata S (points and curves) of (#junior group elements whose exact fixed locus is S) x (#components of S); h21 = h11 - chi/2.
Each group element t = k/g is counted once, in the stratum of exactly the coordinates it fixes. Components: points from the restricted polynomial; curves assumed irreducible (validated below)."""
import itertools, math
from fractions import Fraction as F
def _restricted(mons, J): return [m for m in mons if all(m[j] == 0 for j in range(5) if j not in J)]
def strata_count(w, d, mons):
    N = 5; seen = set(); h11 = 1; detail = []
    gs = sorted({w[i] for i in range(N)} | {math.gcd(*[w[i] for i in J]) for r in (2, 3) for J in itertools.combinations(range(N), r)})
    elems = set()
    for g in gs:
        if g <= 1: continue
        for k in range(1, g):
            t = F(k, g)
            elems.add(t)
    for t in sorted(elems):
        J = tuple(i for i in range(N) if (t*w[i]).denominator == 1)
        if not J: continue
        RJ = _restricted(mons, J); zero = len(RJ) == 0
        if len(J) == 1:
            if not zero: continue                       # vertex not on X
            j = J[0]; row = next((m for m in mons if m[j] > 0 and sum(1 for x in m if x) == 2 and sum(m) - m[j] == 1), None)
            if row is None: return None, f'no transverse monomial at vertex {j}'
            mel = next(i for i in range(N) if i != j and row[i] == 1); normal = [i for i in range(N) if i not in (j, mel)]; comps = 1; dim = 0
        elif len(J) == 2:
            if zero:                                     # whole weighted P1 lies in X: a curve
                row = next((m for m in mons if sum(m[i] for i in range(N) if i not in J) == 1), None)
                if row is None: return None, f'no transverse monomial on line {J}'
                mel = next(i for i in range(N) if i not in J and row[i] == 1); normal = [i for i in range(N) if i not in J and i != mel]; comps = 1; dim = 1
            else:
                P, Q = J; al = min(m[P] for m in RJ); be = min(m[Q] for m in RJ); Dh = d - al*w[P] - be*w[Q]
                g = math.gcd(w[P], w[Q]); n = F(Dh*g, w[P]*w[Q])
                if n.denominator != 1: return None, f'non-integer point count {n} on {J}'
                comps = int(n) + (1 if be > 0 else 0) + (1 if al > 0 else 0)   # interior points + vertices of the line lying on X
                normal = [i for i in range(N) if i not in J]; dim = 0
        elif len(J) == 3:
            if zero: return None, f'surface of singularities {J}'
            normal = [i for i in range(N) if i not in J]; comps = 1; dim = 1
        else:
            continue
        ph = [t*w[i] - math.floor(t*w[i]) for i in normal]
        if any(p == 0 for p in ph): continue            # fixes more -> counted elsewhere (should not happen by construction)
        if sum(ph) == 1 and comps > 0:
            h11 += comps; detail.append(dict(t=str(t), J=list(J), dim=dim, comps=comps, phases=[str(p) for p in ph]))
    return h11, detail
def chi_vafa(w, d):
    from itertools import product
    q = [F(x, d) for x in w]; tot = F(0)
    for l in range(d):
        for r in range(d):
            sub = [i for i in range(5) if (l*q[i]).denominator == 1 and (r*q[i]).denominator == 1]
            p = F(1)
            for i in sub: p *= (1 - 1/q[i])
            tot += p
    return int(tot/d)
def hodge(w, d, mons, chi=None):
    chi = chi_vafa(w, d) if chi is None else chi
    h11, det = strata_count(w, d, mons)
    if h11 is None: return None, det
    return (h11, h11 - chi//2), det
fermat = lambda w, d: [[d//x if i == j else 0 for j in range(5)] for i, x in enumerate(w)]
VALIDATION = [([1, 1, 1, 1, 1], 5, (1, 101)), ([1, 1, 1, 6, 9], 18, (2, 272)), ([1, 1, 2, 2, 2], 8, (2, 86)), ([1, 1, 2, 2, 6], 12, (2, 128)),
              ([1, 1, 2, 8, 12], 24, (3, 243)), ([1, 1, 1, 1, 4], 8, (1, 149))]
def validate():
    out = []
    for w, d, ref in VALIDATION:
        h, det = hodge(w, d, fermat(w, d)); out.append(dict(w=w, d=d, got=h, ref=ref, ok=h == ref))
    return out
