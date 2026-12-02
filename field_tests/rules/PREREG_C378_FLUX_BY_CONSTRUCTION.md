# PREREG C378 — flux vacua built backwards: choose the point, construct the fluxes (lattice reduction) (locked 2026-12-01 ~20:55 CT)
Follows C351/C375 (random fluxes: no convergence). At a chosen point z* (all moduli turning together: Re z = theta, Im z = s * tip of the stretched cone, s in {1, 1.5, 2})
and tau* = i/g_s (g_s = the board's 0.121), the vacuum conditions are LINEAR in the 176 integer flux numbers x = (f, h):
  D_a W = (f - tau* h).S.(d_a Pi + K_a Pi) = 0  (43 complex),   ISD:  (f - conj(tau*) h).S.Pi = 0  (1 complex)  -> 88 real equations A x = 0.
Integer x with A x ~ 0 and small entries are found by LLL (fpylll) on the embedding [I | lambda A^T]; every short vector (and sums/differences of pairs) with tadpole
N = h.S.f in 1..88 is then polished by the C375 Newton solver from z* (instantons on: the 46 del Pezzo lines). Accepted as in C375 (|DW| < 1e-8, cone >= 0.5, instantons < 10%,
g_s in (0,1)); scored against the board windows (W0 9.84-11.43, g_s 0.1198-0.1210). Twin (opposite turn) checked for every accepted vacuum.
PASS = an accepted vacuum in both windows; PARTIAL = accepted vacua, none in both; MISS = none accepted.
