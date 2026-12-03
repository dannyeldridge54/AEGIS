# PREREG C444 ZEROGRID - near-zero inputs get additive grids in every fold stage; re-run the press chain (written 3 Dec 2026 ~22:20Z, before code or rerun)
Found by the dark-energy agent + a direct check: on the C440 requirement state, (w0, wa) = (-0.75, -0.86) turns U50, U58, U59, U62 IN and breaks only U63 x2 (lights that were OUT on the lead,
i.e. state-gained: tradeable under C439 D1) - net -2. The pair press missed it because wa_thread's lead value is -1.86e-8 and every fold grid is multiplicative (v*10^e), so wa never left ~0.
Engine fix (all stages: foldloop.grid, pairpress.g13, simplifold.grid, foldall via FL.window): an input with |v| < 1e-6 is treated as zero: additive grid +-{1e-3, 1e-2, 0.03, 0.1, 0.3, 1, 3} (plus 0).
Then re-run C439 -> C440 -> C442 from the lead (foldall full chain without re-running foldloop/foldconflict), and report the new requirement state, residue and ingredients.
Teeth unchanged (C437 T1-T3, C439 T1-T2, C440 T1-T2, C442 T1-T2) and must pass again. Prediction stated before running: the (w0, wa) pair should be accepted; residue drops by up to 2 (U63 x2 traded).
