"""C65d: f3bb Pati-Salam on big divisors. U(4) on invariant A (clean: I_S = 0, F^2 < 0, D-term in the curve cone); SU(2)_L, SU(2)_R as Sp(1)
(two branes = image, F = 0) on SPIN invariant divisors B, C, or as U(2) with clean flux. Families: (4,2_L) n_L = int D_A D_B F_A (Sp) = +-3,
(4bar,2_R) n_R = int D_A D_C F_A = -+3. Breaking pair needs A-C with 2g-2 != -2; Higgs needs B and C to meet. Tadpole 4 c_A + bulk <= room."""
import json, sys, itertools, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from fold_wheel import FoldWheel
T = json.load(open('C65_f3bb_toric.json')); FOLD = dict(o7_ray=T['ray_of']['4'], clusters={int(k): v for k, v in T['clusters'].items()}, pair=((0, 1),), h11_minus=5, h21_minus=14)
W = FoldWheel(T['coords'], **FOLD); W.guardrails(); room = W.room()['room']; Ke, I, lab, m = W.Ke, W.I, W.lab, W.m
O = W.O; eO = I[O]; S = W.S
even = [I[x] for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, W.o7)] + [I[W.cop[(r, 0)]] + I[W.cop[(r, 1)]] for r in W.CL]
pl = [x for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, W.o7)]
spin = [x for x in pl if np.allclose(np.mod(Ke[x, x], 2), 0)]
def U_cands(a):
    G = W.lat(a, even); k = min(len(G), 10); C = np.array(list(itertools.product((-1, 0, 1), repeat=k)), dtype=float); G = G[:k]
    F = C @ G + 0.5*I[a]; MF = F @ Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
    Fp = -(F @ S.T); IS = -0.5*(((F - Fp) @ Ke[a]) @ I[a] + MF @ eO)
    ok = (np.abs(IS) < 1e-9) & (F2 < -1e-9); idx = np.argsort(-F2[ok])
    return F[ok][idx][:400], (-0.5*F2[ok])[idx][:400]
res = []
for A in pl:
    Fs, cs = U_cands(A)
    if not len(Fs): continue
    MF = Fs @ Ke[A]
    for b, c in itertools.permutations([s for s in spin if s != A and np.any(np.abs(Ke[A, s]) > 1e-9)], 2):
        g2 = W.genus_term(A, c)
        if g2 == -2: continue                                         # breaking pair needs a non-rational or reducible A-C curve
        nL = MF @ I[b]; nR = MF @ I[c]
        hit = np.where((np.abs(np.abs(nL) - 3) < 1e-9) & (np.abs(nL + nR) < 1e-9) & (4*cs + W.bulk <= room))[0]
        for h in hit[:20]:
            if W.jointJ([(A, Fs[h])]):
                res.append(dict(U4=lab[A][0], SpL=lab[b][0], SpR=lab[c][0], nL=float(nL[h]), nR=float(nR[h]), AC_2g2=g2,
                                BC_meet=bool(np.any(np.abs(Ke[b, c]) > 1e-9)), BC_2g2=W.genus_term(b, c) if np.any(np.abs(Ke[b, c]) > 1e-9) else None,
                                budget=float(4*cs[h] + W.bulk), room=room, F=Fs[h].tolist())); break
uniq = {}
for r in res: uniq.setdefault((r['U4'], r['SpL'], r['SpR']), r)
print('spin divisors', [lab[s][0] for s in spin], '| PS (U4 big, Sp(1)xSp(1) on spin) with a breaking curve:', len(uniq))
for k, r in sorted(uniq.items(), key=lambda t: t[1]['budget'])[:12]: print(k, 'budget %.2f / %.0f' % (r['budget'], room), 'A-C 2g-2', r['AC_2g2'], 'B-C meet', r['BC_meet'], r['BC_2g2'])
json.dump(list(uniq.values()), open('C65_f3bb_PS_big.json', 'w'), indent=1, default=float)
