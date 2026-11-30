## S1 (29 Nov 2026) — shared hidden values: PASS (locked PREREG_S1_hidden_X.md)
Share of puzzles with one hidden X carrying >= 3 targets as t = k*X + r (k <= 4096, |r| < X/4096):
shared 70.6% (max 8 targets) | mixed 29.2% | multiplicative 5% | independent 0.0% (null) | scored 25.5% (max 11, mean 2.17).
Method refs: Howgrave-Graham approximate common divisors; Cohn-Heninger arXiv 1108.2714; Galbraith-Gebregiyorgis-Murphy LMS JCM 2016.
Next spoke (v8): build X once into a kept register; each cluster target = ACC from X*k + r (2-4 instructions instead of ~9).
