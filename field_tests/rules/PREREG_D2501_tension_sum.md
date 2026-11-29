# PREREG D2501 — Danny's magnetism idea, tested: the regularised total tension of all (m,n) branes reproduces E(tau, 3/2) (locked before running)
Claim under test (D2500): T(tau) = sum' |m + n tau| / sqrt(Im tau) (the DBI tension of a brane with charges (m, n) on a unit-area torus of shape tau), regularised, equals E(tau, -1/2) = -E(tau, 3/2)/(4 pi^2).
Regulator (modular invariant, chosen before running): T_eps(tau) = sum' |w| exp(-eps |w|^2), w = (m + n tau)/sqrt(Im tau) (unit-covolume lattice); subtract the tau-INDEPENDENT bulk term
int |w| e^(-eps |w|^2) d^2w = (pi^(3/2)/2) eps^(-3/2): R_eps(tau) = T_eps - (pi^(3/2)/2) eps^(-3/2). Lattice cut |m|, |n| <= 400 (Gaussian tail negligible for eps >= 1e-3, checked in code).
Measured at tau = rho, i, 1/2 + 2i, 0.3 + 1.5i, for eps = 1e-1, 3e-2, 1e-2, 3e-3, 1e-3: R_eps vs the target -E(tau, 3/2)/(4 pi^2) (shapes.E).
Also: v5's potential F = (4/9) y^2 |d ln E(., 3/2)|^2 vs the same built from R_eps (ln-gradient; the constant -1/(4 pi^2) cancels) at y = 2, 4 on x = 1/2.
PASS if, at eps = 1e-3, R_eps matches the target to 1e-3 relative at all four points AND F from R_eps matches v5's F to 1e-2 relative at both y. FAIL otherwise.
Disclosed expectation: PASS (Poisson summation: the dual-lattice side gives the Epstein value; corrections vanish as eps -> 0).
One run. Script tools/field_engine/tension_sum_d2501.py.
