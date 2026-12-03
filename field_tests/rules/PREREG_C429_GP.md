# PREREG C429 GP - grab and press over every eligible vacuum (written 3 Dec 2026 16:55Z, before the run; Danny 10:16)
GRAB: the walker spins every tadpole-eligible window vacuum on the board (W3 veto, N <= room_left 112) and ranks them (v2 rule).
PRESS: the top K = 8 of that ranking each go through the derive stages that depend on (W0, g_s): C1s (SERAPIS n_s, running), H1b (every
board pull, chi^2), C3b (eta_B from inflaton decay), B6 (1/alpha2 - 1/alpha3 at M_s), C4 (Delta N_eff), LI7 (Li7/H), A6 (uplift).
Hard checks: |pull n_s| <= 2; H1b p > 0.05; A6 PASS; C3b eta_B >= 6.1e-10 / 3. Score = (hard checks passed, -H1b chi^2, board IN).
Output: the pressed table and the top-scoring vacuum. PASS if the top vacuum passes all 4 hard checks, EDGE if 3, else FAIL.
The vacuum of record stays the walker's (W3); GP reports whether the press agrees or picks another (that is Danny's call).
