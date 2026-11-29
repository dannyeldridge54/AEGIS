# PREREG D2613 — the aegis_engine package must reproduce locked numbers before it replaces the old scripts (Danny 12:49: "set it up the best way ... for further field integration")
Locked 29 Nov 2026 before computing.
Package: aegis_engine/ (constants single source; registry field tree; solvers with exact derivatives and no forced max_step; compass = triple modular redundancy voter; store = SQLite run database, cache-first;
 fields/volume, fields/release, fields/decays, fields/tree; applications/ as consumers).
Regression goalposts: R1 x_min = 1.92010502e4 (D2605 DEVIATIONS D1) to 1e-6; R2 curvature matches the old engine's m2s 5.697362e-15 to 1e-6;
 R3 release residual r1 at mu = 0.0566, beta 1.5, k 1 (stop at m/H = 20 instead of 50 — the adiabatic switch) reproduces D2605: 2.868e-6 (1%), 8.034e-4 (10%), 0.1963 (50%) to 2%;
 R4 speed: report wall time and function evaluations vs the old engine (reported, not a pass condition).
Verdict: VALIDATED (R1-R3) -> volume, volume_release and reheating marked 'validated' in the field tree; else NOT-VALIDATED (old scripts stay authoritative).
