"""C63c: Pati-Salam with U(4) on a big invariant divisor A (D4 or D7) and SU(2)_L, SU(2)_R as Sp(1) stacks on invariant divisors B, C with curly F = 0
(reached with sigma-odd B-field; Sp needs brane = image). Families: int D_A D_B F_A = +-3 [(4,2_L)], int D_A D_C F_A = -+3 [(4bar,2_R)];
U(4) clean (I_S = 0); D-term of A in the curve cone; tadpole 4 c_A + 4.68 <= 13. Report the A-C curve (2g-2) for the breaking Higgs."""
exec(open('c60_common.py').read())
O = lab.index((1, -1)); eO = I[O]
oddh = [0.5*(I[cop[(r, k)]] - I[cop[(r, k + 1)]]) for r in CL for k in (0, 2)]
even = [I[x] for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, 1)] + [I[cop[(r, k)]] + I[cop[(r, k + 1)]] for r in CL for k in (0, 2)]
pl = [x for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, 1)]
def evlat(a):
    sel, R = [], []
    for g_ in even:
        rr = Ke[a] @ g_
        if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(g_)
    return np.array(sel)
def Bvec(bits): return sum((b*v for b, v in zip(bits, oddh)), np.zeros(m))
# which plain divisors can have curly F = 0, and for which B-fields (10 odd half-classes)
spB = {}
for bits in itertools.product((0, 1), repeat=10):
    B = Bvec(bits)
    for c in pl:
        G = evlat(c); tgt = -((0.5*I[c] - B) @ Ke[c])
        sol = np.linalg.lstsq((G @ Ke[c]).T, tgt, rcond=None)[0]
        if np.allclose((sol @ G) @ Ke[c], tgt, atol=1e-9) and np.allclose(sol, np.round(sol), atol=1e-9): spB.setdefault(bits, []).append(c)
print('B-fields allowing at least one Sp(1) divisor:', len(spB), '| divisors seen:', sorted({lab[c][0] for v in spB.values() for c in v}))
res = []
for bits, sps in spB.items():
    B = Bvec(bits)
    for Ar in (4, 7):
        A = lab.index((Ar, -1)); G = evlat(A); k = min(len(G), 11)
        C_ = np.array(list(itertools.product((-1, 0, 1), repeat=k)), dtype=float); G = G[:k]
        F = C_ @ G + 0.5*I[A] - B; MF = F @ Ke[A]; F2 = np.einsum('ij,ij->i', MF, F)
        Fp = -(F @ S.T); Iaap = ((F - Fp) @ Ke[A]) @ I[A]; IS = -0.5*(Iaap + MF @ eO)
        mk = (np.abs(IS) < 1e-9) & (F2 < -1e-9) & (4*(-0.5*F2) + 4.68 <= 13 + 1e-9)
        for b, c in itertools.permutations([s for s in sps if s != A], 2):
            nB = MF[mk] @ I[b]; nC = MF[mk] @ I[c]
            hit = np.where((np.abs(np.abs(nB) - 3) < 1e-9) & (np.abs(nB + nC) < 1e-9))[0]
            for h in hit[:3]:
                f = F[mk][h]
                if not joint_J_curve([(A, f)])[0]: continue
                tAC = float(np.einsum('ijk,i,j,k', Ke, I[A], I[c], I[A] + I[c])); meetBC = bool(np.any(np.abs(Ke[b, c]) > 1e-9))
                res.append(dict(B=bits, U4='D%d' % Ar, Sp_L='D%d' % lab[b][0], Sp_R='D%d' % lab[c][0], cost=float(4*(-0.5*f @ Ke[A] @ f)) + 4.68,
                                AC_2g2=tAC, BC_meet=meetBC, F=f.tolist())); break
uniq = {}
for r in res: uniq.setdefault((r['U4'], r['Sp_L'], r['Sp_R']), r)
print('PS (big-divisor U4, Sp(1)xSp(1)) models:', len(res), 'distinct placements:', len(uniq))
for k, r in sorted(uniq.items(), key=lambda t: t[1]['cost'])[:10]: print(k, 'budget %.2f' % r['cost'], 'A-C 2g-2', r['AC_2g2'], 'B-C meet', r['BC_meet'])
json.dump(res[:400], open('C63_PS_big.json', 'w'), indent=1, default=float)
