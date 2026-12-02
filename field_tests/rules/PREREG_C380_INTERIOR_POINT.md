# PREREG C380 — interior symmetric point of the lead host (R2 route 1, handoff C014 step 1)
Locked 2026-12-02 before any computation of the quantities below.

Host: P(7,2,12,6,3)[30], h21 = 49. Invertible (Berglund-Huebsch) point W = x1^4 x2 + x2^15 + x3^2 x4 + x4^5 + x5^10.

## Computed (exact, rational/modular arithmetic; code cubemind_jobs/wheels/r2_interior.py)
1. G_max = diagonal phase symmetries of W (order must equal |det E| = 6000), G_SL = elements with prod(lambda_i) = 1 (keeps Omega
   invariant so W0 != 0 is allowed), J = (w_i/30). Group acting on moduli: G_SL/<J>.
2. Polynomial deformations: dim R_30 of the Milnor ring R = C[x]/(dW), by linear algebra (monomials of degree 30 minus the span of
   m * d_iW), and independently from the Poincare series prod (1 - t^(30-w_i)) / (1 - t^(w_i)). n_poly = dim R_30; n_nonpoly = 49 - n_poly.
3. Characters of a monomial basis of R_30 under G_SL; h_inv = number of G_SL-invariant directions.
4. Yukawa couplings C_abc = coefficient of the Hessian class in m_a m_b m_c in R_90 (top degree 90 = 5*30 - 2*30).
5. Mass matrix of the polynomial moduli with G_SL-invariant (1,2) flux (special geometry: D_a D_b W ~ C_abc G^c, c over invariant
   directions only): M(f) = sum_{c in inv} f_c C_abc; generic rank = rank at random complex f (3 draws, max).
## Teeth (must pass before any result is read)
T1 Fermat quintic: |G_max| = 5^5, dim R_5 = 101, Poincare series agrees, G_SL/J invariant deformations = 1 (x1x2x3x4x5).
T2 our W: |G_max| = 6000; linear-algebra dim R_30 = Poincare coefficient; total Milnor number = prod(30/w_i - 1) = 2484.
T3 quintic Yukawa: (x1x2x3x4x5)^3 has a nonzero Hessian coefficient.
## Pass lines (fixed now)
PASS: rank M = n_poly (every polynomial modulus massive with invariant flux) — then the flux count N_flux at this point is the next test
(periods needed; NOT computed here).
PARTIAL: report rank / n_poly and which charge sectors stay massless.
FAIL: rank M <= n_poly/2.
Non-polynomial (twisted-sector) moduli are NOT covered by this test and are reported as open.
Labels: this is a symmetry/selection-rule count (numerical evidence), not a vacuum construction; tadpole and g_s, W0 at this point are open.
