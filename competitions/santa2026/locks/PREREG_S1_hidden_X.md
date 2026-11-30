# PREREG S1 — shared hidden value X across >= 3 targets (Santa 2026)
Locked 29 Nov 2026 before computing.
Method: for every target pair with a relation b*q = a*p + e (continued fractions, q,p <= 4096, |e| < a/p >> 12) and q >= 2,
candidate X = round(a / q). For each candidate, count targets t with t = k*X + r, 1 <= k <= 4096, |r| < X >> 12 (nearest k).
Cluster size = that count. Per puzzle, record the largest cluster.
Pass (hidden shared values exist and are worth a solver spoke): share of puzzles with a cluster >= 3 is >= 20% in the 'shared'
family AND <= 2% in 'independent' (null). Report the scored-set share as well. Otherwise FAIL (pairs only; no spoke).
