"""Wheel tool: the 'poles' of the orientifold sigma: x_k -> -x_k on a weighted hypersurface X_d in P(w).
A point is fixed when sigma(x) = lambda.x for some lambda in C*: x_i = lambda^{w_i} x_i (i != k), -x_k = lambda^{w_k} x_k.
For each support S (the nonzero coordinates) look for t with w_i t = s_i (mod 1), s_i = 0 (i != k), 1/2 (i = k); the fixed set is X restricted to that
coordinate stratum. Returns the components with their dimension before resolution: dim 2 = O7 (divisor), dim 0 = isolated O3 candidates (orbifold points may
resolve into exceptional curves/divisors - the count is pre-resolution, flagged)."""
import itertools, math
from fractions import Fraction as Fr
def monos(w, d): return [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
def fixed_components(w, d, k):
    M = monos(w, d); L = 2*math.lcm(*w); comps = []
    for r in range(1, 6):
        for S in itertools.combinations(range(5), r):
            ok = None
            for m in range(L):
                t = Fr(m, L)
                if all(((w[i]*t) - (Fr(1, 2) if i == k else 0)) % 1 == 0 for i in S): ok = t; break
            if ok is None: continue
            restricted = [mm for mm in M if all(mm[j] == 0 for j in range(5) if j not in S)]
            # projective stratum P(w_S) has dim r-1; X cuts it to r-2 unless the polynomial vanishes identically there
            dim = (r - 1) if not restricted else (r - 2)
            if dim < 0: continue
            comps.append(dict(support=S, t=str(ok), dim=dim, identically_on_X=not restricted))
    # keep maximal strata only (a smaller support inside a larger fixed one with the same t is part of it)
    out = [c for c in comps if not any(set(c['support']) < set(o['support']) and o['t'] == c['t'] for o in comps)]
    return out
if __name__ == '__main__':
    import sys, json
    w = [int(x) for x in sys.argv[1].split(',')]; d = int(sys.argv[2]); k = int(sys.argv[3])
    C = fixed_components(w, d, k)
    for c in C: print(c)
    print('O7-type (dim 2):', sum(1 for c in C if c['dim'] == 2), ' dim-1 fixed curves:', sum(1 for c in C if c['dim'] == 1), ' isolated O3 candidates (dim 0):', sum(1 for c in C if c['dim'] == 0))
