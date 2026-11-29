# PREREG D2501 — DEVIATIONS (after run 1, before any rerun)
D1. Run 1 (kept as field_tests/results/d2501_tension_sum_run1.json) met every numerical criterion (R_eps rel. errors 1.2e-4 to 2.5e-4 < 1e-3; F rel. errors 1.1e-3, 1.4e-3 < 1e-2)
but returned FAIL because the code's tail check was wrong: it tested exp(-eps (M/2)^2 / 2) < 1e-12, an ad-hoc expression that is not the size of the omitted terms.
Fix (code only): the tail check now computes, for each tau, the smallest |w|^2 among lattice points just outside the box (|m| or |n| = M + 1) and requires
exp(-eps min|w|^2) * (number of boundary points) < 1e-12 at eps = 1e-3. All other rules unchanged. Run 1's verdict FAIL stays on record; the rerun gives the verdict with a valid check.
