# RESULT C380 — interior symmetric point of the lead host (2 Dec 2026)
Lock: PREREG_C380_INTERIOR_POINT.md (sha256 committed 6f657eb before computing). Code: cubemind_jobs/wheels/r2_interior.py. Data: cloud_runs/C380_interior.json.

Teeth: T1 Fermat quintic PASS (|G|=3125, dim R_5=101 = Poincare, 1 invariant modulus x1x2x3x4x5); T2 lead host PASS (|G_max|=6000=|det E|,
dim R_30 = 43 = Poincare coefficient, Milnor number 2484 both ways); T3 quintic Yukawa nonzero PASS.

| Quantity | Value |
|---|---|
| G_max / G_SL / G_SL mod J | 6000 / 300 / 10 |
| Polynomial deformations (dim R_30) | 43 |
| Non-polynomial (twisted-sector) moduli | 6 (not covered) |
| G_SL-invariant deformations (flux directions) | 4: x2^3 x4^2 x5^4, x2^9 x4 x5^2, x1^2 x2^2 x4 x5^2, x1^2 x2^8 |
| Character sectors | 10 |
| Generic mass-matrix rank (invariant (2,1) flux, Yukawa selection rules) | 35 of 43 |
| Massless polynomial moduli | 8 |

Verdict (locked pass lines): PARTIAL — 35/43 polynomial moduli massive (0.81 > FAIL line 0.5); 8 polynomial + 6 non-polynomial moduli stay
unfixed by invariant flux at this point. The effective symmetry acting on the moduli is only Z10 (G_SL mod J), much weaker than the
Fermat examples in 2211.05128, so the point fixes most but not all moduli.
Open (not computed here): N_flux / tadpole at this point (needs periods), g_s and W0 at this point, the 6 twisted-sector moduli, and
whether the 8 massless directions are lifted at higher order or by the orientifold (route 2: an involution that puts them in h21_+).
Label: symmetry/selection-rule count (numerical evidence), not a vacuum construction.
