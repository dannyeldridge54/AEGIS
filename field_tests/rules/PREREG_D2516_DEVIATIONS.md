# PREREG D2516 — DEVIATIONS (after run 1, before the rerun)
D1. Run 1 (kept: field_tests/results/d2516_layered_run1.json) returned FAIL with one unmet goal, alpha_s, at pull = -2.000000000001: the "smallest |Delta3|" rule was solved EXACTLY on the
goal's edge (pull = -2) and floating-point rounding put it 1e-12 outside. That is a numerical tie, not a physics miss (every other goal was met: D/H -1.25, Y_p +1.25, N_eff +1.00 at Delta N_eff = 0.116).
Fix (code only): the smallest-dial root is solved at pull = -1.999 (strictly inside the goal). Order, goals, other dials and the PASS rule unchanged. Run 1's FAIL stays on record.
