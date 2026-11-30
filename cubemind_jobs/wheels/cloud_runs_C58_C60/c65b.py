"""C65b: h21 split for f3bb by the parity of x4 (sigma: x4 -> -x4), Jacobian ring of a generic sigma-even W at degree d (same code as C53)."""
src = open('fold_agent_chi.py').read().split("out = {'validation': {}}")[0]; exec(src)
wX, dX = (25, 10, 9, 11, 55), 110
W = generic_poly(wX, dX, allowed=lambda m: m[4] % 2 == 0, seed=7)
src2 = open('fold_agent_chi.py').read(); fn = src2[src2.index('def jac_dim_parity'):src2.index('he = jac_dim_parity')]; exec(fn)
he = jac_dim_parity(W, wX, dX, 0); ho = jac_dim_parity(W, wX, dX, 1)
print('Jacobian degree-d: even-x4', he, 'odd-x4', ho, 'total', he + ho, '(h21 = 19; polynomial part, non-polynomial = 19 - total)')
