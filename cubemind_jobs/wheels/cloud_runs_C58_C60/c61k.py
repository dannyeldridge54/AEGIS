"""C61k: Pati-Salam with Higgs. All PS models with a bidoublet (|I_BC| >= 1); Whitney flux (sigma-odd, integer or half-integer) cancelling
I_AW, I_BW, I_CW with int_W F_W^2 <= 0 (SUSY-compatible) and budget total + cost <= 13 (hidden N = 4 on a k=2 copy pair in W)."""
exec(open('c60_common.py').read())
ps = json.load(open('C61_PatiSalam.json')); D0 = I[lab.index((1, -1))]
odd = [I[cop[(r, k)]] - I[cop[(r, k + 1)]] for r in CL for k in (0, 2)]; O = np.array(odd); good = []
for x in ps:
    if abs(x['I_BC']) < 0.5: continue
    A, Bs, Cs = cop[tuple(x['U4'])], cop[tuple(x['U2L'])], cop[tuple(x['U2R'])]
    Fa, Fb, Fc = map(np.array, (x['Fa'], x['Fb'], x['Fc']))
    hid = [r for r in CL if r not in (tuple(x['U4'])[0],)][0]
    W = 8*D0 - 4*(I[A] + I[sig[A]]) - 2*(I[Bs] + I[sig[Bs]]) - 2*(I[Cs] + I[sig[Cs]]) - 4*(I[cop[(14, 2)]] + I[cop[(14, 3)]])
    M = np.array([[np.einsum('ijk,i,j,k', Ke, I[d], W, o) for o in odd] for d in (A, Bs, Cs)])
    t = np.array([np.einsum('ijk,i,j,k', Ke, I[d], W, F) for d, F in ((A, Fa), (Bs, Fb), (Cs, Fc))])
    cols = [j for j in range(10) if np.any(np.abs(M[:, j]) > 1e-9)]; best = None
    for step in (1.0, 0.5):
        for cv in itertools.product(np.arange(-4, 4.01, step), repeat=len(cols)):
            c = np.zeros(10); c[cols] = cv
            if not np.allclose(M @ c, t, atol=1e-9): continue
            Fw = c @ O; F2 = float(np.einsum('ijk,i,j,k', Ke, W, Fw, Fw)); cost = -0.5*F2
            if F2 > 1e-9 or x['total'] + cost > 13 + 1e-9: continue
            if best is None or cost < best[1]: best = (c.tolist(), cost, step)
        if best: break
    if best: good.append(dict(U4=x['U4'], U2L=x['U2L'], U2R=x['U2R'], beta=x['beta'], I_BC=x['I_BC'], total=x['total'] + best[1], F_W=best))
good.sort(key=lambda g: g['total']); print('PS + Higgs + Whitney-clean models:', len(good))
for g_ in good[:6]: print({k: v for k, v in g_.items() if k != 'F_W'}, 'F_W cost', g_['F_W'][1], 'step', g_['F_W'][2])
json.dump(good, open('C61_PS_higgs_whitney.json', 'w'), indent=1, default=float)
