"""C61b: U(3) on the big invariant divisors with hypercharge room (D2 10, D4 3, D5 15, D7 13), all 32 sigma-odd B-fields.
curly F = D/2 + L - B, L sigma-even integral; image curly F' = -sigma(curly F); I_S = -1/2 (int D D (F - F') + int D D_O7 F) = 0; F^2 <= 0; D-term in the curve cone."""
exec(open('c60_common.py').read())
O = lab.index((1, -1)); eO = I[O]
even = [I[x] for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, 1)] + [I[cop[(r, k)]] + I[cop[(r, k + 1)]] for r in CL for k in (0, 2)]
def evlat(a):
    sel, R = [], []
    for g_ in even:
        rr = Ke[a] @ g_
        if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(g_)
    return np.array(sel)
out = {}
for r in (2, 4, 5, 7):
    a = lab.index((r, -1)); G = evlat(a); best = None
    rng = (-1, 0, 1); C = np.array(list(itertools.product(rng, repeat=min(len(G), 11))), dtype=float); G = G[:C.shape[1]]
    for beta in itertools.product((0, 1), repeat=5):
        B = Bfield(beta) + Bfield(beta, 2)*0
        F = C @ G + 0.5*I[a] - B; MF = F @ Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
        Fp = -(F @ S.T); Iaap = np.einsum('ij,j->i', (F - Fp) @ Ke[a], I[a]); IS = -0.5*(Iaap + MF @ eO)
        mk = (np.abs(IS) < 1e-9) & (F2 < -1e-9)
        for f, c in sorted(zip(F[mk], -0.5*F2[mk]), key=lambda t: t[1])[:40]:
            if best and c >= best[0]: break
            if joint_J_curve([(a, f)])[0]: best = (float(c), beta); break
    out[r] = best; print('D%d' % r, 'cheapest clean U(N) flux per brane (cost, beta):', best, ' -> U(3) total', None if not best else 3*best[0], flush=True)
json.dump({str(k): v for k, v in out.items()}, open('C61_bigdivisor_U3.json', 'w'), indent=1)
