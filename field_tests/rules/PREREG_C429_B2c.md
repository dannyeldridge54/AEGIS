# PREREG C429 B2c - E3 (D-brane instanton) zero modes at the dP3 point: can an E3 lift the massless quark family (B2) or give N_R a Majorana mass (B4)? (written 3 Dec 2026 16:05Z, before the decisive run)

## Disclosure (what was looked at first)
- Code: dimer.py (triangles, tilings, control, dp3, yukawa_from), ufe_derive.py stages B1 (_quark_spectrum, tripartite_check), B2, B3, B3b, B4,
  _vac, tau_s; PREREG_C428_B3b.md, PREREG_C429_A2c.md (format); UFE_DERIVE_ALL_PLAN.md lines on B1/C1 ("second dP3" hosts blow-up inflation).
- Literature (summaries of the full texts fetched from arXiv):
  * 0711.1316 is Ibanez & Uranga, "Instanton induced open string superpotentials and branes at singularities" (NOT Blumenhagen-Cvetic-Lust-
    Richter-Weigand as the task text says). Sec 2.1 (O(1) CP factor -> exactly two neutral fermion zero modes; U(1) instanton has four),
    Sec 2.2 eq (2.2)-(2.3) (E3-D3 zero modes, coupling Tr Phi eta eta), Sec 3 eq (3.3) (W ~ e^-S det Phi_r), Sec 4.1 eqs (4.4)-(4.7)
    (trinification at C^3/Z3: eta (1,1,3), eta-bar (1,3b,1), W = e^-S eps eps Phi Phi Phi, shift 3 Lambda_L - 3 Lambda_R), Sec 4.3 (multi-
    instanton), Sec 4.4 eqs (4.19)-(4.22) (Z3 orientifold, U(4), W = eps Phi Phi), Sec 4.5 (mu-term with D7 vevs), Sec 6 (unbroken
    U(1)_{B-L} forbids Majorana masses), App C eqs (C.1)-(C.2) (toric rule: alpha_i Phi_ij beta_j, W ~ e^-T det Phi_ij, needs n_i = n_j,
    footnote 8: otherwise unpaired modes, contribution vanishes unless extra intersections).
  * 1106.6039 Dolan-Krippendorf-Quevedo (dP3 model building): Sec 2.6/2.6.1 + App C (E3 on cycles of perfect matchings; zero modes as for a D7
    on that cycle; every zero mode must appear exactly once; two neutral modes need an orientifold image or a D7 on the cycle; mu-term
    eq 2.12), Sec 2.7 (Majorana via instanton not realised: U(1)_{B-L}), Sec 3.4 (massless lightest family "characteristic of toric
    singularities", lift argued only from bulk/radiative global-symmetry breaking).
  * 1002.1790 Krippendorf-Dolan-Maharana-Quevedo (abstract: toric models with 3 generations have a massless lightest quark family).
  * hep-th/0703028 Cvetic-Richter-Weigand (abstract: Majorana masses from O(1) instantons with rigid cycles, two charged zero modes per pair).
  * 0803.2876: NOT read (link blocked here).
- Hand reasoning done BEFORE this file (disclosed): (i) a multiplicity count suggests the 18-field quiver has NO arrow-reversing
  involution (the multiplicity-3 pairs 3->5, 4->5 share a head; their reversals would have to share a tail); (ii) the U(1)_5 charge
  of a fractional E3 on any node v != 5 is N_5 (n(5->v) - n(v->5)) != 0 while a quark mass operator has U(1)_5 charge 0;
  (iii) App C rank matching (n_i = n_j) holds only for a_i4 (1 x 1). None of this has been run; the code below decides.

## Method (code: cubemind_jobs/wheels/ufe_derive_e3.py, d_B2c)
1. Orientifold involutions. All node permutations s with s^2 = 1 (76 for 6 nodes) such that the arrow multiset {(i,j)} equals the reversed
   image {(s(j), s(i))}, rank(s(v)) = rank(v), and (if any survive) a field bijection mapping the term set of at least one tiling onto
   itself. Invariant nodes listed. Control: C^3/Z3 (3 nodes, 3 arrows per edge) must give the 3 transposition involutions (each fixes one
   node), the known Z3 orientifold of Ibanez-Uranga Sec 4.4 (fixed node empty, two nodes identified).
2. E3 catalogue (local, at the dP3 point; D7 = one flavour node F with the B3b 3-7 spectrum):
   F_v  fractional E3 on node v. N_v = 1 (v = 0,1,2,4): alpha modes from arrows u->v (N_u each), beta from v->w (N_w each), E3-D7 modes
        |net_v| with the B3b orientation; couplings alpha Phi beta from every superpotential triangle through v (with E3-D7 triangles
        using 3-7 arrows, coefficients random complex = unknown). N_v >= 2 (v = 3, 5): ordinary SU(N_v) gauge instanton: count N_f;
        1-instanton W only if N_f = N_c - 1 (Affleck-Dine-Seiberg).
   D_X  App C divisor E3 for each field X (u->w): alpha at u (n_u), beta at w (n_w); if n_u != n_w, completion by E3-D7 modes only via
        existing 3-7 arrows (F->w for extra alpha, u->F for extra beta); otherwise the contribution vanishes.
   P_m  1106.6039 App C perfect-matching E3: block-diagonal product of the D_X blocks over X in the perfect matching m (all perfect
        matchings of one tiling enumerated).
3. Zero-mode machine: M (alpha x beta, colour/SU(2) indices kept explicit, fields random complex, uncoloured background: Higgs a_i3 ~ 1e-4,
   flavons a_i4 ~ 1, 3-7 singlets ~ 1, 3-7 doublets 0). Generated operator O = det M (0 if M is not square or has a zero row/column).
   Colour degree: scale every coloured field by t, extract the coefficients of det M(t) in t by a discrete Fourier transform on
   |t| = 0.5 (16 points); quark-bilinear content exists only if the t^2 coefficient is non-zero.
4. Quark-zero test (B1 harness): the 6x6 B1 mass matrix (rows c3_k, c4_k, cols b_i_al; tiling T[k], v ~ 1e-4, w ~ 1) plus eps * H, where H
   is the (c, b) Hessian of O at the background (colour index 0, SU(2) component along the Higgs vev). LIFT means sigma_min/sigma_max > 1e-10
   at eps = 1e-3 AND the log-log slope of sigma_min between eps 1e-2 and 1e-4 lies in [0.8, 1.2]. Positive harness control (fixed now):
   H = a single entry (c4_0, b1_0) must give LIFT; negative control: H = 0 must not.
5. Gauge-charge rule (FACT, exact up to the e^-T shift): charge vector of each E3 q_u = N_u (n_alpha(u) - n_beta(u)); a quark mass
   operator (one c, one b, uncoloured rest) has U(1)_5 charge 0. Minimal number of fractional E3s with total U(1)_5 charge 0 reported
   (multi-instantons are NOT counted toward the verdict).
6. Local-isometry rule for higher-order zero-mode couplings (beyond the cubic App C rule): for every rank-matched D_X, every path from the
   alpha node to the beta node of length <= 7 containing exactly one c and one b is compared with X under all perfect-matching charges
   (the toric U(1)^3 isometries + baryonic); equal gauge charge but different perfect-matching charge = forbidden by an exact isometry of the
   local cone. Global (compact) breaking of the isometry is NOT counted, only listed.
7. Majorana (B4): candidate N = SU(3) x SU(2) singlets: a_i4 (D3) and the 15 3-7 singlets. Generated N N needs an E3 with charge 2 dN.
   Checked: every F_v / D_X / P_m operator for a term quadratic in one N; the O(1)-with-image case (dP3 point off the O7, E3 on an
   orientifold-invariant divisor through the point and its image: charge 2 dX, operator det X * det X') reported as conditional; massless-U(1)
   kernel {c : sum_u c_u N_u I_uv = 0 for all D3 nodes v} (local Stuckelberg-free U(1)s) and whether 2 dN is charged under it; existence of a
   renormalisable Dirac coupling L H N (triangle) for each N.
8. Control (fixed now): Ibanez-Uranga Sec 4.1 trinification, C^3/Z3 ranks (3,3,3), E3 with alpha at L, beta at R coupled to one Phi^r (3x3):
   the machine must return a cubic operator with exactly 6 monomials (eps eps Phi Phi Phi, eq. 4.6) and E3 charge (0, +3, -3) (eq. 4.7).
   Also dimer.control() must PASS. Either control failing -> status FAIL "no verdict".

## Pass test (fixed now)
- Orientifold scenarios counted: (a) a quiver involution from step 1 with O(1) on an invariant node; (b) the dP3 point off the O7 (images
  elsewhere), quiver unprojected; an E3 on an orientifold-invariant divisor is then allowed to be O(1) (assumed possible, not shown).
- PASS: some E3 (F_v, D_X or P_m) in scenario (a) or (b) gives LIFT in step 4 at the local level (steps 3, 6).
- FAIL: controls pass and no E3 in either scenario gives LIFT at the local level.
- EDGE: the LIFT decision of some candidate depends on unknown data (e.g. it changes when the random 3-7 couplings are redrawn or set to
  zero), or the controls are inconclusive.
- Per term verdicts GENERATED / FORBIDDEN (zero modes, charges, isometry, orientifold) / UNDECIDED (name the missing datum) for B2 and B4.
  B4 does not set the stage status.
- Residuals that do NOT enter the verdict (listed in the note): multi-instantons, global breaking of the local isometries, E3s on cycles not
  passing through the dP3 point (e.g. the LVS small cycle tau_s), and other toric phases of dP3 (Seiberg duals with different ranks).
- Labels: anything that depends on the identification T = 2 pi tau_s or on M_s stays ESTIMATE; no number is fitted.
