"""C61a: D7 tadpole. Residual class W = 8 D0 - sum_a N_a (D_a + D_a') must be effective (and even for a Whitney brane, [W] = 2[eta]).
Effectiveness test (sufficient): W linearly equivalent to a nonnegative combination of prime divisors (plain toric + copies).
Linear relations: the toric GLSM relations, pulled back (each cluster ray = sum of its 4 copies)."""
exec(open('c60_common.py').read())
pts = np.array(cy.triangulation().points()); n = pts.shape[0]; Q = pts[1:].T   # linear relations: sum_r <e_i, v_r> D_r = 0 (i = 1..4)
nrel = Q.shape[0]
assert np.allclose(np.einsum('ir,rjk->ijk', Q, K[1:, :, :]), 0) if 'K' in dir() else True
def eff(Wvec):
    # variables: c_x >= 0 over prime classes x (33 minus origin), t_r free over toric relations; c - (W + t.R) = 0
    prim = [x for x in range(m) if lab[x][0] != 0]
    R = np.zeros((nrel, m))
    for i in range(nrel):
        for r in range(1, n):
            if r in CL:
                for k in range(4): R[i, cop[(r, k)]] = Q[i, r - 1]
            else: R[i, lab.index((r, -1))] = Q[i, r - 1]
    Aeq = np.hstack([np.eye(m)[:, prim], -R.T]); lp = linprog(np.zeros(len(prim) + nrel), A_eq=Aeq, b_eq=Wvec,
           bounds=[(0, None)]*len(prim) + [(None, None)]*nrel, method='highs')
    return lp.status == 0
D0 = I[lab.index((1, -1))]
print('sanity: 8 D0 effective', eff(8*D0), '; -D0 effective', eff(-D0))
res = {}
for vis in (((15, 3), (16, 2)), ((17, 3), (18, 2)), ((16, 3), (15, 2))):
    for hid_r, Nh in [(None, 0)] + [(r, N) for r in CL for N in (2, 3, 4, 5, 6)]:
        W = 8*D0.copy()
        for r, N in vis: W -= N*(I[cop[(r, 0)]] + I[cop[(r, 1)]])
        if hid_r: W -= Nh*(I[cop[(hid_r, 2)]] + I[cop[(hid_r, 3)]])
        res[str((vis, hid_r, Nh))] = eff(W)
okv = {k: v for k, v in res.items() if v}
print('configs tested', len(res), 'effective', len(okv)); print([k for k in list(okv)[:8]])
print('visible-only effective:', {str(v): res[str((v, None, 0))] for v in (((15, 3), (16, 2)), ((17, 3), (18, 2)), ((16, 3), (15, 2)))})
json.dump(res, open('C61_D7tadpole.json', 'w'), indent=1)
