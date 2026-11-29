# PREREG D2421 — step-size check of D2418's k = 1 case, locked 29 Nov 2026 ~05:00Z before running
**Question.** D2418's solver takes steps up to 0.05 e-folds; the racetrack's oscillation period near the end is ~0.003 e-folds (D2420). Is D2418's
k = 1 leftover energy (0.10398, miss -0.0237%) a resolved number?
**Method.** tools/bridge/resolution_check.py: D2418's own run() for (h, k, K) = (0.1, 1, 1.67e5), same equations, start, tolerances (Radau, rtol 1e-7,
atol 1e-10); the only change is the largest step: 0.05 until 4.5 e-folds before the end of inflation, 5e-4 from there to 3 e-folds after.
**Verdict (fixed now).** RESOLVED if the new leftover is within a factor 1.5 of 0.10398 (and status 0). UNRESOLVED if it differs by more: then D2418's
numbers for every case are flagged as step-size dependent, D2418's verdict is still applied as locked but reported as NOT RELIABLE, and any use of it
waits for a resolved rerun under a new lock. This check does not change D2418's lock or verdict rule.
**One run.**
