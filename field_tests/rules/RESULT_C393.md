# RESULT C393 — explicit flux at P1 (lock PREREG_C393_P1_FLUX). 2 Dec 2026.

| Test | Result | Verdict |
|---|---|---|
| teeth (gate 0) | elliptic cubic rank 2, quintic rank 204: antisymmetric, integral, det 1 | PASS |
| L1 chain teeth | P(1,1,1,1,4)[8] with chain x1^4 x5 + x5^2: rank 300, antisymmetric, integral, det 1 (Varolin phi, 901 s) | PASS: chain Seifert + phi rule validated |
| P1 lattice | rank 88 (untwisted b3), antisymmetric; pairing has denominators (det 1/1296 = 6^-4): untwisted classes glue to the 6 twisted ones | as expected |
| L2 W0 != 0 at P1 | Omega orbit = units of Z_20, Hodge (1,3,3,1), forbidden {1,7,9,17} not an index-2 subgroup; multiplicity-free; twisted states G_SL-nontrivial. Same at P2 (Z_60), P3 (Z_20), P4 (Z_120) | OBSTRUCTED: no rational ISD flux with W0 != 0 at any invertible point of the lead host |
| L3 W0 = 0 vacua at P1 | 74 sigma-odd J-trivial characters in 13 Galois orbits; 2 orbits are induced, both tau in Q(i): 4 + 1 = 5 (2,1) flux directions (monomials y2^3 y5^8, y2^3 y4 y5^6, y2^3 y4^2 y5^4, y2^3 y4^3 y5^2, y2^3 y3^2) | EXIST: Minkowski SUSY, W0 = 0, tau in Q(i) |
| L3b masses (generic values on those 5 directions, upper estimate) | rank 18 of 36 polynomial h21_-; 18 polynomial + 6 twisted massless at quadratic order; no m_3/2 lift since W0 = 0 | 24 flat at quadratic order |
| L4 board | C392 T3 (fixed at m_3/2 if W0 != 0) cannot be met at P1: LVS with W0 ~ 10 cannot sit exactly at the symmetric point | the lead vacuum must sit off P1 (or W0 generated non-perturbatively) |

Sources: 2002.10684 (chain-type Seifert form); hep-th/0506245 (LG-point flux vacua: field degree decides); 2003.01056 (flux vacua and modularity/CM); 2406.03435 (higher-order stabilisation at W0 = 0).
