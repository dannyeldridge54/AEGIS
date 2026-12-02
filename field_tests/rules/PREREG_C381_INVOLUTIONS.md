# PREREG C381 — orientifold involutions at the invertible point (R2 route 2, handoff C014 step 2)
Locked 2026-12-02 before computing. Builds on C380 (same W, same basis, same code module).

1. Enumerate diagonal involutions x_i -> (-1)^{2 q_i} x_i, q_i in {0, 1/2}, that keep W invariant, modulo the projective identification
   lambda = -1 (q = (w_i/2) mod 1). Keep those that reverse Omega (sum q_i = 1/2 mod 1): O3/O7 type.
2. For each: parity of every polynomial (2,1) direction = sign(monomial) * sign(Omega); h21_- (survives, needs flux) and h21_+ (projected out).
   The 6 twisted-sector moduli: parity not computed (reported open).
3. Mass test inside the orientifold: moduli = polynomial h21_-; flux directions = G_SL-invariant directions that are in H^3_- (same parity
   rule); generic rank of M_ab = sum_c f_c C_abc restricted to h21_- x h21_-.
Teeth: the identity map gives h21_- = 43, h21_+ = 0 and reproduces C380's rank 35; the lambda = -1 element acts trivially on every monomial.
Pass line: PASS if some involution has rank = (polynomial h21_-), i.e. every surviving polynomial modulus massive. Else PARTIAL with numbers.
Not covered: fixed loci / O-plane content / D3 tadpole room (Q_D3) and the twisted sector - reported open.
