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
