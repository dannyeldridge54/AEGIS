# PREREG D2504 — Danny's wall as the switch, past the end of inflation (D2472/D2482/D2483) (locked before running)
Model: tools/bridge/two_field_ns_r.py's two-field model (u = ln y, s; copy push on, h = 0.1), with three changes only:
(1) the potential spline FSu is rebuilt down to y = 0.75 (same Fline on x = 1/2), so the roll can be followed to the knot rho (y = 0.866);
(2) the racetrack's switch is the WALL instead of the exp ramp: W(y) = (1 + tanh((y_w - y)/w))/2 with y_w = 1.0, w = 0.05 — off on the plateau, on as the field arrives at rho
    (where the varrho = 3/4 visible SU(2) becomes supersymmetric, D2483); hold term W(y) K (s - s*)^2, K = 1.67e5, s* = 3.275;
(3) no stop at eps = 1: integrate to N_end + 6 e-folds.
Measured: y and s at N_end, N_end + 2, + 4, + 6; s miss = s/s* - 1 at N_end + 6; min y reached; whether y settles near rho (|y - 0.866| < 5% over the last e-fold).
Rule: PASS if |s miss| < 1% at N_end + 6 AND y settles near rho; DRIFT if y settles but |miss| >= 1%; NO-SETTLE if y does not settle; VOID on a crash or solver failure.
Disclosed expectation: unsure. The copy's push fades as F -> 0 at rho, so the size may drift before the wall switches on; my guess is DRIFT.
One run. Script tools/bridge/arrival_d2504.py.
