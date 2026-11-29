# PREREG D2507 — DEVIATIONS (after a VOID crash, before any rerun)
D1. Run 1 was VOID: "0.0 cannot be raised to a negative power" — the integration span [0, 300] e-folds let the hold-off first pass run ~230 e-folds past the end, where the size
collapses to 0 (D2504 already showed it sliding). Nothing past the crash was produced.
Fix (code only): integrate both passes over [0, 80] (N_end ~ 68 in this model, so N_end + 6 is inside) and stop the solver if s < 1e-3 (event, recorded). Rule, H_b definition and
verdict mapping unchanged.
