# C378 deviations
- D1 (21:00, before any mirror result was scored): convergence measured RELATIVE, |D W| / (|G| max|dPi|) < 1e-10. At the stretched-cone tip |Pi| ~ 2e6, so the absolute 1e-8 of C375
  sits at machine precision and cannot be reached even by an exact vacuum. (Applies to C375 as well - recorded there.)
- D2 (Danny 20:56, "align them at null, then move them, and as soon as you catch light, trace it"; inward and outward rotating, every layer in succession):
  a direct Newton jump from z* to the integer flux runs 60-200 units away (the vacuum equations have a soft direction, Jacobian condition ~4e4) and leaves the region.
  Replaced by path tracing: each integer flux x is split into its exact null part x0 = x - A^+ A x (a real flux that IS a vacuum at (z*, tau*), residual 1e-17) and the rest;
  the flux is moved x0 -> x in small steps (finest at the start) with the vacuum followed at every step; the fraction of the path held ('light caught') is recorded.
  Layers s (Im z = s * tip) are run in succession both ways - inner->outer and outer->inner - and the fluxes that carried furthest at one layer are carried into the next.
  Candidates are ranked by the predicted displacement (first Newton step / |Im z|) before tracing. Acceptance and windows unchanged.
- D3 (Danny 21:05-21:06 "set it up properly ... catchers and every upgrade"): the lattice length is the HODGE norm plus mu x the IASD gap. Facts used (teeth): the Hodge form P built
  from (Pi, D_a Pi, conj) is positive definite (mirror: eigenvalues 1e-8 ... 1e8), symplectic, and on every known quintic vacuum Q = x.Gm.x = 2N exactly (12/12); on the mirror an
  exact null flux gives Q/N = 2.000000 at every layer. A flux is a vacuum at (z, tau) iff it is ISD there iff its IASD gap Q - 2N = 0 (a PSD form of rank 88). So the shortest
  lattice vectors are small-tadpole and as close to ISD as integers allow - no row scaling to tune. First look (s = 1, mu = 1e3): 76 basis vectors with N in 1..88, best gap 5e-5 of Q.
  (mu = 1e5 made LLL stall on big integers: mu capped at 1e4.)
- D4 (catcher at folds): the t-stepped trace held the best Hodge candidate to t = 0.61 and lost every path before t = 1, the signature of folds (the path turns back in t).
  Added pseudo-arclength continuation in y = (z/sigma, t): tangent from the null vector of [dg/dz | dg/dt], predictor along it, bordered-Newton corrector, adaptive arclength step;
  goes round folds (counted per path); every lost path carries its reason (left the instanton region / residual would not hold / turned back / loop limit).
- D5 (Danny 21:16): a sieve before tracing - sign-pair dedupe; hard: g_s in (0,1), metric > 0, integer opposite-turn twin; ranked: IASD gap, predicted move, one-step landing inside
  the cone with instantons < 10%, closeness of the predicted W0, g_s to the board. Survivors counted per check per layer.
- D6 (Danny 21:16): every candidate's predicted (W0, g_s) is read on the FULL board (all scored observables and laws; teeth: 134 IN / 2 EDGE / 0 OUT at the record) before tracing;
  ranked by broken lights. The twin has the same W0, g_s (C376), so the same reading. Accepted vacua are read on the board at their true values.
  Smoke test (theta 0, s = 1): lattice 60 -> sieve 28 -> board min 18 OUT (predicted values off-window) -> 12 traced, best held t = 0.028, 0 reached; 1109 'folds' = tangent flipping in
  a >1-dimensional kernel (flat directions), not folds -> fixed: the tangent keeps its heading inside the kernel.
- D7 (Danny 21:22): the derived values anchor the target - tau* from g_s = 0.121 and W0 = 10 imposed in the lattice as a closest-vector problem (Kannan embedding, weights 1/1e2/1e4);
  the underived phase of W is turned both ways (0, +-90, 180 deg), as the axion phases are. First look (s = 1): tadpole 86, W0 at the target 10.04, IASD gap 1.1e-3.
