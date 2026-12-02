# C378 deviations
- D1 (21:00, before any mirror result was scored): convergence measured RELATIVE, |D W| / (|G| max|dPi|) < 1e-10. At the stretched-cone tip |Pi| ~ 2e6, so the absolute 1e-8 of C375
  sits at machine precision and cannot be reached even by an exact vacuum. (Applies to C375 as well - recorded there.)
- D2 (Danny 20:56, "align them at null, then move them, and as soon as you catch light, trace it"; inward and outward rotating, every layer in succession):
  a direct Newton jump from z* to the integer flux runs 60-200 units away (the vacuum equations have a soft direction, Jacobian condition ~4e4) and leaves the region.
  Replaced by path tracing: each integer flux x is split into its exact null part x0 = x - A^+ A x (a real flux that IS a vacuum at (z*, tau*), residual 1e-17) and the rest;
  the flux is moved x0 -> x in small steps (finest at the start) with the vacuum followed at every step; the fraction of the path held ('light caught') is recorded.
  Layers s (Im z = s * tip) are run in succession both ways - inner->outer and outer->inner - and the fluxes that carried furthest at one layer are carried into the next.
  Candidates are ranked by the predicted displacement (first Newton step / |Im z|) before tracing. Acceptance and windows unchanged.
