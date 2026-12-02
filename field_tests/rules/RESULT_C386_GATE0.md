# RESULT C386 (gate 0) — does the board's orientifold match a symmetric point? 2 Dec 2026. LABEL: reading done before a lock was written (no tuning possible: a lookup).
Board host record (cloud_runs/C86_stage3_a723d5aa1c7b_x2.json): O7 'x2', weights [7,2,12,6,3], h11_- = 1, h21_- = 35.
Engine convention (field.py n_o3_toric docstring): 'x_k' = 0-based index into the weights -> x2 = the weight-12 coordinate = y3. Board sigma: y3 -> -y3.
Compatibility with the four invertible points (C382): sigma must keep W:
| Point | y3 -> -y3 a symmetry? | with the board's sigma |
|---|---|---|
| P1 x1^4x2 + x2^15 + x3^2x4 + x4^5 + x5^10 | yes | poly h21_- 36, invariant flux dirs 4, rank 32 -> 4 massless (C381) |
| P2 ... + x2^9x3 + ... | no (x2^9x3 odd) | - |
| P3 ... + x3x5^6 + ... | no (x3x5^6 odd) | - |
| P4 ... + x3x4^3 + ... | no (x3x4^3 odd) | - |
Verdict: GATE 0 FAIL for P3 (this morning's rank PASS used y5 -> -y5, not the board's involution). P1 is the only symmetric point compatible with the board:
PARTIAL there (32/36; 4 massless + the twisted sector).
Discrepancy flagged (teeth between two independent counts): the board records h21_- = 35 for y3 -> -y3; the Jacobian count at P1 gives 36 polynomial h21_-
alone (twisted moduli can only add). One of the two counts is off by one; to be resolved (Lefschetz on the resolved host, CYTools) before any tadpole verdict.
Routes: (a) keep the board's sigma, point P1, fix the 4 massless by cubic/quartic terms (2407.16756 recipe); (b) switch the board to y5 -> -y5 (P3 PASS) -
a board change (O7 location, D7 tadpole, dP3 points and the dark-wall pairing must all be re-scored).
