# PREREG D2443 — a kappa = 2 in both locked models (owed by D2437), locked 29 Nov 2026 ~07:16Z before running
Same code as D2424 (tools/bridge/coupled_ramp.py, run(h = 0.1, a kappa = 2)) and D2437 (tools/bridge/two_field_ns_r.py, run(copy, racetrack, a kappa = 2) plus
its control), loaded by tools/bridge/ak2_check.py without changes.
**Verdicts (fixed now, the original locks' rules).** Hand-over: PASS if the size ends within 1% of s* with leftover < 1 AND backreaction at 50 and 60 e-folds
< 1e-2 (D2424). n_s/r: SAFE if, vs the control at N* = 50 and 55, n_s moves by < 0.0015 and r by < 10% (D2437). Both are reported; a kappa = 2 works only if
BOTH hold. (D2428: a kappa = 2 means one unit of flux on a group of dual Coxeter number ~6.3, i.e. 6-7 — the ranks v4 already has.)
**One run.**
