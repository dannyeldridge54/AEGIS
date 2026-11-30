# PREREG S2 — two hidden values: targets t = h_a * h_b + z from a small hidden pool (Santa 2026)
Locked 30 Nov 2026 (loop tick 4) before computing.
Detectable form: if targets are products of values from a shared hidden pool plus a small offset, pairs of targets share a large hidden
factor after removing their offsets. Test per target pair (i, j): max over z_i, z_j in [-16, 16] of gcd(t_i - z_i, t_j - z_j) >= 2^20
(and the gcd is not explained by both targets already sharing it with z = 0 counted separately). Chance per pair ~ 1089 x 2^-20 ~ 0.1%.
Statistic: share of pairs with a hit, per practice family and for a 200-puzzle scored sample (every 5th).
Pass (pool structure exists): shared or mixed family hit share >= 5x the independent family's AND >= 1% absolute.
Otherwise FAIL (no detectable two-hidden-value pool; the 123,456 route through it is closed for this form).
