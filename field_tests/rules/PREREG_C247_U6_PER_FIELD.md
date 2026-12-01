# PREREG C247 — U6 hold alignment from each field's own μ (Danny 05:26: "Go for it")

Locked 2026-12-01.

U6's δ_max table (D2616) was tabulated against m32 at the old point (Vol 1.92e4, H_inf 4.96e12). The physical variable in D2616 is μ = 0.348 m32/(√Vol H_inf), the modulus mass over H_inf. δ_max depends on m32 only through μ.

## Change
- Tabulate δ_max(μ) once, with exactly the D2616 loop (same S1 package response, decays.observables, ΔN_eff window, D ≤ 1e3), on 20 log-spaced μ from 1e-3 to 1.
- U6 reads (m32, Vol, H_INF) and computes μ, then interpolates δ_max in log μ: eps_allowed = exp((2/3) δ_max) − 1, as before.
- Outside the S1 response range (μ < 0.0566), D2616's own r_of clamps to the lowest μ curve. The table inherits that clamp, and U6 reports mu_in_S1_range = 0/1.

## Control
At the old point the new U6 must reproduce the old pts16 values within 2%: μ for m32 = 1e13 and 1e14 at Vol 1.92e4, H_inf 4.96e12.
