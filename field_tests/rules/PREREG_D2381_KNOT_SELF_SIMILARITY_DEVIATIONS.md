# DEVIATIONS for PREREG_D2381 (written before the rerun, 28 Nov 2026)
**Run 1 (kept):** flagged PASS, but the rho line is NOT a test of what the lock states: with our convention rho = e^(i pi/3), the multiplier (1 - rho)
has length 1 (it is a pure turn), so "fraction 1, factor 1.0" is trivially true and says nothing about a rescaling by sqrt(3). The i line (factor sqrt 2,
fraction 1) and the generic-S lines are valid as run.
**D1 — error in the lock's statement (mine):** the element of length sqrt(3) in our convention is (1 + rho), not (1 - rho).
**Fix (one rerun):** same computation with (1 + rho) at rho and for the generic S. Same pass rule.
