"""C59d: massless hypercharge on the copy stacks. Stacks a (U3) and c (U1) on E16^0, b (U2) and d (U1) on E15^0.
Odd Stuckelberg: 3 q_a + q_c = 0, 2 q_b + q_d = 0.  |Y(Q_L)| = |q_a - q_b| = 1/6.
Even Stuckelberg: 3 q_a i_*(F_a - F_c) + 2 q_b i_*(F_b - F_d) = 0 (paired with all sigma-even classes).
No exotic a-c or b-d matter (their Y = 4 q_a, 3 q_b): int E16 E16 dA = 0 and int E15 E15 dB = 0, with dA = F_a - F_c != 0."""
import numpy as np, itertools, json
z = np.load('C59_ring.npz'); Ke = z['Ke']; lab = [tuple(map(int, x)) for x in z['lab']]; sig = z['sig']; m = len(lab)
S = np.zeros((m, m)); S[sig, range(m)] = 1; Pe = (np.eye(m) + S)/2
A, B = lab.index((16, 0)), lab.index((15, 0)); I = np.eye(m)
def basis_for(a):
    sel, R = [], []
    for x in range(m):
        rr = Ke[a] @ I[x]
        if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(I[x])
    return np.array(sel)
GA, GB = basis_for(A), basis_for(B); found = []
for qa, qb in ((-1/3, -1/2), (1/3, 1/2), (-1/3, -1/6 - 1/3 + 1/3), (1/3, 1/6)):
    if abs(abs(qa - qb) - 1/6) > 1e-9: continue
    for ca in itertools.product(range(-3, 4), repeat=len(GA)):
        dA = np.array(ca) @ GA
        if not np.any(np.abs(Ke[A] @ dA) > 1e-9) or abs(Ke[A, A] @ dA) > 1e-9: continue
        vA = 3*qa*(Pe @ (Ke[A] @ dA))
        for cb in itertools.product(range(-3, 4), repeat=len(GB)):
            dB = np.array(cb) @ GB
            if abs(Ke[B, B] @ dB) > 1e-9: continue
            if np.allclose(vA + 2*qb*(Pe @ (Ke[B] @ dB)), 0, atol=1e-9):
                found.append(dict(qa=qa, qb=qb, cA=list(ca), cB=list(cb)))
print('massless-Y flux splittings with no a-c / b-d exotics:', len(found)); print(found[:5])
json.dump(found[:200], open('C59_hypercharge.json', 'w'), indent=1)
