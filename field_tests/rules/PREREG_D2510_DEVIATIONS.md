# PREREG D2510 — DEVIATIONS (after run 1, before any rerun)
Run 1 (partial; output not saved by the script before the crash): branches a, b printed; c crashed.
D1. Crash in the TESTER for branch c: the exact background run starts at a fixed y (ug[-400], y ~ 330), and on the E_2 gradient plateau (1/y^3 approach) the number of e-folds from there to the end is
    ~ y^3 / (18 x 5.23) ~ 4e5 > the 5000-e-fold span, so the end event never fired. Fix (code only): the tester starts where the FITTER's N(y) = 70 (same for every branch).
D2. R2 root bracket [0, Cmax] had no sign change for a, b: the tilt that raises n_s has the other sign. Fix (code only): bracket [-Cmax, +Cmax].
D3. NOT changed (integrity): R1's fitter/tester tolerance. Run 1 showed branch a fitter vs tester: dn_s = 8.4e-4 (inside 1e-3) but dr = 5.4% (outside 5%) — the known O(eps) gap between
    first-order slow roll and the exact solution. The lock's rule stands: R1 stays VOID where it fails; the board will quote the TESTER's (exact) numbers for R1 with that label. The tester
    reproduces D2454's control exactly (n_s 0.95919 / 0.96295, r 4.213e-4 / 3.470e-4 for branch a), which is its independent validation.
D4. (After rerun 1, before rerun 2.) R2 still had no root: the fitter's own N* search fails (raises) for large |C| (the tilt destroys the plateau), so brentq's end points errored. Fix (code only):
    scan C over +-[1e-10, Cmax] on a log grid (40 points each sign), keep only C where the fitter succeeds, take the first sign change of n_s(55) - 0.9684 nearest C = 0, and solve there.
    If none exists, R2 = "no tilt of this form reaches n_s = 0.9684 at N* = 55" (a result, reported). R1 unchanged (VOID where the lock says; tester numbers quoted).
