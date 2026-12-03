# PREREG C429 A2c - flux masses of the 6 sigma-even twisted complex-structure moduli (written 3 Dec 2026, before the decisive run)

Disclosure (what was looked at first): the code of e2_vacuum.py (Periods, Vacuum, offsector_mass, higher_order_test, _zsum, char_key),
d_A2b in ufe_derive.py and the twisted-state finder tw2.py with its stated output (sectors 10, 20: y5^3, y4*y5; sector 15: y2^2*y4, y2^5);
the solved vacuum a723d5aa1c7b:x2 vac_solved (F, H, t, tau, W0 5.7807, g_s 0.11035); literature summaries of 2406.03435 (1^9 model only,
twisted sector has no marginal (c,c) states, mass matrix eq. 3.15) and 2407.16756 (2^6 model, (c,c) ring purely untwisted), and Krawitz
0906.0796 Def. 13 / eq. (2.7) (B-model orbifold product). Analytic structure below was worked out by hand. NOT yet computed: the list of
G_SL-invariant deformations, the characters of the twisted products, and any pairing value.

## Method
1. Twisted x twisted product (Intriligator-Vafa NPB 339 (1990) 95; Krawitz 0906.0796 eq. 2.7): for g in sector k and h = g^-1,
   (m_a |k>)(m_b |30-k>) = N_k * m_a m_b * gamma_k |0>, with gamma_k * hess(W|Fix g) = (mu_g/mu) hess(W) in Jac(W), i.e. gamma_k = the
   Hessian determinant of the FULL W(t) over the variables NOT fixed by g (sector 10/20: (y1, y2); sector 15: (y1, y5)), all variables kept.
   N_k = product of twist-field normalisations (unknown, non-zero, independent of a, b within a block): reported as UNKNOWN.
   Check before use: gamma_k * hess(W|Fix g) is proportional to hess(W) modulo the Jacobian ideal (computed with sympy Groebner reduction).
2. Grading (FACT): products sector k x sector l land in sector k+l. Only k+l = 0 mod 30 reaches the untwisted sector where the flux lives;
   10x10, 20x20, 15x10, 15x20 land in sectors 20, 10, 25, 5 -> zero pairing with an untwisted flux. Mass matrix = block (10 x 20) + block (15 x 15).
3. Degree check: deg(m_a m_b gamma_k) must equal 2 (a degree-2 untwisted element, like x^{K_a+K_b} for untwisted moduli).
4. Character (G_SL) selection rule: char_key of every monomial of m_a m_b gamma_k (S['gsl']); non-zero character -> the symmetric-sector flux
   pairing vanishes exactly (FACT). Also report which of the 4 invariant deformations could carry the Yukawa C_abc (c untwisted).
5. Pairing (same route as the untwisted D_a D_b W in offsector_mass / higher_order_test): with P_ab(t) = m_a m_b gamma_k(W(t)) expanded in
   monomials (coefficients polynomial in t), z_ab = sum_monomials coef * _zsum(P, t, (K_mono,), om);
   M_ab = G.Q.z_ab + K_ab W,  K_ab = -(z_ab Q zbar)/(z Q zbar)   (= the (1,2)-projection pairing; invariant under F^2 representative shifts).
   Physical masses also need the twisted Kahler metric (positive, unknown normalisation): rank of M is what decides massive / massless.
6. Control (fixed now): the same pairing code, fed P = x^{K_a} x^{K_b} for a non-invariant untwisted pair with conjugate characters, must
   reproduce the offsector_mass / higher_order_test D_a D_b W element at the same series order to relative 1e-10.
7. Convergence: run at series orders 18 and 24; singular values of each block must agree to relative 1e-3 (else the verdict is ESTIMATE).

## Pass test (fixed now)
- Block "non-zero rank 2" means: smallest singular value / largest > 1e-6, and largest singular value / cancellation scale > 1e-8, where
  the cancellation scale = sum over the 10 flux components of |G_i (Q z_ab)_i| + |K_ab W| maximised over the block.
- PASS: both blocks (10x20 and 15x15) have rank 2 -> all 6 twisted moduli massive at quadratic order (up to the unknown N_k, which cannot
  turn a non-zero into a zero).
- EDGE: any block rank < 2 (some twisted moduli massless at quadratic order; then name the flat directions), or control fails to decide.
- FAIL: control (step 6) fails or gamma check (step 1) fails -> no verdict.
- ESTIMATE: orders 18/24 disagree beyond 1e-3.
Caveats fixed now: the flux is taken to have no twisted-sector component (rational decomposition of H^3 by sector; integral glue is stage A3);
Kahler-connection terms beyond quadratic order not included; physical mass values need N_k and the twisted Kahler metric (unknown).
