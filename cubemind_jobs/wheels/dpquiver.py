"""Wheel module (C122): the D3-brane quiver at a del Pezzo point, derived from the geometry (no lookup).
Surface S with Picard lattice (intersection form Q, canonical class K). A strong exceptional collection of line bundles E_1..E_n gives the fractional branes;
chi(E_i, E_j) = chi(S, E_j - E_i) with Riemann-Roch chi(L) = 1 + (L.L - L.K)/2. Net chiral bifundamentals i -> j: A_ij = chi(E_j,E_i) - chi(E_i,E_j)
(antisymmetric part of the DUAL collection's Euler form X^-1; first attempt with X itself failed the control: P^2 gave 3,6,3).
CONTROL (E21): P^2 with O, O(1), O(2) must give the C^3/Z3 quiver: three nodes, 3 arrows each way round the triangle (AIQU / quiver.py).
Anomaly (= twisted tadpole) at node i: sum_j A_ji n_j - sum_j A_ij n_j + (D7 fundamentals - antifundamentals)_i = 0."""
import numpy as np, itertools, json, sys, os
def rr(L, Q, K): return 1 + (L @ Q @ L - L @ Q @ K)/2
def euler(E, Q, K):
    n = len(E); return np.array([[rr(np.array(E[j]) - np.array(E[i]), Q, K) for j in range(n)] for i in range(n)])
def arrows(E, Q, K):
    X = euler(E, Q, K); Y = np.rint(np.linalg.inv(X)).astype(int)   # fractional branes = dual collection: Euler form X^-1
    return (Y.T - Y).astype(int)                                     # A_ij > 0: A_ij arrows i -> j
P2 = dict(Q=np.array([[1]]), K=np.array([-3]), E=[[0], [1], [2]])
# dP1 = F1: basis (C, f) with C^2 = -1, C.f = 1, f^2 = 0, K = -2C - 3f. Collection O, O(f), O(C+f), O(C+2f) (standard strong exceptional on F1).
F1 = dict(Q=np.array([[-1, 1], [1, 0]]), K=np.array([-2, -3]), E=[[0, 0], [0, 1], [1, 1], [1, 2]])
def check_exceptional(S):
    X = euler(S['E'], S['Q'], S['K']); n = len(X)
    return bool(all(X[i, i] == 1 for i in range(n)) and all(X[j, i] == 0 for i in range(n) for j in range(i + 1, n)))
def control():
    A = arrows(**{k: P2[k] for k in ('E', 'Q', 'K')})
    ok = sorted(abs(A[i, j]) for i in range(3) for j in range(3) if i < j) == [3, 3, 3]
    return dict(PASS=bool(ok and check_exceptional(P2)), A=A.tolist())
def anomaly(A, n): return [int(sum(A[j, i]*n[j] for j in range(len(n))) - sum(A[i, j]*n[j] for j in range(len(n)))) for i in range(len(n))]
def ps_assignments(A, maxD7=12):
    """Pati-Salam on the dP quiver: put SU(4), SU(2)_L, SU(2)_R on three nodes (rank 4, 2, 2), the 4th node rank m (0..4).
    Families: |A(4 -> 2L)| left (4, 2b) or (4b, 2) and |A(4 -> 2R)| right; Higgs: arrows between 2L and 2R. D7 fundamentals cancel the leftover anomaly
    (count = sum |anomaly| = D7 intersections needed)."""
    out = []; N = len(A)
    for perm in itertools.permutations(range(N), 3):
        i4, iL, iR = perm; rest = [k for k in range(N) if k not in perm]
        for m in range(0, 5):
            n = [0]*N; n[i4], n[iL], n[iR] = 4, 2, 2
            for k in rest: n[k] = m
            an = anomaly(A, n); fam_L = abs(A[i4, iL]) or abs(A[iL, i4]); fam_R = abs(A[i4, iR]) or abs(A[iR, i4])
            higgs = abs(A[iL, iR]) + abs(A[iR, iL])
            out.append(dict(nodes=dict(SU4=i4, SU2L=iL, SU2R=iR, other=rest), m=m, ranks=n, families_L=fam_L, families_R=fam_R, higgs=higgs,
                            D7_needed=int(sum(abs(x) for x in an))//2, anomaly=an))
    return out
if __name__ == '__main__':
    c = control(); print('control P^2 -> C^3/Z3:', c)
    if not c['PASS']: sys.exit('control failed - no verdict')
    print('F1 collection exceptional:', check_exceptional(F1))
    A = arrows(F1['E'], F1['Q'], F1['K']); print('dP1 arrows (A_ij > 0: i -> j):\n', A, '\n total chiral fields:', int(np.abs(A).sum()//2))
    print('equal-rank anomaly-free:', anomaly(A, [1, 1, 1, 1]))
    S = ps_assignments(A); good = [s for s in S if s['families_L'] == 3 and s['families_R'] == 3]
    print('PS assignments:', len(S), ' with 3 left AND 3 right families:', len(good))
    best = sorted(S, key=lambda s: (-(min(s['families_L'], 3) + min(s['families_R'], 3)), -s['higgs'] > 0, s['D7_needed']))[:6]
    for s in best: print(' ', s)
    json.dump(dict(control=c, arrows=A.tolist(), ps=S), open('cloud_runs/C122_dP1_quiver.json', 'w'), indent=1, default=int)

def dPn(n):
    """dP_n, n = 2, 3: Pic basis (H, E_1..E_n), Q = diag(1, -1, ..., -1), K = -3H + sum E_i."""
    Q = np.diag([1] + [-1]*n); K = np.array([-3] + [1]*n); return Q, K
def search(n, box=2, maxq=60):
    """find exceptional sequences of n+3 line bundles (starting at O) whose dual quiver is anomaly-free at equal ranks; distinct quivers up to relabelling."""
    Q, K = dPn(n); cands = [np.array(v) for v in itertools.product(range(-box, box + 1), repeat=n + 1) if any(v)]
    cands = [c for c in cands if c[0] >= 0]; quivers = {}
    def ext(seq):
        if len(quivers) >= maxq: return
        if len(seq) == n + 3:
            X = euler([list(s) for s in seq], Q, K)
            if abs(round(np.linalg.det(X))) != 1: return
            A = arrows([list(s) for s in seq], Q, K)
            if anomaly(A, [1]*(n + 3)) != [0]*(n + 3) or (np.abs(A) > 3).any(): return
            key = tuple(sorted(tuple(sorted(abs(int(x)) for x in row)) for row in A))
            quivers.setdefault(key, A); return
        for c in cands:
            if any((c == s).all() for s in seq): continue
            ok = all(rr(c - s, Q, K) >= 0 and rr(s - c, Q, K) == 0 for s in seq) and rr(np.zeros(n + 1), Q, K) == 1
            if ok: ext(seq + [c])
    ext([np.zeros(n + 1, int)]); return list(quivers.values())
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'scan':
    res = {}
    for n in (2, 3):
        qs = search(n); best = []
        for A in qs:
            S = ps_assignments(A); g = [s for s in S if s['families_L'] >= 3 and s['families_R'] >= 3]
            best.append(dict(fields=int(np.abs(A).sum()//2), ps33=len(g), maxLR=max((min(s['families_L'], 3) + min(s['families_R'], 3)) for s in S),
                             example=(min(g, key=lambda s: s['D7_needed']) if g else None), A=A.tolist()))
        res[f'dP{n}'] = best
        print(f'dP{n}: {len(qs)} distinct anomaly-free quivers from line-bundle collections; fields {[b["fields"] for b in best]}; '
              f'with 3L+3R PS families: {sum(1 for b in best if b["ps33"])}; best L+R {max(b["maxLR"] for b in best) if best else None}')
        for b in best:
            if b['example']: print('   ', b['fields'], 'fields:', {k: v for k, v in b['example'].items() if k != 'anomaly'})
    json.dump(res, open('cloud_runs/C122_dPn_quivers.json', 'w'), indent=1, default=int)

def sm_assignments(A):
    """U(3) x U(2) x U(1)^k on the nodes: left quark doublets = arrows between the 3- and 2-nodes; Higgs-like = arrows between the 2-node and a 1-node;
    right quarks = arrows between the 3-node and 1-nodes (total). Anomaly left over -> D7 count."""
    N = len(A); out = []
    for i3, i2 in itertools.permutations(range(N), 2):
        n = [1]*N; n[i3], n[i2] = 3, 2; ones = [k for k in range(N) if k not in (i3, i2)]
        QL = abs(A[i3, i2]); H = sum(abs(A[i2, k]) for k in ones); QR = sum(abs(A[i3, k]) for k in ones)
        an = anomaly(A, n); out.append(dict(U3=i3, U2=i2, QL=int(QL), QR=int(QR), higgs=int(H), D7_needed=int(sum(abs(x) for x in an))//2))
    return out
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'sm':
    Ad = {'dP1': [np.array(arrows(F1['E'], F1['Q'], F1['K']))]}
    R = json.load(open('cloud_runs/C122_dPn_quivers.json'))
    for k in ('dP2', 'dP3'): Ad[k] = [np.array(b['A']) for b in R[k]]
    res = {}
    for k, As in Ad.items():
        for A in As:
            S = sm_assignments(A); g = [s for s in S if s['QL'] == 3 and s['QR'] >= 6 and s['higgs'] >= 1]
            res.setdefault(k, []).append(dict(fields=int(np.abs(A).sum()//2), sm3=len(g), best=min(g, key=lambda s: s['D7_needed']) if g else max(S, key=lambda s: (s['QL'] == 3, s['QR'], s['higgs']))))
            print(k, int(np.abs(A).sum()//2), 'fields: SM with 3 Q_L, >= 6 right quarks, Higgs:', len(g), ' best', res[k][-1]['best'])
    json.dump(res, open('cloud_runs/C122_dPn_SM.json', 'w'), indent=1, default=int)

def trivial_cycles(host, n):
    """massless-U(1) room at a dP_n point of a host: the dP has n+1 two-cycles; the CY divisors restrict to it with pairing M_ab = D_a.D_b.D_dP.
    rank(M) = cycles seen globally; (n+1) - rank = local 2-cycles trivial in the CY -> U(1)s that can stay massless (hypercharge needs >= 1)."""
    import pickle; h, O7 = host.split(':'); c = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', 'ring_cache', f'{h}_{O7}.pkl'), 'rb')); st = c['state']; Ke, c2, lab, sig = st['Ke'], st['c2e'], st['lab'], st['sig']
    xs = [x for x in range(len(lab)) if lab[x][0] not in (0, st['o7']) and sig[x] == x and abs(Ke[x, x, x] - (9 - n)) < 1e-9 and abs(c2[x] - (2*n - 6)) < 1e-9]
    out = []
    for x in xs:
        M = Ke[:, :, x]; r = int(np.linalg.matrix_rank(np.round(M, 9))); out.append(dict(divisor=str(lab[x]), rank=r, trivial=(n + 1) - r))
    return out
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'u1':
    # control: the P^2 host (dP0 has 1 two-cycle, always seen by the CY: trivial must be 0)
    print('control P^2 host adf9c88ce30c:x1:', trivial_cycles('adf9c88ce30c:x1', 0))
    for host, n in (('042dbd0e33ec:x3', 1), ('1fc04cbda39d:x1', 1), ('02f107a598fb:x1', 1), ('8a75f0913562:x1', 3), ('76d81854c6a2:x3', 3), ('91c9405e7ede:x2', 3), ('d5123e4eaa00:x0', 3), ('a723d5aa1c7b:x2', 3)):
        print(f'{host} dP{n}:', trivial_cycles(host, n))
