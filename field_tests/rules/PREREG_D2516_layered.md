# PREREG D2516 — the LAYERED engine run (Danny 07:28-07:29: "layers the equation ... the stuff we're already pretty sure of rolls in first ... dials it down into tiny numbers"; "make one that isn't a structural mess") (locked before running)
Engine: tools/rings/hex.py, goals exactly as PREREG_D2513 (every gauss term |pull| <= 2, every bound met, wino in band, |pull_Yp|, |pull_DH| <= 2), PLUS the N_eff goal applied to the knob value.
LAYER 1 (frozen, "pretty sure"): the exact function and knots, all INPUTs (omega_b h^2 = 0.02237, alpha^-1(M12), M12, N, m_3/2), the engine's adopted knobs C, T_R, s_m32 — not moved.
LAYER 2 (derived chains, as computed): every node's output at Layer 1. Read: which goals are unmet.
LAYER 3 (the fine dials, moved ONLY for an unmet goal, in this fixed order, each solved in one dimension and kept as SMALL as it can be):
 3a forces: Delta3 (threshold, 1/alpha_s units) — the smallest |Delta3| that puts |pull_alpha_s| <= 2, and separately the value that centres it (pull 0); the smallest is used.
 3b BBN: Delta N_eff (dark radiation, entered on the bus in place of the dark node's stored 0) — the value in [0, 0.5] that minimises max(|pull_DH|, |pull_Yp|, |pull_Neff|), used only if D/H is unmet.
 3c inflation and the rest: C, T_R, s_m32 moved only if a goal is still unmet after 3a-3b (one at a time, smallest move).
Report per layer: the knob values, the pulls before/after, and the final unmet list. PASS ("not a structural mess") if the final point meets every goal with the fewest dials; the count of dials
moved is the price. All Layer-3 values are FITTED / REQUIRED, not predictions.
Disclosed expectation (D2513, D2515): 3a Delta3 ~ +0.17 (smallest) / +0.29 (centred); 3b Delta N_eff ~ 0.15; 3c none; PASS with 2 dials.
One run. Script tools/rings/layered_d2516.py.
