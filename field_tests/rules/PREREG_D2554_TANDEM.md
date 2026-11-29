# PREREG D2554 — UFE and geometry sequencing run in tandem: aligning symmetries and numbers, with primes and Mersenne numbers
Locked 29 Nov 2026 before computing. Danny 08:53: "run the UFE and the geometry sequencing in tandem to get aligning symmetries and numbers ... keep a checklist for geometry sequencing and
prime numbers, not just with themselves, but the Messiaen [read: Mersenne, 2^p - 1, as in GIMPS_STRUCTURE / D1999 / D2004] sequence."
## Checklist
G1 (geometry) Hodge counter fixed: points on a stratum (x_p, x_q) = degree in t of W|_I after removing monomial factors x_p^a x_q^b, n = deg(h) g/(w_p w_q); vertices counted separately.
   Only for shapes whose singular points are all isolated (no zero transverse weight, no singular curves). Validation first (stop if fail): P(1,1,1,6,9)[18] -> (2, 272); P(1,1,1,1,4)[8] -> (1, 149).
G2 (geometry) per shape in the library (all 773): d, chi, the orders g of its singular points (D2552 scan), and (h11, h21) where G1 applies. Rank the chi-window shapes by h11 (fewest moduli first).
U1 (UFE side, fixed list, written now): the UFE's symmetry orders and integers = {2 (knot i, Z2), 3 (knot rho, Z3), 3 families, 9 = g^2 flux, 4 (hidden U(4)), 3/2 (source power -> 3)}.
P1 (primes / Mersenne), each a yes/no per shape:
   S1 d is prime;  S2 d is a Mersenne number (3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047);  S3 some point order g is a Mersenne prime (3, 7, 31, 127);
   S4 the shape has a Z3 point (UFE rho alignment);  S5 the shape has a Z2 point (UFE i alignment);  S6 h11 - h21 (= chi/2) is a Mersenne number (sign kept positive only).
T (tandem test): for each S, compare the 14 chi-window shapes (+4..+14, the UFE's tilt window) with all 773: one-sided hypergeometric p-value for an EXCESS in the window.
   With 6 statistics, ALIGN only if p < 0.01/6 = 0.0017 (Bonferroni); HINT if p < 0.05; else NULL. No new statistics after seeing data; S6 only where h11 is known (reported, not
   in the Bonferroni count if fewer than 5 window shapes have h11).
