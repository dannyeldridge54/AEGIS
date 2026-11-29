# DEVIATIONS for PREREG_D2533_SET1 (written before any rerun)
D1 (29 Nov, after run 1 crashed in Part B before printing anything): the truncated second-order eps_H = eps_V - 4/3 eps_V^2 + 2/3 eps_V eta_V never
reaches 1 on any branch (the expansion breaks down where eps ~ 1), so step (iii) "end where eps_H = 1" has no root. Fix: end of inflation where
eps_V = 1 (the D2510 fitter's own end point); steps (i), (ii), (iv) unchanged; pass criteria unchanged. Recorded as a lesson: the second-order
formula cannot fix the END of inflation, only the observable window.
