# PREREG C212 — are the fitted flavour powers simple LVS fractions? (G48 pattern check)

Locked 2026-12-01. These are post-data hints from C161, so this is a pattern test with a chance baseline, not a derivation.

## Test
- m1/m3 = Vol^{-q} per sector (U55 knob form). For each candidate, compute q_fit = −ln(y1/y3)/ln Vol from the registry Yukawas at its own Vol.
- Simple set S: rationals p/d with d ≤ 4 in [0.5, 1.5] = {1/2, 2/3, 3/4, 1, 5/4, 4/3, 3/2}.
- Light per sector, using the nearest element of S and U55's own tolerance (|Δq| ln Vol ≤ 0.15 IN, ≤ 0.45 EDGE).

## Chance baseline
- Draw q uniform on [0.5, 1.5] (10^5 draws). P_IN is the chance a random q is IN-close to some element of S at that Vol.
- Significance: the binomial probability of at least the observed number of IN sectors out of 3.
- "Pattern" only if that probability is < 0.05 on both candidates.
