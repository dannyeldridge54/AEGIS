"""P19: the 7 junior divisors of the C^3/Z12 (7,2,3) point of WP4[7,2,12,6,3]_30.
Local toric geometry (DERIVED): junior points, every fine regular triangulation, the toric surface of each compact divisor
(boundary self-intersections, dP or not), local triple intersections kappa_ijk, D^3.
LVS rungs (ASSUMED inputs: chi=-72, g_s, W0, Vol from the board; diagonal-dP formula; a = 2pi/N).
Run: python3 z7.py          (prints a compact table)
     python3 z7.py test     (asserts)"""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy.spatial import ConvexHull

W, N = (7, 2, 3), 12                     # y1, y2, y5 weights of the Z12 point (as ufe_derive.d_A5c)
MP, GS, W0, VOL, CHI = 2.435e18, 0.1065, 3.79, 6.74e4, 72

def points():
    """3D lattice vectors of the local fan: corners e_i and junior points (sum = 1), written in the Z12-refined lattice.
    Use the basis where the toric lattice is Z^3 + Z*(w/N); coordinates kept as fractions, then mapped to an integral basis."""
    pts = [(Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(1), Fr(0)), (Fr(0), Fr(0), Fr(1))]
    lab = ['e1', 'e2', 'e5']
    for k in range(1, N):
        p = tuple(Fr(k * x, N) % 1 for x in W)
        if sum(p) == 1: pts.append(p); lab.append(f'k{k}')
    return pts, lab

def integral(pts):
    """integral basis of the lattice L = Z^3 + Z (w/N): L = B Z^3; return coordinates B^-1 p (integers)."""
    gens = [np.array([1, 0, 0]), np.array([0, 1, 0]), np.array([0, 0, 1]), np.array([Fr(x, N) for x in W])]
    # Hermite-style: basis {w/N, e2, e5} spans L iff e1 is integral combination: e1 = (N/7')... do it generally via search
    for B in itertools.combinations([np.array(g, dtype=object) for g in gens] + [np.array([Fr(k * x, N) % 1 for x in W], dtype=object) for k in range(2, N)], 3):
        M = np.array([[Fr(c) for c in b] for b in B], dtype=object).T
        d = Fr(np.linalg.det(np.array(M, float))).limit_denominator(1000)
        if abs(d) == Fr(1, N):
            Mi = np.linalg.inv(np.array(M, float))
            out = [np.rint(Mi @ np.array(p, float)).astype(int) for p in pts]
            if all(np.allclose(Mi @ np.array(p, float), o, atol=1e-9) for p, o in zip(pts, out)): return out
    raise RuntimeError('no basis')

def triangulations(pts, tries=3000, seed=19):
    X = np.array([[float(c) for c in p] for p in pts]); rng = np.random.default_rng(seed); seen = set()
    for t in range(tries):
        h = np.sum(X[:, :2] ** 2, 1) if t == 0 else rng.random(len(pts))
        hull = ConvexHull(np.c_[X[:, :2], h])
        simp = tuple(sorted(tuple(sorted(s)) for s, eq in zip(hull.simplices, hull.equations) if eq[2] < -1e-12))
        if len(simp) == N and all(abs(abs(np.linalg.det(X[list(s)])) - 1 / N) < 1e-9 for s in simp): seen.add(simp)
    return sorted(seen)

def intersections(V, simp, compact):
    """kappa_ijk for i,j,k (all divisors), only entries with >=1 compact index are meaningful. Distinct triples: 1 per cone.
    Repeated indices from linear relations sum_k <m,v_k> D_k = 0."""
    n = len(V); K = {}
    cones = set(simp)
    def k3(i, j, k):
        key = tuple(sorted((i, j, k)))
        if key in K: return K[key]
        a, b, c = key
        if a != b != c and a != c: val = Fr(1) if key in cones else Fr(0)
        else:
            # pick the repeated index r and the other s; D_r^2 D_s or D_r^3
            r = b if (a == b or b == c) else a; s = [x for x in key if x != r]; s = s[0] if s else r
            if s != r and not any(r in sp and s in sp for sp in simp): val = Fr(0)
            else:
                m = next(np.array(mm) for mm in itertools.product(range(-3, 4), repeat=3) if int(np.dot(mm, V[r])) != 0 and (s == r or int(np.dot(mm, V[s])) == 0))
                # D_r D_s (sum_k <m,v_k> D_k) = 0  ->  <m,v_r> D_r^2 D_s = -sum_{k != r} <m,v_k> D_r D_s D_k
                tot = Fr(0)
                for q in range(n):
                    if q == r: continue
                    c_ = int(np.dot(m, V[q]))
                    if c_: tot += c_ * k3(r, s, q)
                val = -tot / int(np.dot(m, V[r]))
        K[key] = val; return val
    return k3

def surface(V, simp, i):
    """toric surface of compact divisor i: cyclic neighbours, boundary curve self-intersections, D^3 = 12 - n."""
    nb = sorted({x for s in simp if i in s for x in s if x != i})
    # cyclic order: project to plane transverse to V[i]
    v = np.array(V[i], float); u1 = np.cross(v, [1, 0.3, 0.1]); u1 /= np.linalg.norm(u1); u2 = np.cross(v, u1)
    nb.sort(key=lambda j: math.atan2(np.dot(V[j], u2), np.dot(V[j], u1)))
    selfint = []
    L = len(nb)
    for a in range(L):
        p, c, q = V[nb[a - 1]], V[nb[a]], V[nb[(a + 1) % L]]
        # p + q = b c + e v  (integers) -> C^2 = -b
        A = np.array([c, V[i]], float).T; sol = np.linalg.lstsq(A, np.array(p + q, float), rcond=None)[0]
        selfint.append(-int(round(sol[0])))
    n = L; dP = min(selfint) >= -1; weak = min(selfint) >= -2
    name = {3: 'P2', 4: 'P1xP1' if min(selfint) == 0 else 'F1=dP1', 5: 'dP2', 6: 'dP3'}[n] if dP else (f'F{max(-x for x in selfint)}' if n == 4 else (f'weak-dP{n-3}' if weak else f'Bl^{n-4}F{max(-x for x in selfint)}'))
    return dict(nb=nb, selfint=selfint, n=n, D3=12 - n, name=name, delPezzo=dP, weak=weak)

def lvs_tau(lam, a=2 * math.pi):
    xi_hat = CHI * 1.2020569031595942 / (2 * (2 * math.pi) ** 3) / GS ** 1.5
    t = (xi_hat / (2 * lam)) ** (2 / 3)
    for _ in range(50): t = (xi_hat / (2 * lam) + math.sqrt(t) / (2 * a)) ** (2 / 3)      # subleading 1/(a tau) term
    return (xi_hat / (2 * lam)) ** (2 / 3), t, xi_hat

def run():
    pts, lab = points(); V = integral(pts); tri = triangulations(pts)
    compact = [i for i, p in enumerate(pts) if all(c > 0 for c in p)]
    res = []
    for simp in tri:
        k3 = intersections(V, simp, compact)
        S = {lab[i]: surface(V, simp, i) for i in compact}
        kap = {(lab[i], lab[j], lab[k]): k3(i, j, k) for i, j, k in itertools.combinations_with_replacement(compact, 3) if k3(i, j, k) != 0}
        diag = {lab[i]: all(k3(i, i, j) == 0 and k3(i, j, j) == 0 for j in compact if j != i) for i in compact}
        res.append(dict(simp=simp, S=S, kappa=kap, D3={lab[i]: int(k3(i, i, i)) for i in compact}, diagonal=diag))
    return pts, lab, V, compact, res

def a_for_vol(lam, A=1.0):
    """ASSUMPTION: keep the board Vol fixed and ask which a = 2pi/N makes LVS consistent: Vol = 3 lam W0 sqrt(tau) e^{a tau}/(4 a A)."""
    lo, hi = 0.05, 2 * math.pi
    for _ in range(200):
        a = 0.5 * (lo + hi); tau = lvs_tau(lam, a)[1]
        v = 3 * lam * W0 * math.sqrt(tau) / (4 * a * A) * math.exp(a * tau)
        lo, hi = (lo, a) if v > VOL else (a, hi)
    return a, tau, 2 * math.pi / a

def board():
    Ms = GS ** 0.25 * MP / math.sqrt(4 * math.pi * VOL)
    need = dict(E3_lepto_tau_max=math.log(Ms / 1.3e10) / (2 * math.pi), seesaw_tau=math.log(Ms / 6e14) / (2 * math.pi),
                seesaw_S_given=3.3, flavour_tau=math.log(1 / 0.004) / (2 * math.pi))
    return Ms, need

if __name__ == '__main__':
    pts, lab, V, compact, res = run(); Ms, need = board()
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        assert len(pts) - 3 == 7 and [lab[i] for i in compact] == ['k1', 'k2', 'k7', 'k9']
        for r in res:
            assert all(r['D3'][k] == r['S'][k]['D3'] for k in r['D3']), 'D^3 = 12 - n (K_D^2) cross-check'
            assert sum(r['S'][k]['n'] for k in r['S']) > 0
        lo, t, xh = lvs_tau(1.0); assert abs(lo - 1.847) < 0.01, lo          # engine convention (lambda = 1) reproduced
        assert abs(need['E3_lepto_tau_max'] - 1.86) < 0.05
        print('TEST PASS', len(res), 'triangulation(s)'); sys.exit()
    print(f'junior: {[lab[i] for i in range(3, len(lab))]}  compact: {[lab[i] for i in compact]}  triangulations: {len(res)}')
    for r in res:
        print('--')
        for k, s in r['S'].items():
            lam = (1 / 3) * math.sqrt(2 / s['D3']) if s['D3'] > 0 else None
            tt = lvs_tau(lam) if lam else None
            print(f"{k}: {s['name']:<10} n={s['n']} curves {s['selfint']} D^3={r['D3'][k]} dP={s['delPezzo']} diag={r['diagonal'][k]}"
                  + (f" lambda={lam:.3f} tau_LVS={tt[1]:.2f}" if lam else ''))
        print('kappa (compact):', {''.join(x): int(v) for x, v in r['kappa'].items()})
    for lam, nm in ((1.0, 'engine lambda=1'), ((1/3)*math.sqrt(2/7), 'dP2 D^3=7'), ((1/3)*math.sqrt(2/6), 'dP3 D^3=6')):
        lo_, t2, xh = lvs_tau(lam); a, ta, Nn = a_for_vol(lam)
        Vself = 3 * lam * W0 * math.sqrt(t2) / (4 * 2 * math.pi) * math.exp(2 * math.pi * t2)
        print(f'{nm}: xi_hat {xh:.3f} tau(a=2pi) {t2:.3f} -> Vol_self(A=1) {Vself:.2e} | Vol fixed 6.74e4 needs a={a:.3f} (N={Nn:.2f}) tau={ta:.3f}; '
              + 'rungs M_s e^{-a tau}: ' + ', '.join(f'N={k}: {Ms*math.exp(-2*math.pi/k*lvs_tau(lam,2*math.pi/k)[1]):.1e}' for k in (1, 2, 3, 4, 5)))
    print(f'M_s = {Ms:.3e}; needs (tau): ' + ', '.join(f'{k} {v:.3f}' for k, v in need.items()))
