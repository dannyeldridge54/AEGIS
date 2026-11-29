# PREREG D2448 — a kappa = 3 and 4 in both locked models (D2443's thin n_s margin), locked 29 Nov 2026 ~07:55Z before running
Same code as D2424 / D2437 / D2443, loaded unchanged by tools/bridge/ak34_check.py (a kappa = 2 already done in D2443; not rerun).
**Verdicts (fixed, the original rules).** Hand-over: PASS if the size ends within 1% of s* with leftover < 1 AND backreaction at 50 and 60 e-folds < 1e-2.
n_s/r: SAFE if vs the control at N* = 50 and 55, |n_s shift| < 0.0015 and |r shift| < 10%. Reported: the a kappa range (2-4) that passes both, and the
n_s margin at each. Expectation by hand (disclosed): larger a kappa switches on later, adds fewer e-folds, so the n_s shift shrinks; the risk is the
hand-over leftover growing as the switch-on approaches a sudden one (D2418's k = 0 case left 3e4).
In flux terms (D2428): a kappa = 3 -> N = 4.2 (m = 1) or 8.4 (m = 2); a kappa = 4 -> N = 3.1 (m = 1) or 6.3 (m = 2).
**One run.**
