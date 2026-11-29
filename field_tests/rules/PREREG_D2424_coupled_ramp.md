# PREREG D2424 — the racetrack switched on by the rolling coupling itself (f = T + kappa S), locked 29 Nov 2026 ~05:25Z before running
**Idea.** Term 12 owes "racetrack coefficients that form continuously in the rolling field" (D2362, D2418). The standard way a condensing gauge group's
strength depends on another field is its gauge kinetic function: f = T + kappa S gives a racetrack factor exp(-a kappa Im S), which along our path
switches the racetrack on as exp(-a kappa (y(N) - y_end)) — off early, on at the end, with no new function. a kappa near 0.2-0.5 is what a rank 12-30
condensate with kappa = 1 gives (a = 2 pi / N) [standard form; the value of kappa for our branes is NOT derived].
**Model.** D2418 exactly (h = 0.1, K = 1.67e5, same path, solver, units), with the linear ramp replaced by exp(-a kappa (y(N) - y_end)), y_end = 3.60.
Cases a kappa = 0.3, 0.5, 1.0. Also reported: the racetrack term's push on the coupling relative to inflation's own slope ("backreaction"), at 50
and 60 e-folds before the end and its maximum from 5 to 60 (the CMB window is 50-60).
**Verdict (fixed now).** PASS for a given a kappa if: the size ends within 1% of s* with leftover energy below 1 (D2418's rule) AND the backreaction at
50-60 e-folds is below 1e-2 (the term barely touches observable inflation). Reported per case; the overall result says which a kappa range passes.
**Disclosed by hand (D2424 working, not a result).** Ramp at 50 e-folds: 1.9e-6 (a kappa 0.26) to 1e-11 (0.5); so I expect 0.3 to be marginal on
backreaction and 0.5-1.0 to pass; 1.0 switches on in the last ~1 e-fold (k ~ 1 in D2418 terms, leftover ~0.1).
**One run.** tools/bridge/coupled_ramp.py -> field_tests/results/d2424_coupled_ramp.json.
