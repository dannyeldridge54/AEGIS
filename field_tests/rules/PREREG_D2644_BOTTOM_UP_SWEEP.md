# PREREG D2644 — bottom-up sweep: every integer cached and indexed with markers; crunch for a rolling pattern (Danny 20:43)
## Part 1: index (geometry/pattern_index.sqlite)
Every n <= 1e6, with markers:
 - number: prime, rho_split (prime = 1 mod 3), i_split (prime = 1 mod 4), both, inert_both, mersenne_exp (known 52), mersenne_num (2^k - 1), mersenne_prime;
 - vortex: digital root (Rodin), n mod 9;
 - shape-ring links (from the 773 shapes): # shapes with n as a singular-point order / a charge denominator / |chi| / h11 / h21 / degree;
 - zeros: # zeta zeros with floor(t) = n (2000 cached, t <= 2515); # zeros of the knot functions E(rho,s), E(i,s) (to t = 30).
Indexed columns for fast queries. Summary JSON.
## Part 2: the rolling pattern (the rho/i prime race), primes up to 1e8
Races:
 - R_rho = pi(x;3,2) - pi(x;3,1) (inert minus split at rho);
 - R_i = pi(x;4,3) - pi(x;4,1) (inert minus split at i).
Normalised E(x) = R ln x/sqrt x, sampled on 2^15 points uniform in ln x over [1e3, 1e8].
Measured:
 - share of x where the inert side leads;
 - the sign changes (R_i must first change sign at x = 26861, a check);
 - Rubinstein-Sarnak densities (mod 4: 0.9959; mod 3: 0.9990), compared.
Spectral test (prediction, written now):
 - the oscillation of E(x) in ln x carries lines at the ordinates gamma of the zeros of L(s,chi_-4) (race at i) and L(s,chi_-3) (race at rho);
 - these are exactly the L-functions inside the UFE knot functions E(i,s) = 4 zeta L(chi_-4), E(rho,s) = 6 (sqrt3/2)^s zeta L(chi_-3).
 - Compass:
   V1 = the periodogram peaks of E(x) - mean (Hann window) located within one resolution bin (2pi/ln(1e8/1e3)) of the first 4 L-zeros;
   V2 = a least-squares fit of cos/sin at the first 6 L-zero ordinates (amplitude vs the explicit-formula 2/|rho|);
   V3 = null: the same fit at 6 random ordinates in [5, 30] (200 draws) -> the chance rate of comparable R^2.
 - PASS: V1 finds >= 3 of the first 4 zeros for BOTH races, AND V2's R^2 beats >= 99% of V3's null draws for both races.
 Cross-check: the zeta zeros (14.13, 21.02, 25.01) must NOT appear in the races (they cancel in the difference).
