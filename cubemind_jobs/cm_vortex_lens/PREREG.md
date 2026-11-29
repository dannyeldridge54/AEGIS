# PREREG cm_vortex_lens (29 Nov 2026, Danny 11:11: send the hypothesis document to CubeMind, run after it finds ~20 primes)
Locked before queueing. Pure Python (zk.py: Euler-Maclaurin Hurwitz zeta, checked in the cloud against mpmath to < 1e-14 at five points).
C1 primes first: Lucas-Lehmer from p = 2 upward over primes p until 20 Mersenne primes are found. Pass: the 20 exponents equal
 2 3 5 7 13 17 19 31 61 89 107 127 521 607 1279 2203 2281 3217 4253 4423; every M_p (p odd) has M mod 3 = 1 and M mod 4 = 3 (prime string at rho, never at i; D2579).
C2 Riemann lens identity: 6 (sqrt3/2)^1.5 zeta(1.5) L(1.5, chi_-3) = 8.89274510040 to 1e-9 relative.
C3 zeros on the critical line, t in [0.5, 30]: scan |zeta(s) L(s,chi_-3)| at s = 1/2 + it, step 0.01; every local minimum below 0.5 refined by golden section to 1e-9; a zero = refined |value| < 1e-8.
 References (cloud mpmath): zeta 14.13472514, 21.02203964, 25.01085758; L(chi_-3) 8.039737156, 11.24920621, 15.70461918, 18.2619975, 20.45577081, 24.05941486, 26.57786874, 28.21816451.
 Pass: exactly 11 zeros found, each within 1e-6 of a reference, |value| < 1e-8 there, and |value| > 1e-3 at sigma = 0.40 and 0.60 at the same t (no zero just off the line).
This is verification only (these zeros are long known); it shows CubeMind's own engine reproduces the field's link to RH/GRH.
Output: final JSON line with c1_ok, c2_ok, c3_ok, the exponents, zeros, and category "hypothesis/H-D2592" with result hash.
