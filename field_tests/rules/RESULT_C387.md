# RESULT C387 — parity of every modulus for the board's sigma (y3 -> -y3) at P1 (2 Dec 2026). Lock: PREREG_C387_TWISTED_PARITY.md (9ccc7d0d).
Counter calibrated before the lock on 7 spaces (Hodge pairs exact). Calibration datum (board's toric h11_- = 1) selects two of the four conventions
(rule A with c = s_Omega, rule B with c = +1); both give the same h21 split, so the verdict is determined.
| Quantity | Value |
|---|---|
| h11_- / h11_+ | 1 / 12 (calibration) |
| polynomial h21_- / h21_+ | 36 / 7 (= C381) |
| twisted h21 (sectors J^10, J^15, J^20, 2 states each) | 6, all odd -> all kept (h21_-) |
| total h21_- / h21_+ | 42 / 7 |
| board record (C86 stage 3) | h21_- = 35 |
Verdict: MISMATCH with the board by 7 (42 vs 35). Note 7 = h21_+: the board's number may be a different split or convention (e.g. counting 49 - 2 x 7 = 35);
its source must be checked. Consequence for R2 at P1: 42 moduli need flux, not 36: the C381 rank (32/36) covers only the polynomial part, so the
open set is 4 polynomial + 6 twisted = 10 massless at quadratic order unless twisted-sector couplings give the twisted ones mass (not yet computed).
Code: cubemind_jobs/wheels/r2engine/lab/{lgorb.py, c387.py}; data C387_out.json.
