# PREREG D2635 — RH R4: are ALL zeros of the UFE's knot function E(rho,s) = 6 (sqrt3/2)^s zeta(s) L(s,chi_-3) up to T = 100 on the line? (2026-11-29)
Compass:
 - V1 (on the line): sign changes of Lambda_E(1/2+it) = pi^-s Gamma(s) E(rho, 1/2+it) on t in [1, 100], grid 0.02; any interval whose |value| < 1e-3 x local max is halved down to 1e-4.
 - V2 (everything in the strip): N_zeta(100) from mpmath.nzeros (Gram/Turing-type count), plus N_L(100) from the argument principle on the completed odd-character
   Lambda_L(s) = (3/pi)^((s+1)/2) Gamma((s+1)/2) L(s, chi_-3) around the rectangle -0.5 <= sigma <= 1.5, 1 <= t <= 100 (adaptive steps; phase jumps <= 0.5 rad).
 - V3 (smooth): RH5 v2 at T = 100.
PASS: V1 == V2 (every zero in the strip up to T = 100 lies on the line), and |V3 - V2| <= 2.
This VERIFIES the knot function to T = 100; it is not a proof of anything beyond that height.
