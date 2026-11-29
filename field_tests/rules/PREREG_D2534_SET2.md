# PREREG D2534 — Set 2 (V9): where v6's families live, and what that does to the Yukawa matrices
Locked 29 Nov 2026 before computing.
Model: published magnetised-D7 MSSM (hep-th/0412150) as used in v6: U(4) on D7_1 (1,0)(3,1)(3,-1); SU(2)_L on D7_2 (0,1)(1,0)(0,-1);
SU(2)_R on D7_3 (0,1)(0,-1)(1,0). Orientifold image of a stack: (n, -m) on every torus. Per-torus index I^r_ab = n_a^r m_b^r - m_a^r n_b^r.
Compute (code): for the sectors (U4, L), (U4, L'), (U4, R), (U4, R'), (L, R), (L, R'): the three per-torus indices and their product.
Rule (Cremades-Ibanez-Marchesano, hep-th/0404229: on factorisable tori the Yukawa of a triangle is a PRODUCT of one factor per torus, and the
family index of a sector is carried by the torus where |I^r| > 1):
- If the left-handed families (U4-L sector) and right-handed families (U4-R sector) carry their multiplicity on DIFFERENT tori, the 3x3 Yukawa
  matrix for one Higgs is an outer product u_i v_j -> RANK 1 (one massive family at tree level). Verdict: RANK-1.
- If on the SAME torus, the matrix is a theta-function matrix on that torus; then compute its singular-value ratios at U = rho. Verdict: RATIOS (numbers).
- The Higgs sector (L-R) is reported (chiral or non-chiral).
One run.
