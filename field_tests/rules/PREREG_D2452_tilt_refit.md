# PREREG D2452 — refit the tilt C with the copy + racetrack in, locked 29 Nov 2026 ~08:50Z before running
**Why.** D2437/D2448: the racetrack's extra end e-folds move n_s by about -0.001; v5's tilt C (8.0e-7, FITTED to n_s) was set without them.
**Model.** D2437's two-field model with the v5 tilt factor: V = F_S(u) [1 + C (E(y) - E(rho))] (1 + copy push) + h F_T(s) + R(u) K (s - s*)^2, h = 0.1,
a kappa = 3 (D2448's widest margin). F_S and E are the hand-over code's own (checked equal to p3s.V_np(C = 0) to 1.6e-8, same E(rho), tick 32). Start at
y = 80 (to allow for the tilt's extra e-folds), slow-roll velocity; end eps = 1. Control: the same code with no copy and no racetrack.
**Fit (FITTED, one dial already counted in v5).** Bisect C in [0, 6e-6] so that n_s(N* = 50) = 0.97065 (p3s's target), for the control and for copy + racetrack.
**Reported.** C_fit, n_s, r and running at N* = 50 and 55 for both; the change in C and in r caused by the copy + racetrack at fixed n_s.
**Reading rule (fixed now).** If C_fit moves by < 30% and r by < 10% between the two, the copy + racetrack is ABSORBED by the existing tilt (no new dial,
small change to the forward prediction r). Otherwise it is a SHIFT to the forward prediction to be recorded (not a failure: r's lock D2343 is a prediction to
be scored on future data, and any change to it must be stated before that data).
**One run** (background; ~26 x 2 runs).
