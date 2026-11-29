# DEVIATIONS for PREREG_D2533_SET1 (written before any rerun)
D1 (29 Nov, after run 1 crashed in Part B before printing anything): the truncated second-order eps_H = eps_V - 4/3 eps_V^2 + 2/3 eps_V eta_V never
reaches 1 on any branch (the expansion breaks down where eps ~ 1), so step (iii) "end where eps_H = 1" has no root. Fix: end of inflation where
eps_V = 1 (the D2510 fitter's own end point); steps (i), (ii), (iv) unchanged; pass criteria unchanged. Recorded as a lesson: the second-order
formula cannot fix the END of inflation, only the observable window.
D2 (after run 2): with the end at eps_V = 1, the second-order eps_H goes NEGATIVE in the last e-fold (eta_V is large and negative there), so
dN = dphi/sqrt(2 eps_H) is undefined. No further patching: Part B is recorded as FAIL by breakdown (the lock's FAIL branch: the fitter cannot be
fixed by the next order). Part A (unaffected, never printed) is run alone once, unchanged.
