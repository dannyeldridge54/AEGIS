# PREREG C281: Fisher-layer definitions and thresholds (locked 2026-12-01 08:40 CT, before the first Fisher run)

## Residuals
- **Data pull.** (prediction − datum)/σ, with σ from the registry (theory σ added in quadrature where the unit has one).
- **One-sided bound.** softplus(margin/w) with w = 0.1 on the light's own margin scale. It is zero well inside the bound and grows linearly outside.
- **Theory condition.** A hard constraint; never in χ². A point that violates one is infeasible.
- **Margins.** From the C282 rewriter: log ratio when both sides are > 0, else (b − a)/max(|a|, |b|, 1e-30). A chained comparison takes the minimum margin.
- **One datum, one residual.** Residuals are keyed by the registry datum, with the dedupe groups applied.

## Coordinates and steps
- **Natural coordinates.** log for any dial whose box spans ≥ 20× (lungs.is_lin false), linear otherwise; each scaled to its box width (or log width).
- **Jacobian.** Central differences at two relative steps, h1 = 1e-3 and h2 = 3e-3 of the natural width.
- **Non-smooth columns.** A column whose two estimates differ by more than 10% (in L2 norm) is flagged non-smooth and handed to the scans.

## Directions (F = JᵀJ, natural units)
- **stiff:** eigenvalue λ ≥ 1 (the data fixes the direction to within one box width or better).
- **solid:** a stiff direction with σ = λ^{-1/2} ≤ 0.02 (2% of the box), the same rule as the C274 solid-lock.
- **flat:** λ ≤ 1e-4 · λ_max, or σ > 1 (wider than the box). Candidates for freezing or merging; any freeze also needs the census and a deviation entry.
- **effective number of determined parameters:** the count of stiff directions.

## Fit
- **Method.** Levenberg–Marquardt from the pinch island, damping μ0 = 1e-3, at most 50 iterations.
- **Acceptance.** It counts only if the χ² + bound penalty drops and no hard condition is violated. Otherwise the island stays.

## Reported every run
- the eigenvalue spectrum;
- the stiff, solid and flat lists;
- the effective count;
- χ²/dof with its p-value, counting only data pulls; dof = number of pulls − number of stiff directions;
- the expected number of EDGE lights under the null.

Changes go to PREREG_C281_FISHER_THRESHOLDS_DEVIATIONS.md.
