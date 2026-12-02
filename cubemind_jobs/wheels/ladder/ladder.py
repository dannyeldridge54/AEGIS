import numpy as np, itertools, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
def e(i, n): v = np.zeros(n); v[i] = 1; return v
def closure(simple):
    roots = {tuple(np.round(r, 6)) for r in simple} | {tuple(np.round(-r, 6)) for r in simple}; frontier = list(roots)
    S = [np.array(s) for s in simple]
    while frontier:
        new = []
        for r in frontier:
            r = np.array(r)
            for s in S:
                t = tuple(np.round(r - 2 * r @ s / (s @ s) * s, 6))
                if t not in roots: roots.add(t); new.append(t)
        frontier = new
    return np.array(sorted(roots))
def coxeter_plane(simple):
    n = len(simple[0]); C = np.eye(n)
    for s in simple: s = np.array(s); C = C @ (np.eye(n) - 2 * np.outer(s, s) / (s @ s))
    w, V = np.linalg.eig(C); h = None; best = None
    for k in range(len(w)):
        ang = np.angle(w[k])
        if ang > 1e-6 and (best is None or ang < best): best, h = ang, k
    v = V[:, h]; u_, w_ = np.real(v), np.imag(v); u_ = u_ / np.linalg.norm(u_); w_ = w_ - (w_ @ u_) * u_; w_ = w_ / np.linalg.norm(w_); return u_, w_, round(2 * np.pi / best)
half = np.full(8, 0.5)
E8s = [half * np.array([1, -1, -1, -1, -1, -1, -1, 1]), e(0, 8) + e(1, 8), e(1, 8) - e(0, 8), e(2, 8) - e(1, 8), e(3, 8) - e(2, 8), e(4, 8) - e(3, 8), e(5, 8) - e(4, 8), e(6, 8) - e(5, 8)]
L = [('SU(3)  (A2)\ncolour, the hexagon', [e(0, 3) - e(1, 3), e(1, 3) - e(2, 3)], (0, 1)),
     ('SU(4)  (A3)\nPati-Salam: lepton = 4th colour', [e(0, 4) - e(1, 4), e(1, 4) - e(2, 4), e(2, 4) - e(3, 4)], (0, 1)),
     ('SO(10)  (D5)\none family in one multiplet', [e(i, 5) - e(i + 1, 5) for i in range(4)] + [e(3, 5) + e(4, 5)], (0, 1)),
     ('E6\nexceptional GUT', E8s[:6], (2, 3)),
     ('E8\ncontains all of the above', E8s, (2, 3))]
fig, ax = plt.subplots(1, 5, figsize=(25, 5.8), facecolor='black'); out = []
for a, (name, simple, a2) in zip(ax, L):
    R = closure(simple); u, v, h = coxeter_plane(simple); P = np.c_[R @ u, R @ v]
    sub = closure([simple[a2[0]], simple[a2[1]]]); idx = [i for i, r in enumerate(R) if any(np.allclose(r, s) for s in sub)]
    for i, j in itertools.combinations(range(len(R)), 2):
        if abs(R[i] @ R[j] - 1) < 1e-6: a.plot(*P[[i, j]].T, color='#7fdbff', lw=0.25 if len(R) > 100 else 0.6, alpha=0.5)
    a.scatter(P[:, 0], P[:, 1], s=14 if len(R) > 100 else 40, color='white', zorder=3)
    a.scatter(P[idx, 0], P[idx, 1], s=60, color='#ff4136', zorder=4)
    a.set_title(f'{name}\n{len(R)} roots', color='white', fontsize=12); a.set_aspect('equal'); a.axis('off'); out.append((name.split()[0], len(R), h))
fig.suptitle('The unification ladder: each symmetry contains the one before (red = the SU(3) colour hexagon, carried inside every rung)', color='white', fontsize=15)
plt.tight_layout(); plt.savefig('unification_ladder.png', dpi=100, facecolor='black'); print(out)
