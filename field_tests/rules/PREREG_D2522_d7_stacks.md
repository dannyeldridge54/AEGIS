# PREREG D2522 — V3, first concrete stack search: do supersymmetric magnetised D7 stacks exist with 3 families, v5's flux 9, the hidden SU(4) switch and an allowed tadpole budget? (locked before running)
Setting: T6/(Z2xZ2), O3/O7 (hep-th/0406092): all stacks are D7_3 (wrap T1 x T2). Per stack: N (U(N)), wrapping (m^1, m^2) and flux (f^1, f^2), integers, |m| <= 2, |f| <= 9.
Rules used (source / status):
 SUSY (eq. 2.17, wrapping-normalised): (f^1/m^1)/t1 = -(f^2/m^2)/t2, one common Kahler ratio t = t2/t1 > 0 for ALL stacks (rational, from the search). Unfluxed stacks (f = 0) are SUSY at any t.
 D7_3 tadpole (eq. 2.14 with mirrors): sum_a N_a m^1 m^2 = -16, the remainder filled by unfluxed filler D7s with m^1 m^2 = -1 (allowed if the remainder is a NON-POSITIVE... i.e. sum over chosen stacks >= -16).
 D3 budget (eq. 2.28): N_flux + N_D3 = 32 - 2 sum_a N_a f^1 f^2 (>= 0 required; f^1 f^2 < 0 for SUSY fluxed stacks makes this LARGER).
 Chirality [FROM MEMORY, standard magnetised-brane index, flagged]: I_ab = prod_{j=1,2} (f_a^j m_b^j - f_b^j m_a^j).
 S-coefficient of f: -f^1 f^2 (eq. 3.34: f = |m m|(T - f f S)).
Required: visible a = U(3), b = U(2) with I_ab = 3 (three quark doublets); a's S-coefficient = 9 (v5's "9 S"); hidden h = U(4) with S-coefficient 1 (a kappa = pi); all SUSY at one t; tadpole and D3 budget allowed.
Report: the number of solutions, the smallest D3 budget, and one example. Verdict: EXISTS if >= 1 solution, NONE otherwise.
Disclosed expectation: EXISTS (fluxes like (3,-3) at t = 1 give S-coefficient 9; the hidden (1,-1) at t = 1).
Caveats in advance: hypercharge, K-theory, Wilson lines, the Z2xZ2 fixed-point structure and the full chiral spectrum (exotics) are NOT checked — a necessary-condition search only.
One run. Script tools/seed/d7_stacks_d2522.py.
