# PREREG D2622 — derive the Z-mid constant C = 1.65 and its bias (2026-11-29)
Claim to test: C = (43/7) * Br_a * (10.75/g*)^(1/3) * F_mod * F_inf, with Br_a = 1/(1+Z^2) = 1/2, and g* = 106.75 (constant in the engine; T_end set high).
 F_mod = sqrt(2) Gamma(3/2) = 1.2533 — exact non-sudden factor for matter decaying in a radiation background (a ∝ t^(1/2)).
 F_inf = (A_sudden/A_exact)^(3/4) — non-sudden factor for inflaton reheating, where A = rho_r a^4 at late times
  (A_sudden: all inflaton energy converted at H = Gamma_inf).
  V1: numerical one-fluid integral (inflaton -> radiation, Radau, start at H0 = 1e6 Gamma).
  V2: matter-era analytic, ((2/3)^(2/3)/Gamma(5/3))^(3/4) = 0.8816.
  V3: the same numerical integral started at H0 = 1e3 Gamma (start-independence check).
Goalposts:
 G1: |C_A(V1)/1.65 - 1| <= 3%  (analytic C derived).
 G2: the engine's C(m) = actual/(r sqrt(Gamma_inf/Gamma_phi)) at delta = 0.01, for m3/2 in {3e11, 1e12, 2.72e12, 1e13, 1e14, 9.93e14}
     approaches C_A as Gamma_phi/Gamma_inf -> 0: |C(3e11)/C_A - 1| <= 1%, and |C/C_A - 1| is monotone non-decreasing in Gamma_phi/Gamma_inf.
 G3 (report): the bias of the fixed-C predictor, explained as the finite-separation correction (sign and size).
Tolerances fixed now; no refit.
