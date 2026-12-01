# PREREG C255: U6 from each field's own μ with a refined δ_max (follow-up to C247 D1; locked 2026-12-01 06:20 CT)

## Why
C247 failed its control. D2616's δ_max loop is quantised: it scans δ on a 120-point log grid from 0.005 to 0.6 and keeps the last passing δ, so each step is 4.1%. The locked 2% tolerance sat below that resolution.

## Method (locked)
- **Same physics as D2616, unchanged.** The S1 package response r_of, decays.observables, the ΔN_eff window and D ≤ 1e3.
- **Refinement.** After the D2616 scan finds the last passing grid point δ_k and the first failing point δ_{k+1}, bisect in log δ between them for 12 steps. δ_max is the last passing point.
- **Edge cases.** If δ_0 fails, δ_max = 0. If every point passes, δ_max = 0.6, as in D2616.
- **Table.** δ_max(μ) on the C247 μ grid: 20 log-spaced rows from 1e-3 to 1, plus the D1 log-midpoints below μ 0.1.
- **U6.** U6 reads (m32, Vol, H_INF) and computes μ = 0.348 m32/(√Vol H_inf). It interpolates δ_max in log μ; eps_allowed = exp(2/3 δ_max) − 1. It also reports mu_in_S1_range.

## Control (locked; exact, not a tolerance)
At the old point (Vol 1.92e4, H_inf 4.9576e12, m32 = 1e13 and 1e14), the refined δ_max computed directly at that μ must lie in [δ_old, δ_old × (0.6/0.005)^(1/119)]. δ_old is the D2616 batch value. The true boundary lies between D2616's last passing and first failing step.

U6 must also be self-consistent on its table: at the two control μ, the interpolated δ_max must be within 2% of the directly computed refined value. On a smooth refined curve this is now a meaningful test.

## If it fails
U6 stays on the old m32 table, and C255 is reported as not closed.
