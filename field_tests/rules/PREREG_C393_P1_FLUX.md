# PREREG C393 — explicit flux at P1 (Danny 12:04 "see how close you can get"). Locked 2 Dec 2026 before scoring L1, L3.

Method: exact integral cycle lattice at an invertible LG point. Block lattices from the chain-type Seifert form (Varolin 2002.10684 eq. 1.4,
Thm 1.3, Rem 1.4; phi rotates z1 by +2pi/(a1..an), sec. 1.1), Fermat blocks as the n = 1 case, tensored (Sebastiani-Thom); CY flux classes
= J-invariant integer functionals; pairing (1/|J|) f L^{-T} h. Ranks mod nothing: exact integers (python-flint HNF/LLL).

Disclosure (gate 0, computed before this lock as exploration / method checks):
- teeth: elliptic cubic rank 2, quintic rank 204: both antisymmetric, integral, det 1.
- P1 lattice: rank 88 (= untwisted b3), antisymmetric, pairing NOT integral, det 1/1296 (twisted glue expected).
- CM-type test (lab/cmtype.py): the Omega-orbit Hodge types at P1-P4 are multiplicity-free and NOT induced from an imaginary quadratic field
  (P1: orbit in Z_20 units, forbidden {1,7,9,17}); the twisted (2,1) states at P1 are G_SL-nontrivial (both sign conventions), so they cannot share
  Omega-orbit characters. Argument: F_iso = t H_iso with t in the orbit field; ISD needs sigma_k(t) = tau on the forbidden set, conj(tau) elsewhere,
  so the forbidden set must be a subgroup of index 2 - it is not, so H_iso = 0, F_iso = 0, W0 = 0. Consistent with hep-th/0506245 (degree-4
  mirror-quintic LG point: too little freedom; degree-2 M6: solutions).

Locked tests:
L1 chain teeth: P(1,1,1,1,4)[8], W = x1^4 x5 + x5^2 + x2^8 + x3^8 + x4^8 (no twisted h21): rank 300, antisymmetric, integral, |det| = 1. PASS/FAIL.
L2 verdict on W0 != 0 at P1 (from the gate-0 argument): OBSTRUCTED for every rational flux at every invertible point P1-P4, unless L1 fails
   (then the lattice code is suspect, but the no-go itself is lattice-free and stays, labelled).
L3 W0 = 0 SUSY vacua at P1: for each Galois orbit of sigma-odd (y3 -> -y3), J-trivial characters, Hodge types; a W0 = 0 SUSY flux on an orbit
   needs it free of (3,0)/(0,3) and its (1,2) set to be an index-2 subgroup (induced CM). Report orbits that admit one, their tau field, and how
   many (2,1) directions they span. Reported as is.
L4 board consequence: the C392 T3 CONDITIONAL is resolved: if L2 stands, LVS with W0 != 0 cannot sit exactly at P1. Reported, no scoring.
