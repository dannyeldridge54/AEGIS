# PREREG D2418 — term 12 candidate of D2417: fading copy + racetrack ramped in over the last k e-folds — locked 29 Nov 2026 03:16Z, before any run

**Model (simplest that can fail D2417; every choice stated).**
- Coupling: single-field slow-roll path on the rho line (x = 1/2) of our potential F_S = (4/9) y^2 (d ln E / d y)^2 with metric (1/2) du^2, u = ln y; end at eps = 1; F_S(N) read along it.
- Size s (one field, the copy's lattice, line x = 0, knot at s = 1), canonical phi = sqrt(3/2) ln s (K = -3 ln(T + T-bar)).
- V(s, N) = F_S(N) s^-3 + h F_T(s) + r_k(N) K_rt (s - s*)^2, in units of the inflation height.
  F_T = the same function on the size's lattice (D2394). Racetrack end minimum s* = 19.65 / 6 = 3.275 (D2362, condensate units). Its stiffness K_rt = 1.67e5 is fixed so that a mismatch of 2.37/6 releases 26,000 (D2362's number).
  r_k(N) = 0 until k e-folds before the end of inflation, then rises linearly to 1 at the end; k = 0 means it appears at the end in one step.
- Expansion: during inflation H^2 = V_total / (3 - eps) with V_total = F_S + the size's energy; after the end, matter-like, H^2 falling as e^(-3 dN), for 3 more e-folds.
- Start: 60 e-folds before the end, s at the copy's resting point for that F_S, at rest.
**Runs.** h = 0.1 (D2411's value) with k = 0, 1, 3, 10; and h = 0.1, k = 3 with K_rt x 0.01 (a much softer racetrack) as one sensitivity.
**Reported.** s at the end of inflation and 3 e-folds later; the size's energy (kinetic + potential above the racetrack minimum) 3 e-folds after the end, in units of the inflation height; the largest size excursion.
**Verdict (fixed now).** PASS = for k = 3 and k = 10: s ends within 1% of s* AND the leftover energy is below 1. FAIL = k = 10 misses either. k = 0 and k = 1 are reported, not judged.
**Disclosed by hand before the run.** I expect k = 0 to leave an energy far above 1 (the sudden case of D2417: mismatch about 0.47 -> about 4e4) and k >= 1 to pass easily because the racetrack's mass is far above the expansion rate. If so the run confirms the argument rather than discovering anything; it can still fail if the size is far from s* when the ramp starts (the copy's resting point moves as F_S fades).
**One run.** tools/bridge/two_object_handover.py -> field_tests/results/d2418_two_object_handover.json.
