"""C61c: Georgi-Glashow U(5) on D4 or D7, broken by a hypercharge flux trivial in X (Y room > 0) -> U(1)_Y massless.
Gates on the U(5) flux F: I_S = 0 (no 15), I_A = I_S + int D D_O7 F = 3 (three 10s), F^2 < 0, D-term in the curve cone.
5bar: a U(1) stack c (any copy or plain divisor) with net I(5, cbar) + I(5, c') = -3 (three 5bar; equal to the 10 count, so SU(5) anomaly-free).
Tadpole: 5 cost(F) + cost_c + Y-flux cost (<= 5/6, for F_Y^2 = -2) + bulk 4.68 <= 13."""
exec(open('c60_common.py').read())
import sys; sys.path.insert(0, '/home/claude/wheels'); import fold_wheel as fw; assert fw.positive_control()['PASS']
O = lab.index((1, -1)); eO = I[O]
even = [I[x] for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, 1)] + [I[cop[(r, k)]] + I[cop[(r, k + 1)]] for r in CL for k in (0, 2)]
def evlat(a):
    sel, R = [], []
    for g_ in even:
        rr = Ke[a] @ g_
        if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(g_)
    return np.array(sel)
others = [x for x in range(m) if lab[x][0] not in (0, 1) and (lab[x][1] in (-1, 0))]
res = []
for r in (2, 4, 5, 7):
    a = lab.index((r, -1)); G = evlat(a); k = min(len(G), 11)
    C = np.array(list(itertools.product((-1, 0, 1), repeat=k)), dtype=float); G = G[:k]
    for beta in itertools.product((0, 1), repeat=5):
        B = Bfield(beta); F = C @ G + 0.5*I[a] - B; MF = F @ Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
        Fp = -(F @ S.T); Iaap = ((F - Fp) @ Ke[a]) @ I[a]; IaO = MF @ eO; IS = -0.5*Iaap - fw.O7C*IaO; IA = -0.5*Iaap + fw.O7C*IaO   # C82 (D2629)
        mk = (np.abs(IS) < 1e-9) & (np.abs(np.abs(IA) - 3) < 1e-9) & (F2 < -1e-9)
        cand = sorted(zip(F[mk], -0.5*F2[mk], IA[mk]), key=lambda t: t[1])[:25]
        for Fa, ca, ia in cand:
            if 5*ca + 4.68 + 5/6 > 13: break
            if not joint_J_curve([(a, Fa)])[0]: continue
            for c in others:
                if not np.any(np.abs(Ke[a, c]) > 1e-9): continue
                cp = sig[c]
                for cc, Fc in sorted(curly(c, B, rng=(-1, 0, 1)) if lab[c][1] == 0 else [], key=lambda t: t[0])[:30] + \
                              ([] if lab[c][1] == 0 else [(float(-0.5*f @ Ke[c] @ f), f) for f in (C[:2000] @ G * 0 + 0.5*I[c] - B)[:1]]):
                    tot = 5*ca + cc + 5/6 + 4.68
                    if tot > 13 + 1e-9: continue
                    Fcp = -(S @ Fc)
                    n5 = float(Fa @ Ke[a] @ I[c] - Fc @ Ke[c] @ I[a]) + (float(Fa @ Ke[a] @ I[cp] - Fcp @ Ke[cp] @ I[a]) if cp != c else float(Fa @ Ke[a] @ I[c] + Fc @ Ke[c] @ I[a]))
                    if abs(abs(n5) - 3) > 1e-9 or np.sign(n5) == np.sign(ia): continue
                    ok, J = joint_J_curve([(a, Fa), (c, Fc)])
                    if ok: res.append(dict(D='D%d' % r, beta=beta, c=lab[c], I_10=float(ia), I_5=n5, total=float(tot), cost_U5=float(5*ca), cost_c=float(cc), Fa=Fa.tolist(), Fc=Fc.tolist())); break
        print('D%d' % r, beta, 'models so far', len(res), flush=True) if beta == (1, 1, 1, 1, 1) else None
res.sort(key=lambda x: x['total']); print('GUT models:', len(res))
for x in res[:6]: print({k: v for k, v in x.items() if k not in ('Fa', 'Fc')})
json.dump(res, open('C82_GUT.json', 'w'), indent=1, default=float)
