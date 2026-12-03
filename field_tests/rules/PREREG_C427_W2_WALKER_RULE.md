# PREREG C427 W2 - board-walk ranking rule v2 (written 3 Dec 2026 04:05Z, before any rerun that uses it)
Disclosure (before the rule): the current rule (most IN, then fewest OUT, then smallest N) picked 2.11|0.1126 (N = 85) out of a tie at
IN 108 / OUT 27 between 7 vacua. In that tie, the SERAPIS n_s pull ranges from +11.4 sigma (the chosen one) to -0.04 sigma. The light
count treats an 11-sigma miss like a 2.1-sigma miss; the sigma information is dropped.
Rule v2: rank by (most IN, fewest OUT, then the chi^2 of the board's Gaussian data pulls - the U4 terms alpha_s, n_s, running, dNeff,
theta12, delta_CP from the board's own solver at the vacuum's C = chi/(4 (2 pi)^3 Vol) - then smallest N). Only the tie-break changes;
no master value, threshold or light is touched. Every downstream stage then runs on the v2 vacuum; the v1 results stay in the record
(UFE_DERIVE_ALL_RESULTS, git history).
