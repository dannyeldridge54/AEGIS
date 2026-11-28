# DEVIATIONS for PREREG_D2378 (written before the rerun, 28 Nov 2026)
**Run 1 result (kept):** FAIL on item (1) at rho — relative difference 3.4e-5 against a tolerance of 1e-5. Items (2) and (3) passed (1e-11; three strings at
rho, two at i). The raw lattice sums differ from the engine by 3.3e-4 (rho) and 3.1e-4 (i), the size expected from cutting the sum at |m|, |n| <= 2000.
**D1 — fault in my script, not in the statement:** the "analytic tail" was a rough formula with an unjustified shape factor (0.9) for a square cut-off.
**Fix (one rerun):** drop the tail formula; compute the square-truncated sum at N = 500, 1000, 2000 and extrapolate in 1/N (the truncation error of a
1/r^3 sum in two dimensions falls as 1/N): E_inf = 2 E(2000) - E(1000), cross-checked with 2 E(1000) - E(500). Same tolerance (1e-5), same other items.
