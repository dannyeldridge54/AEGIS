# D2620 deviations (written before rerun)

D1. Log-periodic detector v1 (shuffle null) gave false positives: it flagged every column of the
oscillatory release trace and the short series (n=16, n=26). A shuffle destroys autocorrelation,
so any smooth or red residual looks significant. v1 verdicts are VOID.

D2. Lens v2 changes (aegis_engine/lens.py):
 - null = AR(1) red noise with the residual's own lag-1 correlation and variance (200 draws, seed 13);
 - minimum raw length n >= 32, else 'too-short';
 - peak search starts at k=2 (at least 2 periods inside the range);
 - new exponential-law detector (compass OLS / Theil-Sen / finite-difference on ln y vs x);
 - known-fact list (p prime for Mersenne exponents is a theorem; chi even) so these are not reported as findings.
 A phase-randomised null was tried first and rejected before any target data was read: it keeps
 the power spectrum, so it cannot detect a real ripple (synthetic lambda=2 ripple gave p=0.755).

D3. v2 validation on synthetic data, done before the rerun: ripple lambda=2 -> LOG-PERIODIC 1.995;
 weak ripple lambda=3 + noise -> LOG-PERIODIC 3.162; noise power law, smooth curvature, sin(x) -> none.

D4. Rerun = D2620a: the same four targets (T1-T4), same columns, pass rules unchanged; only the
 log-periodic verdicts and the new exponential block are read. Output: field_tests/results/d2620a_fractal_lens_v2.json.
