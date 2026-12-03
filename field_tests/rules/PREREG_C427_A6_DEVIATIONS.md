# Deviations for PREREG_C427_A6 (written before the rerun)
D1 (2 Dec 2026 22:00): the first run required the Nelder-Mead success flag, which is False when fatol (1e-34) is below float
precision; the minimum itself was found (V_min = -6e-30 at Minkowski, Hessian positive). Flag dropped; minimum = positive Hessian + Vol bounded.
The pass test is unchanged.
