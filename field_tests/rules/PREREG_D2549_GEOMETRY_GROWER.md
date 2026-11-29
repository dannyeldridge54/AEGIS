# PREREG D2549 — growing Calabi-Yau shapes in the engine (no download): invertible (Berglund-Huebsch) Landau-Ginzburg models, layer 1 filter chi = +4..+14
Locked 29 Nov 2026 before computing. Danny 08:31: "put these in the engine and get stabilizing geometries".
Construction: W = sum of 5 monomials, exponent matrix A (5x5) built from atomic blocks — Fermat x^a, chain (x1^a1 x2 + x2^a2 x3 + ... + xk^ak), loop (x1^a1 x2 + ... + xk^ak x1);
exponents 2..E with E = 9 (cap, reported). Charges q = A^{-1} (1,...,1); CY condition sum q_i = 1; all 0 < q_i < 1/2 not required. d = lcm of denominators, w_i = q_i d.
Euler number by Vafa's formula for the LG orbifold by Z_d: chi = (1/d) sum_{l,r=0}^{d-1} prod_{i: l q_i, r q_i in Z} (1 - 1/q_i)  [from memory, flagged].
Validation BEFORE filtering (lock rule): the quintic x^5 (x5) must give chi = -200; the sextic in P(1,1,1,1,2) must give -204; P(1,1,2,2,2) degree 8 must give -168. If any fails,
the run stops (no filtering).
Mirror: the Berglund-Huebsch transpose A^T gives the mirror; check chi(A^T) = -chi(A) on every model (report the fraction that passes).
Layer 1 output: distinct (weights, d, chi) with chi in {4,...,14}, and their mirrors (chi in {-14..-4}). Verdict: FOUND (count) or NONE.
