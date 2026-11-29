# PREREG D2433 — D2424 with feedback on the coupling (two dynamical fields), locked 29 Nov 2026 ~06:05Z before running
**Why.** D2424 held the coupling's path fixed; its switch-on pushes on the coupling ~2x inflation's slope in the last 5 e-folds. Does that move the end of
inflation or the e-fold count from the CMB point?
**Model (tools/bridge/two_field_feedback.py).** Coupling u = ln y on the rho line (canonical u / sqrt 2, D2418's path metric) and size s (canonical
sqrt(3/2) ln s), both dynamical: V(u, s) = F_S(u) + F_S(u) s^-3 + h F_T(s) + R(u) K (s - s*)^2 with R(u) = exp(-a kappa (e^u - y_end)), y_end = D2418's
single-field end (3.60), h = 0.1, K = 1.67e5, s* = 3.275. This makes the size's energy part of H (D2418 left the push term out of H; disclosed). Start:
62 e-folds before the single-field end with slow-roll velocity, size at its minimum there. End: eps = 1. CMB point: where the single-field path had 55 left.
Control: the same code with R = 0. Cases: control, a kappa = 0.5, 1.0.
**Reported.** e-folds from the CMB point to the end (each case), the shift against the control, y and s at the end.
**Verdict (fixed now).** NEGLIGIBLE if |shift| < 0.5 e-fold for both a kappa (n_s moves by < ~3e-4, a tenth of its error, using n_s ~ 1 - 2/N; estimate).
RELEVANT if larger: then N* and n_s must be recomputed with the racetrack in. Also flagged: if the end point y moves by more than 10% from 3.60.
**One run** (background).
