# PREREG D2420 — hybrid fast evaluator for the D2418 container, locked 29 Nov 2026 ~04:50Z, before any run of it,
# and before D2418 has reported its k = 3, k = 10 and soft-racetrack cases (k = 0, 1 seen)

**Why.** D2419's tracking-only screen FAILED (it ignores the oscillation and the end-of-inflation jolt). Danny 22:41 CST: adjust it to work.
**Method (tools/bridge/hybrid_screen.py).** Same model, same right-hand side and same solver settings as D2418, solved EXACTLY until the size's
oscillation is fast and slowly changing (|d ln m/dN| / (m/H) < 0.01, tested only while the racetrack is ramping in). From there the oscillation
is carried analytically: n = E/m falls as e^(-3 dN) (WKB adiabatic invariant) about the moving minimum. At the end of inflation the copy's push is
removed in one step, exactly as in D2418: the number is re-projected on the new mass and the jump of the minimum adds (1/2) m^2 (jump)^2
(phase-averaged). Then 3 e-folds of dilution at fixed mass. Output: leftover energy (phase-independent) and the band the size swings in.
Cases: (h, k, K) = (0.1, 1, K0), (0.1, 3, K0), (0.1, 10, K0), (0.1, 3, 0.01 K0), (0.1, 0, K0). k = 0 is never adiabatic before the end: not evaluated.
Also printed: an independent finite-difference check of the spline's second derivative of F_T (D2419's flagged mass discrepancy).
**Verdict (fixed now).** ACCEPTED as a fast evaluator only if ALL hold:
(1) k = 1 (known: leftover 0.10398, miss -0.0237%): predicted leftover within a factor 3, and -0.0237% inside the predicted band widened by 0.1 points;
(2) for every blind case D2418 completes with solver status 0: the same two tests.
Otherwise REJECTED; no knob search on it. Rejection is final for this method (a new method needs a new lock).
**One run.**
