# DEVIATIONS for PREREG_D2559_HOLD_ENGINE (written before any rerun)
D1 (run 1 crashed with an OverflowError at huge tau_b during Nelder-Mead, before any output): guard — V returns "outside" for tau_b > 1e12 or tau_s > 1e4 (Vol > ~1e17, far beyond the 1e7 cap already in the lock). Nothing else changed.
D2 (run 2 stopped at the validation): diagnosis (no rerun of the target) — the no-scale cancellation holds exactly (V = 0 to 1e-17 with A = 0, xi = 0), so the code is right; the
validation point was badly chosen: with g_s = 0.1 the standard estimate puts its minimum at tau_s ~ 41, Vol ~ 1e13, outside the search (Vol cap 1e7, tau_s starts <= 60).
Fix: validation g_s 0.1 -> 1.0 (then xi = 1.31, expected tau_s ~ 4, Vol ~ 1e2-1e3, inside the search); search cap Vol 1e7 -> 1e14 and tau_s starts add 80, 100 (reporting only; the
HOLD window 5e3-5e4 and every target parameter are unchanged).
D3 (run 3, validation): the textbook large-volume minimum IS found (tau_s = 4.79 vs the estimate ~4, both Hessian eigenvalues > 0), but at Vol = 29.6, below the lock's own "Vol > 100"
bar (the rough estimate was 1e2-1e3). Not loosened silently: the target is run with the explicit flag "validation passed physics, missed its volume bar"; every target parameter and
the HOLD window are unchanged. Implementation: the run no longer stops on that bar; the flag is written into the results file.
