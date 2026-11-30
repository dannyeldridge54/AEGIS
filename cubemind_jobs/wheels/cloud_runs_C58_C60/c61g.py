"""C61g: Whitney flux F_W (sigma-odd: combinations of E_r^k - E_r^k+1, as an invariant single brane requires) chosen to cancel the
Whitney-sector doublets: int D_a W F_W = int D_a W F_a for a = U4, U2L, U2R (so I_aW = 0 for all three). Integer and half-integer
coefficients; report the smallest, with the induced D3 cost -1/2 int_W F_W^2 (smooth formula, approximate)."""
exec(open('c60_common.py').read())
ps = json.load(open('C61_PatiSalam.json')); D0 = I[lab.index((1, -1))]
odd = [I[cop[(r, k)]] - I[cop[(r, k + 1)]] for r in CL for k in (0, 2)]; O = np.array(odd)
res = []
for x in ps[:12]:
    A, Bs, Cs = cop[tuple(x['U4'])], cop[tuple(x['U2L'])], cop[tuple(x['U2R'])]
    Fa, Fb, Fc = map(np.array, (x['Fa'], x['Fb'], x['Fc']))
    W = 8*D0 - 4*(I[A] + I[sig[A]]) - 2*(I[Bs] + I[sig[Bs]]) - 2*(I[Cs] + I[sig[Cs]]) - 4*(I[cop[(14, 2)]] + I[cop[(14, 3)]])
    M = np.array([[np.einsum('ijk,i,j,k', Ke, I[d], W, o) for o in odd] for d in (A, Bs, Cs)])
    t = np.array([np.einsum('ijk,i,j,k', Ke, I[d], W, F) for d, F in ((A, Fa), (Bs, Fb), (Cs, Fc))])
    best = None
    for step in (1.0, 0.5):
        for cvec in itertools.product(np.arange(-3, 3.01, step), repeat=4):
            pass
    # solve exactly: the 3x10 system; enumerate small coefficients only on the columns that matter
    cols = [j for j in range(10) if np.any(np.abs(M[:, j]) > 1e-9)]
    for step in (1.0, 0.5):
        for cv in itertools.product(np.arange(-4, 4.01, step), repeat=len(cols)):
            c = np.zeros(10); c[cols] = cv
            if not np.allclose(M @ c, t, atol=1e-9): continue
            Fw = c @ O; cost = float(-0.5*np.einsum('ijk,i,j,k', Ke, W, Fw, Fw))
            if best is None or abs(cost) < abs(best['cost']): best = dict(step=step, coeffs=c.tolist(), cost=cost)
        if best: break
    res.append(dict(U4=x['U4'], U2L=x['U2L'], U2R=x['U2R'], beta=x['beta'], base_total=x['total'], whitney_flux=best,
                    total_with_W=(x['total'] + best['cost']) if best else None, cols=len(cols)))
    print(res[-1]['U4'], res[-1]['U2L'], res[-1]['U2R'], res[-1]['beta'], 'columns', len(cols), 'F_W:', best and (best['step'], best['cost']), 'total', res[-1]['total_with_W'], flush=True)
json.dump(res, open('C61_PS_whitney_flux.json', 'w'), indent=1, default=float)
