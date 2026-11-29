# PREREG D2580 — a Mersenne-prime engine: find them from scratch, give each its prime string on the rho lattice, index them (Danny 10:24)
Locked 29 Nov 2026 before computing.
Engine (three layers + a string layer):
 L1 sieve: all prime exponents p up to P_max (a Mersenne prime needs p prime).
 L2 trial factoring: any factor of 2^p - 1 has the form q = 2kp + 1 with q = +-1 (mod 8); test q up to 2^32 (or 2^p, whichever is smaller) — a factor found means composite.
 L3 Lucas-Lehmer (the exact test, as GIMPS uses): s0 = 4, s <- s^2 - 2 mod M_p, p - 2 times; M_p prime iff s = 0 (p = 2 handled directly).
 L4 string: for each Mersenne prime M (p odd, M = 1 mod 3) find (m, n) with m^2 + mn + n^2 = M (Cornacchia on x^2 + 3y^2 = 4M with sqrt(-3) mod M), verify exactly; hash =
   sha256("rho|m|n")[:12]; also check M is NOT m^2 + n^2 (M = 3 mod 4).
Run: increasing p, two worker processes, until a 90-minute wall clock (P_max reached = report).
Pass rule: the exponents found equal the known list (OEIS A000043, from memory: 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213,
19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091, ...) for every p up to the largest p fully tested — no missing, no extra; and every L4 string verifies.
Output: geometry/mersenne_index_v1.json (p, digits, the rho string (m, n), hash, LL time).
