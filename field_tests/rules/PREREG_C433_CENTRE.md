# PREREG C433 CENTRE - centre-out solver + fourth-dial spec (written 3 Dec 2026 ~20:50Z, before any spin)
Danny 14:33 CT: build the centre-out solver and the fourth-dial test; review first, loop until null, as fast as possible.
Review result (4 passes, last null): an exact board spin at a new centre costs ~0.05 s (wire + B.spin; the 28 s was first load), so the solver uses the EXACT board, never
a linear surrogate; gears (C432) are used only to explain. Score everywhere: (OUT, EDGE) on the lead's applicable lights, lower is better, same filter as field.spin_field.
A CENTRE MAP: exact spins on ln g_s in [0.06, 0.20] (29 pts) x ln W0 in [0.5, 50] (21 pts) x p in {0.5, 0.75, 1.0}. Report the best cell(s), the OUT landscape, and the
  51 real flux vacua of C429 CURVE overlaid (board score at each real vacuum, same p grid). The board's preferred centre is NOT a vacuum unless a real vacuum sits there.
B FOURTH DIAL (spec): at the lead vacuum, shift string-derived dials s (role 'string' in the field ledger, numeric, nonzero) by a factor f AFTER wiring (the shift reaches
  every consumer; the derivation chain to the centre is deliberately cut). Singles: f = 10^[-3..3] (25 pts) for every s. Pairs: the 10 best singles (by score, then by
  |log f|) paired, 13 x 13 grid on f. Report the Pareto set (score vs total |log10 f|).
C SPLIT: for each Pareto shift vector Delta (ln s), least-squares fit Delta ~ G dm over the centre gears G (d ln s / d ln m, m in W0, g_s, p from C432 centre_gears).
  Reachable part = G dm; residual = the fourth dial's gear spec. A shift with residual norm < 10% of |Delta| is "centre-reachable" (but still needs a real vacuum there).
LABELS: A is a map, B/C are specs for missing structure - neither is derived physics; no master, light or data value changes.
TEETH (before A-C): base reproduces 25 OUT / 15 EDGE; the planted single w0_thread x0.996 flips U63 lights (found by B); a planted Delta = G (0, 0.01, 0) (pure g_s move)
  splits with residual < 1e-6; two workers give identical scores to one.
Outputs: cloud_runs/C433_centre.json, CENTRE_SOLVER.md; wheel mode `python wheel.py centre`.
