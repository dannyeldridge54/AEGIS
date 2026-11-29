# PREREG D2400 — basin map on the rank-three slice — locked 29 Nov 2026 01:36Z, before any run

**Question (owed by D2399).** From which starts does the potential F on the rank-three function lead to a resting point (a zero of F) at all, and to which one; from which does it run away.
**Object.** F(x, u = ln y, t), c = 0, from tools/bridge/rank3_container.py; field-space metric g = (1/2)[dx^2/y^2 + du^2 + dt^2/3] (assumption as in D2399). The slice (other axions zero) is preserved by the flow by reflection symmetry.
**Method (cheaper than D2399, stated).** Steepest descent of F in that metric (the slow-roll path, no inertia): steps of fixed length 0.04 in field distance along -g^-1 grad F; stop when F < 1e-4 (ZERO), or |t| > 10 or y > 300 (RUNAWAY), or 1500 steps (UNDECIDED). No e-folds, no n_s, no r from this run.
**Starts.** x = 0.3: y in {1.5, 2.5, 4, 6, 8} x t in {-4, -2, -1, 0, 1, 2, 4} (35). x = 0.45: y in {2.5, 6} x t in {-2, -1, 0, 1, 2} (10). Total 45.
**Classification of a ZERO.** By the value of the function there: 3.8219 = cubic lattice (the i-type resting point, D2398), 3.6685 = hexagonal-times-line (the rho-type one); anything else = OTHER (value reported). Tolerance 2e-3.
**Reported.** The table of outcomes; counts; the largest y from which a zero is reached, per t.
**Verdict words.** NO BASIN = no start reaches a zero. NARROW = zeros reached only from y <= 2.5. WIDE = a zero reached from some start with y >= 6.
**Disclosed before the run.** D2399: starts at y = 60 with t in {-2, 0, 2} all ran away. I expect NARROW, with no hand calculation behind it. No number seen.
**One run** (background): tools/bridge/rank3_basins.py -> field_tests/results/d2400_rank3_basins.json.
