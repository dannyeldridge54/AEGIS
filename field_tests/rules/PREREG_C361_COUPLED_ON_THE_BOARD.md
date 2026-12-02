# PREREG C361 — the coupled field judged by the board's own data lights (locked 2026-12-01 ~19:03 CT, before computing)
Why: C360 matched the coupled field to the CPL curve (a fit, stricter than the data). Here the board's lights judge it.
Protocol: for (lam, beta) with |beta| <= 0.066 (grid lam 0.2-1.4 x beta -0.066..0.066, then refine), integrate coupled.py; project its expansion history onto CPL
(least squares of H(z) on z in [0, 2.33] with the matter treated as uncoupled, as the surveys do) -> (w0e, wae); put them on the board as knob_w0, knob_wa;
evaluate every light. Pick the (lam, beta) with the fewest not-IN lights (pending CMB excluded), ties by the smallest max |H/H_board - 1|.
U63 re-read on the field (rail coupled_de = 1): the field is canonical, so never phantom; its excursion |Delta phi| replaces the CPL estimate in the birefringence
coupling c = 2 beta_bire/((alpha/2pi) |Delta phi|) (IN for 0.1 <= c <= 100, as C194).
PASS: every light that is IN on the record stays IN, U63 goes IN, |beta| <= 0.066, and the CMB fit at the new (w0e, wae) has dchi2 <= 4 (recomputed, not pending).
Then adopt: rail coupled_de = 1 with (lam, beta) recorded, knob_w0/knob_wa replaced by the projection (they become derived from (lam, beta): still 2 numbers).
MISS: report the best point and the lights that break.
