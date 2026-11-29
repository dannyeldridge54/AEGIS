# PREREG D2611 — D2610 (decay rates, end-to-end) with the compass standard (bridge/COMPASS_STANDARD.md) added as goalpost GC; supersedes D2610 before it was run (D2610 never executed)
Locked 29 Nov 2026 before computing. Everything in PREREG_D2610_FLIPFLOP_DECAYS.md stands (phases, masses, deltas, G1-G6, bisection, fit, verdict READY/NOT-READY), plus:
GC compass on the base runs (delta = 0.01 and 0.1 at all five masses), quantities Q = {r1 (phase-1 residual fraction), D (dilution), Delta N_eff}:
 V1 = the D2610 engine; V2 = analytic: r1 = (sqrt(2/3) delta)^2/6, D = max(1, r1 T_osc/T_R) with the D2601 tracking (T_rh = 5e8 GeV), Delta N_eff from the D2601 sub-dominant/dominant formula;
 V3 = phase 1 re-integrated with the rotation cycle of the standard (Radau rtol 1e-9 is V1; V3 starts at BDF), phase 2 unchanged.
 Rotation until 7 consecutive NULL rounds (centre move < 1%) or cycle exhausted. Tolerance 10%. Report TRIANGULATED / SPLIT per quantity with arrows.
Verdict: READY-TRIANGULATED (D2610's READY and every Q at delta = 0.01 TRIANGULATED) / READY-SPLIT / NOT-READY.
