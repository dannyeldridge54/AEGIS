# RESULT C394 — combined vacuum near P1 (lock PREREG_C394_COMBINED_VACUUM). 2 Dec 2026.

| Test | Result | Verdict |
|---|---|---|
| S1 base flux G0 (W0 = 0, Q(i) orbit k = 5/15) | exact Yukawas C(5,5,11) = C(5,13,3) = 1/75 -> mass matrix on the 4 symmetric moduli has rank 4 | PASS: all 4 symmetric moduli massive |
| S2 add Omega-orbit flux dG | Jacobian over (tau, t5, t11, t13, t3) rank 4 (3 draws). With F = tau H (same Q(i) structure, opposite orientation) on the Omega orbit, the sources at k = 1, 9, 17 vanish; the single C393 obstruction (k = 7, the (1,2) part along y2^9 y4 y5^2 / k13) is absorbed by a shift t3 = -s7/m2 along y1^2 y2^2 y4 y5^2; t5 = t13 = 0. The leftover flat mix (m tau - a t11) gets m_3/2 once W0 != 0 (2007.10381) | PASS (leading order): a SUSY vacuum just off P1 with W0 = (0,3) part of dG != 0 |
| S3 chain constants | covering (u,v) -> (u/v, v^a) turns x^a y + y^b into Fermat u^a + v^(ab): Gamma integrals equal to 2e-31 for 42/46 (4,15) and 4/6 (2,5) block characters (the rest live at v = 0) | PASS: Fermat-type period constants available for 42/46 and 4/6 |
| tadpole (exact lattice) | symmetric lattice rank 10 = Q(i) part (2) + Omega part (8); X5^2 = -1; q5 definite, min 50; qO indefinite, min positive 10 (q <= 0 fluxes can never be ISD). N_flux = Im(tau) (q5(H0) + qO(Hd)) >= 60 / g_s | — |
| explicit integer flux | tau = i or 1 + i: N_flux = 60 (integral F, H in C394_out.json); tau = 2i: N_flux = 120 | EXISTS at g_s = 1 inside room_left 88; at g_s = 0.5 needs 120 (full room 136) |
| board coupling | g_s 0.38 -> N >= 158 > 136; g_s 0.12 -> N >= 500 | OVER BUDGET at weak coupling in the symmetric sector |

Caveats: leading order in (t, dG); the shift size t3 needs the absolute period constants (S3 gives them for the covered characters); fluxes are pure-untwisted functionals (the untwisted lattice glues to the twisted one with 6^4 - genuine integrality of these F, H on twisted cycles not yet checked); g_s = 1 is strong coupling.
