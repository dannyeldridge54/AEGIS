# PREREG C382 — every invertible (Berglund-Huebsch) point of the lead host (new angle, 2 Dec 2026)
Locked before computing. Same method and code as C380 + C381 (r2_interior / r2_involutions), generalised to any block spec.

Enumeration (by hand, from the weights (7,2,12,6,3), degree 30, each variable the main variable of one monomial x_i^a or x_i^a x_j, each
variable pointed to at most once): x1 -> x1^4 x2 (forced), x3 -> x3^2 x4 (forced); x2: x2^15 | x2^9 x3; x4: x4^5 | x4^3 x3 (loop with x3);
x5: x5^10 | x5^6 x3. Valid combinations (4):
 P1 x1^4x2 + x2^15 + x3^2x4 + x4^5 + x5^10            (C380 point)
 P2 x1^4x2 + x2^9x3 + x3^2x4 + x4^5 + x5^10            (chain 1-2-3-4)
 P3 x1^4x2 + x2^15 + x5^6x3 + x3^2x4 + x4^5            (chain 5-3-4)
 P4 x1^4x2 + x2^15 + x3^2x4 + x4^3x3 + x5^10           (loop 3-4)
The code re-derives this list by brute force over all exponent matrices; a mismatch is reported.
Per point: |G_max| = |det E|, dim R_30 (vs Poincare = 43 for all), G_SL mod J, h_inv, generic mass rank with invariant flux, and the same for
every diagonal O3/O7 involution (h21_- poly, rank). Teeth: P1 must reproduce C380 (35/43) and C381 (27/29, 32/36).
Pass line: PASS if some point + involution has rank = h21_- (poly). Else PARTIAL; report the best point and involution.
