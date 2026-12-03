# PREREG C434 FOLDIN - fold unknown physics into every node: margin laws (quadratic/cubic), quadratization, theory fold-in (written 3 Dec 2026 ~20:45Z, before any scoring)
Danny 14:33-14:41 CT: full lensing/fitting/derivation/perturbation at every node, plus a quadratic/cubic "cubification" to fold unknown theories and unknown physics
into a scientific fit; build fully, teeth it, send it over.
POINTS (fixed): the 51 real flux vacua of C429 CURVE + a 7 x 7 grid g_s in [0.095, 0.125] x W0 in [2, 8] (log-spaced), p 0.75; each point = one sieve Core.evaluate
 (exact board, its per-light residuals and all numeric values). z = (ln g_s - ln 0.10649, ln W0 - ln 3.7895).
PART 1 MARGIN LAWS (unknown physics inside a node, model-agnostic): for every light failing at the lead (scored OUT/EDGE) whose residual is continuous (kind bound /
 pull / condition), its signed margin m(z) (pull for 'pull', margin otherwise) is fitted by full polynomials in z of degree 0, 1, 2, 3 (1, 3, 6, 10 terms), least squares.
 Degree chosen by BIC = n ln(RSS/n) + k ln n. Coefficient errors: Fisher (sigma^2 (X^T X)^-1, sigma^2 = RSS/(n - k)). Classes:
  OFFSET  - degree 0 wins: the formula is off by a constant independent of the centre (a missing constant/term); size = m0 +- error.
  LAW     - degree >= 1 wins: the failure scales with the centre; the fitted polynomial is a correction-law candidate; report where it predicts m <= 0 (IN) on the points.
  RIGID-D - discrete residual: no margin exists; reported as structure (must be recast as a continuous quantity before it can be folded).
PART 2 QUADRATIZATION: every degree-3 law is rewritten exactly as a quadratic form in lifted variables (z1, z2, w1 = z1^2, w2 = z1 z2, w3 = z2^2) - the lifted form is reported
 and must reproduce the cubic's predictions to 1e-10 (teeth). This gives every folded law the same shape.
PART 3 THEORY FOLD-IN: a theory pasted as 'lhs = rhs' (sieve equation syntax). lhs = a board quantity; symbols that are board values are read per point; any other symbol is an
 unknown coefficient, fitted (scipy least_squares on ln lhs - ln rhs, or lhs - rhs if signs mix) over the points, Fisher errors. BASELINE = the generic cubic in z fitted to the
 same lhs. The theory is credible only if BIC(theory) < BIC(cubic) - 2 (it must beat generic unknown physics with its own parameter count). A credible theory then goes to
 sieve.intake (its own auto-lock, F0-F4) for board scoring - never scored here.
TEETH (before any real scoring): T1 planted m = 1 + 2 z1 - 0.5 z1^2 (+ noise 0.01): degree 2 chosen, coefficients within 3 sigma; T2 planted constant + noise: degree 0;
 T3 quadratized cubic reproduces predictions to 1e-10; T4 positive control theory 'Vol = c*W0*exp(a/g_s)' on the real points: fits, rel residual < 5 %, beats the cubic;
 T5 negative control 'Vol = c*W0**k' (no g_s): must NOT beat the cubic; T6 Core at the lead scores 25 OUT.
LABELS: margin laws and folded theories are specs/candidates, never derived. No master, light, threshold or data change. Outputs cloud_runs/C434_foldin.json, FOLD_IN.md,
 wheel mode `python wheel.py fold` (laws) and `python wheel.py fold "<theory>"`.
