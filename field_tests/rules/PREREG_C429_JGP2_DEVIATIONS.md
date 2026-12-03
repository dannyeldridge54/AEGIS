# PREREG C429 JGP2 - deviations
D1 (3 Dec 17:14Z, Danny 11:11 "keep skipping ... if you can already see the numerical pattern, put it in"; written before the pruned resume).
Patterns seen in the first 3 432 spins (7 vacua), used as pruning rules for the rest; spins already done are kept:
P1 r < 0.1: flat (best 31 OUT, mean 41.3 for r 1e-3..0.03; never the best). Skip r < 0.1 except r = 1e-3, kept as a sentinel for each (vacuum, content).
P2 dD_p < 1e-4: dark OUT always 9-10. Skip; keep the first such point of each vacuum as a sentinel.
Sentinel check: if any sentinel scores fewer board OUT than the best unpruned point of its vacuum, that rule is reported BROKEN and the skipped points
are listed as unspun (not filled in). Scoring and press unchanged.
