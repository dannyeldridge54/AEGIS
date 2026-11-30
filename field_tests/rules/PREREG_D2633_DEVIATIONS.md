# D2633 deviations (written before the locked sweep was run; only timing/diagnostic runs so far)
D1. A timing test at rho, T = 40, found 49 sign changes against ~18 expected.
 Diagnosis: at t > 30 the 20-digit lattice sum loses the sign (Lambda ~ e^(-pi t/4) cancels O(1) terms).
 On t in 30-40: dps 20 gives 40 changes, dps 40 gives 6, and the knot split (V3) gives 6.
 Fix: lam_v1 works at 20 + |t| digits. No change to the path, T, the compass or the rule.
D2. Geometry sweep run 1 read 0 shapes: the loader expected a list, but cy_index_v2.json stores the shapes under 'by_hash'.
 A crash-type loader fault; no geometry number was read.
 Fix: read cy['by_hash'].values() and use each shape's own chi field. One rerun; R2 is unchanged (same code path, recomputed identically).
