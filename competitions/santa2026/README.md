# Kaggle Santa 2026 — The Elf Calculator (entered 29 Nov 2026)
Code only; the competition data and submissions are NOT committed (competition rules).
- scorer.py: exact replica of the rules; reproduces the sample baseline 1,490,379 with 0 invalid.
- solver_v1.py: digit table 1..K + variable-radix Horner (exact divisors first) + delta from the previous target + exact search for tiny puzzles -> 312,835.
- solver_v2.py: beam search (width 16) over the decomposition -> 269,707 (all 1,000 valid).
Next: deltas from any kept earlier target, smarter tables (include seeds, non-contiguous), larger beam, shared sub-results across targets.

## Versions (scored set, lower = better)
- v2 beam 16: 269,707
- v4 wheel of highly composite multipliers: 249,468 (-7.5%)
- v5 seeds kept + config sweep, beam 32: practice sample -3.3% vs v4 (scored run pending)
- v6 two-register finishing terminals: practice sample +1.2% vs v5 — rejected
- v7 relation edges b*q = a*p + e (continued fractions of target ratios) + greedy target order: practice sample -3.7% vs v5 (shared family -8.5%)
- net.py: best valid program per puzzle across all files; v1+v2+v4 net = 248,224

## Pattern scan (29 Nov 2026), target pairs with a hidden small-ratio relation (excess > 12 bits)
independent 0.30% (null control) | mixed 2.0% | shared 7.2% | multiplicative 7.9% | scored set 4.85%
Largest prime factor share of bits: shared 0.51, mixed 0.53 vs ~0.62 for random integers (smoother -> built from products).
- v7 beam 32 on scored set: 231,208; net (v1,v2,v4,v7) 230,594; after polish 230,358 (-14.6% vs baseline-era v2 269,707)
- v12 multi-start order (cheapest/smallest/largest first): 11,706 vs v11 11,708 on practice sample (-0.02%, 3x time) — not adopted; default starts=(None,) = v11
- tick 3 setup shrink: lighter setups (32-38 registers) worse overall (+0.6%) but -1.0% on multiplicative; v11 now adds them only for puzzles with targets < 2^42
- v11 (anchors=3, extra HC, smooth spoke, lighter setups for small puzzles) beam 32: 227,019; net (v1,v2,v4,v7,v11) 226,934; polished 226,493
- v13 = v11 + addends from any register (r_all): practice sample 11,454 vs v11 w32 11,617 (-1.4%; independent -2.0%); beam 64 alone -0.18%. Full scored run started.
- v13 scored 223,899; net (v1,v2,v4,v7,v11,v13) 223,860; polished 223,453 (delivered santa2026_submission_v13net.csv)
