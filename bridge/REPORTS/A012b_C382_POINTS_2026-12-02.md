# RESULT C382 — every invertible point of the lead host (2 Dec 2026)
Lock: PREREG_C382_ALL_INVERTIBLE_POINTS.md (7284bdf). Computed by the R2 engine (cubemind_jobs/wheels/r2engine, exact ranks mod 2^61-1, two
independent draws agreeing; golden task P1 = C380/C381 reproduced). Brute-force enumeration found exactly the 4 hand-listed points.
| Point W | G_SL mod J | invariant flux dirs | rank (no orientifold) | x5 -> -x5: rank / h21_- poly | other O3/O7 |
|---|---|---|---|---|---|
| P1 x1^4x2 + x2^15 + x3^2x4 + x4^5 + x5^10 | 10 | 4 | 35/43 | 27/29 | x3 -> -x3: 32/36 |
| P2 x1^4x2 + x2^9x3 + x3^2x4 + x4^5 + x5^10 | 1 (no symmetry on moduli) | 43 | 43/43 | 29/29 | - |
| P3 x1^4x2 + x2^15 + x3^2x4 + x3x5^6 + x4^5 | 2 | 20 | 43/43 | 29/29 | - |
| P4 x1^4x2 + x2^15 + x3^2x4 + x3x4^3 + x5^10 | 5 | 7 | 39/43 | 27/29 | - |
Verdict (locked line): PASS on the rank line for P3 (and P2) with x5 -> -x5: every surviving polynomial modulus massive with invariant flux.
Caveat (honest): P2 has no symmetry acting on the moduli, so its full rank is the generic statement; P3 keeps a Z2 but allows 20 flux directions.
Full rank is cheap when the symmetry is weak; the decisive test is the flux tadpole N_flux <= 88 at P3, which needs the periods (next kind).
Open as before: the 6 twisted moduli, Q_D3 of the O7, g_s and W0 at the point.
