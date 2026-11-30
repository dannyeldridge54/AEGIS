## S1 (29 Nov 2026) — shared hidden values: PASS (locked PREREG_S1_hidden_X.md)
Share of puzzles with one hidden X carrying >= 3 targets as t = k*X + r (k <= 4096, |r| < X/4096):
shared 70.6% (max 8 targets) | mixed 29.2% | multiplicative 5% | independent 0.0% (null) | scored 25.5% (max 11, mean 2.17).
Method refs: Howgrave-Graham approximate common divisors; Cohn-Heninger arXiv 1108.2714; Galbraith-Gebregiyorgis-Murphy LMS JCM 2016.
Next spoke (v8): build X once into a kept register; each cluster target = ACC from X*k + r (2-4 instructions instead of ~9).
## Map of the full scored set (29 Nov 2026) — patterns/map_summary.json (per-puzzle map kept local, not committed)
Type classifier (kNN on 9 markers, trained on labelled practice): leave-one-out accuracy 0.80. Predicted scored mix and cost of the current net:
independent 232 puzzles, 11.6 instr/target, 77.2k total (31% of score, no hidden structure: the hard floor)
mixed 210, 10.2/target, 61.5k | multiplicative 336, 7.0/target, 57.2k | shared 206, 8.9/target, 52.3k (83% carry a hidden X >= 3) | tiny 16
