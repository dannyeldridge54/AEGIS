# PREREG D2407 — if the size is held large from outside: the joint function's finite-size shift of the plateau, n_s and r — locked 29 Nov 2026 02:06Z, before any run

**Setting.** The size is FROZEN (held by something else) at torus volume V_E = 5, 20, 40, 400 in ten-dimensional Einstein units, i.e. t = -2 ln V_E (D2404). The coupling rolls as in our model (x = 0.3; single-field metric (1/2) du^2).
**Two potentials for the coupling, both reported.**
 P1 = the coupling part alone: (4/9)[ y^2 (d_x ln E)^2 + (d_u ln E)^2 ] of the joint function at fixed t.
 P2 = P1 + (4/3)(d_t ln E + 1/2)^2 (the full per-volume expression at fixed t).
**Numbers.** 60 points in ln y from 1.5 to 300, fourth-order differences (step 1e-2); slow-roll code of D2406 (its control reproduced 0.9600 / 3.99e-4). For each V_E and each potential: whether the potential has a hump inside the grid, e-folds available, and at 50 and 60 e-folds before the end: y, n_s, r; shifts against the control from the SAME code (n_s 0.96004, r 3.986e-4 at 50).
**Words fixed now (judged at V_E = 20 and 40, N = 50, on P1).** SMALL = |shift in n_s| < 0.001 and |shift in r| < 5% at both. VISIBLE = n_s shift between 0.001 and 0.005 at either. LARGE = n_s shift above 0.005 at either, or fewer than 50 e-folds.
**Disclosed before the run.** D2402 part 1: the as-it-stands remainder at t = -6 (volume 20) was 0.09-0.15 at y = 3-6 and 0.04-0.07 at t = -8 (volume 55). Those are at small y; I do not know the size at y near 54. I lean VISIBLE or LARGE at volume 20. No number computed.
**One run.** tools/bridge/finite_size_shift.py -> field_tests/results/d2407_finite_size_shift.json.
