# C309 deviations
**D1 (2026-12-01 13:05): index convention.**

The engine names the host's coordinates from 0, with weights [7, 2, 12, 6, 3] read as x0 to x4. Its host `a723d5aa1c7b:x2`, and the ring caches x0, x2, x4, therefore flip the **weight-12** coordinate.

The C309 run (flip = 1) and the "x2" in the lock text both read the label as the weight-2 coordinate. That is a different involution, the one that turned out inconsistent: an O5 curve, a count that changes with the phase, and a parity failure.

**The engine's own involution is weight-12 → −,** which is index 2 in sieve.toric. The C310 scan computed it, labelled "x3" in 1-based numbering:
- O7: χ = 92 in 3 components (the proper transform plus exceptional divisors, so the C309 rule marks it provisional);
- no O5;
- **N_O3 = 4**, the same in all 3 phases;
- χ(Fix) = 96, inside the Lefschetz window of 80–100 from the deformation count (44 of 49 deformations are polynomial).

**Verdict under the lock:** N_O3 = 4, provisional under the lock's own rule because exceptional divisors are fixed. Its D3 tadpole contribution is N_O3/4 = 1.

**Correction to the C309 result and log:**
- The "inconsistent flip" finding applies to the weight-2 flip, not to the board's host.
- The retraction of "χ(Fix) = 72" stands. The 72 is |χ(X)| = 2(h21 − h11), which the old G60 note confused with χ(Fix). The true value for the board's flip is 96.
