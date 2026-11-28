# PREREG D2302 — K10: which backgrounds give a scalar a GEOMETRIC tower that survives refinement? (locked 28 Nov 2026 before running)
Follow-up to D2301 (q is a ruler on a flat interval). One scalar, Schrodinger form -psi'' + V(z) psi = lambda psi (lambda = 4D mass squared), z in [1, 1e6],
Dirichlet ends. With z = e^t, psi = e^{t/2} phi: -phi_tt + (c + 1/4) phi = lambda e^{2t} phi for V = c/z^2 — a generalised eigenproblem on a UNIFORM t grid
(second-order finite differences, n interior points). Cases:
- A flat: c = 0. (A linear-dilaton background is A plus a constant gap k^2: same spacing, shifted; noted analytically, not run.)
- B AdS5 massless scalar: c = 15/4.
- C scale-invariant attractive well beyond the critical strength: c = -(nu^2 + 1/4), nu = 3 (a bulk mass below the Breitenlohner-Freedman bound).
Analytic expectation written now: A, B have only positive lambda with ratios lambda_{n+1}/lambda_n tending to 1 (not geometric). C has a tower of NEGATIVE
lambda with ratio exp(-2 pi/nu) = 0.12312 between successive states (Efimov-type), about nu ln(1e6)/pi = 13 states.
Rules. "Geometric" = the four ratios between consecutive states 3..7 (counted from the most negative for C; from the lowest for A, B) agree with one another
within 10%, and differ from 1 by more than 20%. "Survives refinement" = those ratios change by < 1% between n = 2000 and n = 4000.
Verdicts: A, B expected NOT GEOMETRIC; C expected GEOMETRIC with ratio within 5% of 0.12312 -> overall label "GEOMETRIC ONLY WITH NEGATIVE MASS-SQUARED"
if exactly that pattern occurs; any other pattern is reported as found. One run; fixes only via DEVIATIONS. Engine check K10, rows 17, 59.
