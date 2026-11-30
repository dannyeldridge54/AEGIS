"""C126 superpotential of the dP3 18-field quiver from the toric rule (no lookup): terms = closed loops; every field in exactly two terms, one +, one -;
number of terms = fields - nodes (torus Euler: V - E + F = 0). Quiver: a_{i j} (i in 0,1,2 -> j in 3,4: 1 each), b_{i alpha} (5 -> i: 2 each), c_{j k} (j -> 5: 3 each).
Every loop is a triangle 5 -> i -> j -> 5: term (i, j, alpha, k, sign).
Yukawas (SM assignment C122: U3 = node 5, U2 = node 3): Q_L = c_{3k}, Higgs H_i = a_{i3}, right quarks = b_{i alpha} (+ c_{4k} colour triplets).
Y_{k,(i,alpha)} = sum of signs of terms (i, 3, alpha, k) x <H_i>."""
import itertools, json, numpy as np, sys
I, J, A_, K = range(3), (3, 4), range(2), range(3)
def solutions(maxsol=2000):
    # for each (i, j): the single a_ij appears in exactly two terms (+, -), each with some (alpha, k). Variables per (i,j): (alpha+, k+), (alpha-, k-).
    pairs = [(i, j) for i in I for j in J]; choices = [(a1, k1, a2, k2) for a1 in A_ for k1 in K for a2 in A_ for k2 in K if (a1, k1) != (a2, k2)]
    sols = []
    def ok_partial(asg, final=False):
        cb = {}; cc = {}
        for (i, j), (a1, k1, a2, k2) in asg.items():
            cb.setdefault((i, a1), []).append(+1); cb.setdefault((i, a2), []).append(-1)
            cc.setdefault((j, k1), []).append(+1); cc.setdefault((j, k2), []).append(-1)
        for v in list(cb.values()) + list(cc.values()):
            if len(v) > 2 or v.count(1) > 1 or v.count(-1) > 1: return False
        if final: return all(len(v) == 2 for v in list(cb.values()) + list(cc.values())) and len(cb) == 6 and len(cc) == 6
        return True
    def rec(n, asg):
        if len(sols) >= maxsol: return
        if n == len(pairs):
            if ok_partial(asg, True): sols.append(dict(asg))
            return
        for ch in choices:
            asg[pairs[n]] = ch
            if ok_partial(asg): rec(n + 1, asg)
            del asg[pairs[n]]
    rec(0, {}); return sols
def yukawa(sol, vev):
    Y = np.zeros((3, 6), complex)
    for (i, j), (a1, k1, a2, k2) in sol.items():
        if j != 3: continue
        Y[k1, 2*i + a1] += vev[i]; Y[k2, 2*i + a2] -= vev[i]
    return Y
def pattern(sol, n=20, seed=0):
    """split the 6 right quarks into up (3) and down (3) by node: hypercharge must separate them; try every split that keeps both copies of a node together
    where possible; report the singular-value pattern (ratios) of Y_u, Y_d for random vevs."""
    rng = np.random.default_rng(seed); out = {}
    cols = list(range(6))
    for up in itertools.combinations(cols, 3):
        dn = [c for c in cols if c not in up]; rs = []
        for _ in range(n):
            v = rng.normal(size=3) + 1j*rng.normal(size=3); Y = yukawa(sol, v)
            su = np.sort(np.linalg.svd(Y[:, list(up)], compute_uv=False)); sd = np.sort(np.linalg.svd(Y[:, dn], compute_uv=False))
            rs.append((su[0]/su[2], su[1]/su[2], sd[0]/sd[2], sd[1]/sd[2]))
        r = np.median(np.array(rs), axis=0); out[up] = [float(x) for x in r]
    return out
if __name__ == '__main__':
    S = solutions(); print('superpotentials satisfying the toric rule (12 cubic terms, each field once +, once -):', len(S))
    # classify by the Yukawa pattern
    pats = {}
    for s in S:
        p = pattern(s, n=6)
        best = min(p.items(), key=lambda kv: kv[1][0] + kv[1][2])
        key = tuple(round(x, 2) for x in best[1]); pats.setdefault(key, []).append((s, best[0]))
    print('distinct Yukawa patterns (median m1/m3, m2/m3 for up, then down, best up/down split):')
    for k, v in sorted(pats.items()): print('  ', k, ' x', len(v), ' up columns', v[0][1])
    json.dump(dict(n=len(S), patterns={str(k): len(v) for k, v in pats.items()}, example={str(k): {str(p): q for p, q in v[0][0].items()} for k, v in pats.items()}),
              open('cloud_runs/C126_dP3_superpotential.json', 'w'), indent=1)
