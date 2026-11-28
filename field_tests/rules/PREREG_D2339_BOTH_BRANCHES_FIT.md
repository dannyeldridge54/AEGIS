# PREREG D2339 — both branches fitted at once on one likelihood (28 Nov 2026; Danny 14:21: "do them both at once and see what the best parameters are")
Written and pushed before the run. One run.
**Likelihood:** rings.one_pass terms (as D2314) + m_tau (1776.93 +- 0.09). The w0/wa rows are NOT included (withdrawn, D2314a).
Two versions of the n_s row: (c) compressed 0.9728 +- 0.0029 as in D2314; (f) full-likelihood best fit on the PC, 0.9707 (Planck PR4, D2324) with
width 0.0040 — the width is ASSUMED (typical for that data), not read from a chain.
**Models (same code, same data):**
 A   — threshold Btilde free (grid -8..2 step 0.02), tilt C free (grid 0.50..1.50e-6 step 0.02e-6). 12 dials.
 AB  — "A then B": Btilde FIXED at -3.1006 (crossing content (3,2)+3+2 at rho, D2331), C free. 11 dials.
 A0  — no threshold (Btilde = 0), C free. 11 dials. Reference.
**Report:** best C, Btilde, lnL, chi2 of two-sided rows, each pull; score = lnL - (k/2) ln N with N = number of likelihood rows, k = dials.
**Decision rule (fixed now):** AB is preferred over A if score(AB) >= score(A); "indistinguishable" if |difference| < 1.
**Not tested:** anything structural (volume during inflation, origin of the potential); dark energy (scored separately on the PC likelihoods).
