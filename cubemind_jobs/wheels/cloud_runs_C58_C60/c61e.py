"""C61e: Pati-Salam U(4) x U(2)_L x U(2)_R on the Z11 copies (k=0), all 32 sigma-odd B-fields.
Y = T3R + (B-L)/2 lies inside SU(4) x SU(2)_R: massless regardless of the Stuckelberg masses of the U(1)s.
Gates: three (4, 2bar_L) and three (4bar, 2_R) families: I(A,B) = +-3 and I(A,C) = -+3 (opposite chirality, so SU(4) is anomaly-free);
images on disjoint copies (no sym/antisym exotics; copies miss the O7); F^2 <= 0; one J in the curve cone for all three D-terms;
tadpole 4 c_A + 2 c_B + 2 c_C + 4.68 <= 13."""
exec(open('c60_common.py').read())
stk = [cop[(r, 0)] for r in CL]; res = []
for beta in itertools.product((0, 1), repeat=5):
    B = Bfield(beta); C = {a: sorted(curly(a, B), key=lambda t: t[0])[:50] for a in stk}
    for A in stk:
        for Bs, Cs in itertools.permutations([s for s in stk if s != A and np.any(np.abs(Ke[A, s]) > 1e-9)], 2):
            best = None
            for (ca, Fa), (cb, Fb) in itertools.product(C[A], C[Bs]):
                Iab = float(Fa @ Ke[A] @ I[Bs] - Fb @ Ke[Bs] @ I[A])
                if abs(abs(Iab) - 3) > 1e-9 or 4*ca + 2*cb + 4.68 > 13: continue
                for cc, Fc in C[Cs]:
                    tot = 4*ca + 2*cb + 2*cc + 4.68
                    if tot > 13 + 1e-9 or (best and tot >= best['total']): continue
                    Iac = float(Fa @ Ke[A] @ I[Cs] - Fc @ Ke[Cs] @ I[A])
                    if abs(Iac + Iab) > 1e-9: continue
                    Ibc = float(Fb @ Ke[Bs] @ I[Cs] - Fc @ Ke[Cs] @ I[Bs])
                    ok, J = joint_J_curve([(A, Fa), (Bs, Fb), (Cs, Fc)])
                    if ok: best = dict(beta=beta, U4=lab[A], U2L=lab[Bs], U2R=lab[Cs], I_AB=Iab, I_AC=Iac, I_BC=Ibc, total=float(tot), Fa=Fa.tolist(), Fb=Fb.tolist(), Fc=Fc.tolist(), J=J.tolist())
            if best: res.append(best)
res.sort(key=lambda x: x['total']); print('Pati-Salam models (3 families, anomaly-free, D-terms in curve cone, tadpole OK):', len(res))
for x in res[:8]: print({k: v for k, v in x.items() if k not in ('Fa', 'Fb', 'Fc', 'J')})
json.dump(res, open('C61_PatiSalam.json', 'w'), indent=1, default=float)
