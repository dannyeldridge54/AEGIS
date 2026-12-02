# PREREG C387 — orientifold parity of every modulus (polynomial + twisted) for the board's sigma (y3 -> -y3) at P1. Locked 2 Dec 2026 before reading any parity.
Counter (r2engine/lab/lgorb.py): LG orbifold W/<J> (c,c) states, sector J^k, ground charges sum_{not fixed}(theta - q), sum(1 - theta - q), Milnor ring of W|_F;
calibrated BEFORE this lock on 7 spaces: quintic (1,101), P11112[6] (1,103), P11114[8] (1,149), P11222[8] (2,86), P11226[12] (2,128),
P11169[18] (2,272), lead host P1 (13,49) - all exact.
Parity of a state (sector k, fixed set F, monomial e) under sigma = diag(s_i): candidate rules
  A: s^e * prod_{i not in F} s_i  (ground state carries the det of sigma on the twisted fields)      B: s^e (ground state even)
Geometric parity: H^{2,1} state -> LG parity * s_Omega with s_Omega = prod_i s_i = -1 (as C381; untwisted part must reproduce 36 - / 7 +);
                  H^{1,1} state -> LG parity * c, c in {+1, s_Omega} (two conventions).
Calibration (one independent datum): the board's toric h11_- = 1. The (rule, c) combinations giving h11_- = 1 are kept; if none or several disagree on h21,
the verdict is UNDETERMINED (reported, no choice made).
Prediction: h21_- total = 36 + (twisted states with negative geometric parity). Compared to the board's h21_- = 35: MATCH / MISMATCH (reported as is).
