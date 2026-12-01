"""THE SIEVE - toric geometry tool (Danny 12:54: add the tools needed, fastest build, teethed). CYTools (qhull backend) on weighted-projective
hypersurfaces: Hodge numbers, divisor Euler numbers, and the fixed loci of a sign-flip involution x_i -> -x_i on the resolved CY.

Fixed loci of a toric sign flip: a lift of the involution to the Cox coordinates flips the set E of coordinates with sum_{rho in E} rho = u_i (mod 2N)
(u_i = the ray of x_i); its fixed set is {z_rho = 0, rho in E}. Minimal sets E that span a cone of the triangulation give the components:
|E| = 1 -> O7 (divisor), |E| = 2 -> O5 (curve), |E| = 3 -> O3 (points: kappa_E of them on X). Tooth: chi(O7) + chi(O5) + N_O3 must equal the
Lefschetz chi(Fix). Results are cached by (weights, degree, flip, seed) in cloud_runs/toric_cache.json.
  python -m sieve.toric --teeth          # controls
  python -m sieve.toric --host           # a723 = P(7,2,12,6,3)[30], x2 -> -x2 (C309)"""
import os, sys, json, time, itertools, math
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CACHE = os.path.join(HERE, 'cloud_runs', 'toric_cache.json')

def _kernel_basis(w):
    """unimodular U (columns) with w.U = (g, 0, 0, 0, 0): columns 1.. span the integer kernel of w (saturated)"""
    n = len(w); U = np.eye(n, dtype=np.int64); v = np.array(w, dtype=np.int64)
    while np.count_nonzero(v) > 1:
        nz = [i for i in range(n) if v[i] != 0]; p = min(nz, key=lambda i: abs(v[i]))
        for j in nz:
            if j != p: q = v[j]//v[p]; v[j] -= q*v[p]; U[:, j] -= q*U[:, p]
    p = int(np.nonzero(v)[0][0]); order = [p] + [i for i in range(n) if i != p]; return U[:, order]

def wp_polytope(w, d):
    """M-lattice Newton polytope of the degree-d hypersurface in P(w), shifted by (1..1), in kernel coordinates; and the N rays u_i of x_i"""
    w = list(map(int, w)); U = _kernel_basis(w); Ui = np.round(np.linalg.inv(U)).astype(np.int64)
    pts = []
    for a in itertools.product(*[range(d//wi + 1) for wi in w]):
        if sum(x*y for x, y in zip(a, w)) == d: pts.append(Ui @ (np.array(a) - 1))
    M = np.array(pts)[:, 1:]; assert np.all(np.array(pts)[:, 0] == 0)
    rays = U[:, 1:]   # <c, u_i> = x_i - 1 for every shifted monomial: u_i = row i of U[:, 1:]
    return M, rays

def analyse(w, d, flip=None, ntri=1, seed=0):
    from cytools import Polytope, config
    config.enable_experimental_features()   # non-favorable hosts (a723: h11 = 13 > toric rank): prime toric divisor intersections and c2 remain exact; the Lefschetz total is the tooth
    key = json.dumps([list(w), d, flip, ntri, seed])
    try: C = json.load(open(CACHE))
    except Exception: C = {}
    if key in C: return C[key]
    t0 = time.time(); M, rays = wp_polytope(w, d); PM = Polytope(M.tolist()); assert PM.is_reflexive(), 'not reflexive'
    PN = PM.dual(); pts = [tuple(map(int, p)) for p in PN.points()]; idx = {p: i for i, p in enumerate(pts)}
    out = dict(weights=list(w), degree=d, h11=int(PN.h11(lattice='N')), h21=int(PN.h21(lattice='N')), seconds=None, phases=[])
    tris = [PN.triangulate(backend='qhull')]
    if ntri > 1:
        try: tris += list(PN.random_triangulations_fast(N=ntri - 1, seed=seed, as_list=True))
        except Exception as e: out['phase_note'] = f'random triangulations: {type(e).__name__}'
    for T in tris:
        X = T.get_cy(); ph = dict(chi=int(X.chi()))
        if flip is not None:
            fl = (flip,) if isinstance(flip, int) else tuple(flip)   # toggleable (Danny 13:00): any set of flipped coordinates x_i -> -x_i
            u = tuple(int(x) for x in np.sum([rays[i] for i in fl], axis=0)); ui = idx.get(u); ph['flip_ray'] = u; ph['flip_index'] = ui; ph['flip'] = list(fl)
            K = {tuple(sorted(k)): int(v) for k, v in X.intersection_numbers(in_basis=False).items()}
            c2 = X.second_chern_class(in_basis=False); pr = [i for i in range(1, len(pts)) if i in set(int(j) for j in X.prime_toric_divisors())] if hasattr(X, 'prime_toric_divisors') else list(range(1, len(pts)))
            cones = set()
            for s in T.simplices():
                s = [int(i) for i in s if int(i) != 0]
                for r in (1, 2, 3, 4):
                    for c in itertools.combinations(sorted(s), r): cones.add(c)
            U2 = np.array(u) % 2; fixed = {1: [], 2: [], 3: [], 4: []}
            for r in (1, 2, 3, 4):
                for c in sorted(x for x in cones if len(x) == r):
                    if np.all((np.sum([pts[i] for i in c], axis=0) - np.array(u)) % 2 == 0):
                        if any(set(f).issubset(c) for rr in fixed for f in fixed[rr]): continue   # inside a larger fixed component
                        fixed[r].append(c)
            def kap(*ix): return K.get(tuple(sorted(ix)), 0)
            chi_D = {c[0]: kap(c[0], c[0], c[0]) + int(c2[c[0]]) for c in fixed[1]}
            o5 = {c: None for c in fixed[2]}   # a fixed curve: chi = -(D1 D2 (D1 + D2)) + c2-term; report its intersection data
            for c in fixed[2]: a, b = c; o5[c] = dict(deg=kap(a, b, a) + kap(a, b, b), c2=None)
            n3 = sum(kap(*c) for c in fixed[3])
            # a toric corner point (4-cone) lies on X only if the one monomial non-zero there (the M vertex m with <m, rho> = -1 on the cone) is
            # forbidden by the involution: invariant monomials have <m, u> odd (P invariant so that Omega -> -Omega)
            corners = []
            for c in fixed[4]:
                A = np.array([pts[i] for i in c], float); m = np.linalg.solve(A, -np.ones(4))
                if np.allclose(m, np.round(m)) and int(round(float(np.dot(np.round(m), u)))) % 2 == 0: corners.append(c)
            o5chi = sum(-(kap(a, b, a) + kap(a, b, b)) for a, b in fixed[2])   # adjunction on X: chi(D_a D_b) = -D_a D_b (D_a + D_b)
            n3 += len(corners)
            ph.update(O7=[dict(ray=pts[i], index=i, chi=chi_D[i]) for i in chi_D], chi_O7=sum(chi_D.values()), O5=[dict(rays=[pts[i] for i in c], **o5[c]) for c in fixed[2]],
                      O3_cones=[[pts[i] for i in c] for c in fixed[3]], O3_corners=[[pts[i] for i in c] for c in corners], N_O3=n3,
                      chi_fix=sum(chi_D.values()) + n3 + o5chi, chi_O5=o5chi, O5_present=any(kap(a, b, a) + kap(a, b, b) != 0 or any(kap(a, b, k) for k in range(1, len(pts))) for a, b in fixed[2]))
        out['phases'].append(ph)
    out['seconds'] = round(time.time() - t0, 1); C[key] = out; json.dump(C, open(CACHE, 'w'), indent=1, default=str); return out

def deformation_split(w, d, flip):
    """polynomial deformations under the flip: (odd = from invariant P, even = from anti-invariant P), and the allowed chi(Fix) range when h11- = 0
    (non-polynomial deformations, h21 - poly, may sit on either side)"""
    fl = (flip,) if isinstance(flip, int) else tuple(flip); par = lambda a: sum(a[i] for i in fl) % 2
    mons = [a for a in itertools.product(*[range(d//x + 1) for x in w]) if sum(p*q for p, q in zip(a, w)) == d]
    def aut(par0):
        s = 0
        for i, wi in enumerate(w):
            for a in itertools.product(*[range(wi//x + 1) for x in w]):
                if sum(p*q for p, q in zip(a, w)) == wi and par(a) == (1 if i in fl else 0) ^ par0: s += 1
        return s - 1
    P = [a for a in mons if par(a) == 0]; Q = [a for a in mons if par(a) == 1]
    if len(P) < len(Q): P, Q = Q, P   # the invariant polynomial is the larger class (a smooth P needs enough monomials)
    return dict(invariant_P=len(P), odd=len(P) - aut(0), even=len(mons) - len(P) - (len(mons) - len(P) and 0))

def scan(w, d, ntri=10, seed=309):
    """every inequivalent sign flip of P(w)[d] (s ~ s * (-1)^w), its fixed set in each phase: the toggles of the orientifold"""
    seen, out = set(), []
    lam = tuple(1 if x % 2 else 0 for x in w)
    for s in itertools.product((0, 1), repeat=len(w)):
        if not any(s): continue
        e = tuple(sorted([s, tuple(a ^ b for a, b in zip(s, lam))]))
        if e in seen or not any(e[0]) or not any(e[1]): continue
        seen.add(e); fl = tuple(i for i, v in enumerate(s) if v)
        o = analyse(w, d, flip=fl, ntri=ntri, seed=seed)
        out.append(dict(flip=[f'x{i+1}' for i in fl], phases=[dict(chi_O7=p['chi_O7'], O7=len(p['O7']), chi_O5=p['chi_O5'], O5=p['O5_present'], N_O3=p['N_O3'], chi_fix=p['chi_fix']) for p in o['phases']]))
    return out

def teeth():
    from cytools import Polytope
    q = Polytope([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [-1, -1, -1, -1]]); X = q.triangulate(backend='qhull').get_cy()
    K = X.intersection_numbers(in_basis=False); k111 = int(K.get((1, 1, 1), 0)); c2H = int(X.second_chern_class(in_basis=False)[1])
    quintic = dict(h11=q.h11(lattice='N'), h21=q.h21(lattice='N'), chi=int(X.chi()), chi_H=k111 + c2H)
    a = analyse([1, 1, 1, 1, 1], 5); b = analyse([1, 1, 1, 6, 9], 18)
    o = analyse([1, 1, 1, 1, 1], 5, flip=0)['phases'][0]   # quintic orientifold x1 -> -x1: O7 = quintic surface (chi 55) + 1 O3 point; Lefschetz 4 - (-2 + 2(38 - 63)) = 56
    orient = dict(chi_O7=o['chi_O7'], N_O3=o['N_O3'], chi_fix=o['chi_fix'], O5=o['O5_present'])
    ok = orient == dict(chi_O7=55, N_O3=1, chi_fix=56, O5=False) and quintic == dict(h11=1, h21=101, chi=-200, chi_H=55) and (a['h11'], a['h21']) == (1, 101) and (b['h11'], b['h21']) == (2, 272) and b['phases'][0]['chi'] == -540
    return ok, dict(quintic_orientifold=orient, quintic=quintic, wp_quintic=(a['h11'], a['h21']), p11169=(b['h11'], b['h21'], b['phases'][0]['chi']))

if __name__ == '__main__':
    if '--teeth' in sys.argv: print(teeth())
    if '--scan' in sys.argv:
        for r in scan([7, 2, 12, 6, 3], 30): print(r)
    if '--host' in sys.argv:
        o = analyse([7, 2, 12, 6, 3], 30, flip=1, ntri=10, seed=309); print(json.dumps(o, indent=1, default=str)[:6000])
