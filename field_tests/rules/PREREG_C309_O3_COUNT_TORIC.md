# PREREG C309: isolated O3 count on the host from its toric resolution (G60)
Locked 2026-12-01, before computing on the host.

**Rule** (already in the G60 note). Lefschetz gives χ(Fix) = 72, so N_O3 = 72 − χ(O7 resolved).

**O7.** The O7 is the proper transform of {x2 = 0} in a fine, regular, star triangulation of the host. The host is a723 = P(7,2,12,6,3)[30] with h11 = 13, h21 = 49 and χ = −72. The O7's Euler number is χ(D) = ∫_X (D³ + c2·D), computed from CYTools intersection numbers and c2.

**Tool:** CYTools 1.4.12 with the qhull backend.

**Teeth.** Each must pass, or there is no verdict.
1. Quintic P4[5]: h11 = 1, h21 = 101, χ = −200, and the hyperplane has χ(H) = 5 + 50 = 55.
2. P(1,1,1,6,9)[18]: h11 = 2, h21 = 272.
3. The host polytope built from the weights must reproduce h11 = 13, h21 = 49 and χ = −72.

**Phase check.** Compute χ(D_x2) in up to 10 different fine regular triangulations and report whether it changes.

**Verdict.**
- N_O3 must be a non-negative integer that is the same in every phase.
- Report N_O3 and the D3 tadpole contribution N_O3/2.
- If the involution also fixes exceptional divisors (the resolution of the Z12 vertex), the count is flagged as provisional and the fixed set is listed.
- Also compare with the board's current light U36:O3_poles, which is EDGE at −1.
