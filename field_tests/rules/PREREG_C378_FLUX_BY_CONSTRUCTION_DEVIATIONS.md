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
- D8 (Danny 21:25): aim -> catch -> re-aim (each path's last held point becomes the next target). Hold-gate scale fixed to the whole flux (|X - X0| made it 1e3-1e6x too strict).
- D9 (21:30, watching the paths): every path was driven into the Kahler-cone wall (cone 1 -> 0.07, instantons 0.2% -> 50%, one real fold at t ~ 0.066). Drift (initial direction
  extrapolated to t = 1) measured for every candidate: at s = 0.6, 0.8, 1, 2, 4, 8 and theta = 0, 0.25, 0.5, every candidate (80-120 per point) heads OUT of the cone, by 50-10^4 x |Im z|,
  growing with depth; deeper targets also lose the W0 = 10 anchor (s >= 4). Raising the tadpole cap to 10^4 (diagnostic only) does not change it.
- D10 (21:42): lattice in the predicted-move metric (move = -J_ext^-1 A x, near-flat direction capped at 1e3; eigenvalue floor for LLL). Linearised moves 0.07-0.2 but the drift of the
  same fluxes is still 136-387 x |Im z| out: the flat directions depend on the flux itself, so one reference linearisation does not hold the path.
- D11 (21:50): the paths' stall at residual ~1e-8 near the wall was the 30-term truncation of the instanton series (0.5^30), not physics. New polylog_c: exact Li_s(e^mu), s = 0..3,
  on both sides of a flop wall (series / mu-expansion / inversion; teeth vs mpmath 2e-14 on both sides; continuous across), MMIC = MMI continued through flop walls (equal to MMI inside the
  cone to 1e-19). Vacua found past a wall are in a flopped phase: the 46 lines are continued exactly, but curves that appear only in that phase are not in the data - labelled, not accepted
  as controlled. Paths at theta = 0 cross walls exactly at x = 1 (singular), so crossing runs use theta != 0.
  First crossing run: paths cross cleanly (residual 1e-19 past the wall), held t up to 0.29 (was 0.12); stopped by exp overflow deep past the wall (fixed) and, at theta = 0.5, by a line
  approaching x = 1 (a singular point of the mirror).
- D12 (Danny 22:23-22:50, speed): exact Jacobian of D_a W (tau eliminated) from F_abc = -kappa_abc - sum n_q Li0 q q q (teeth vs central differences: 1.5e-10 quintic, 3.4e-8 mirror
  inside and past a wall); full-Newton corrector; conifold-aware difference step; resume from saved paths. Paths reach the same stopping points ~5x faster (to 3 decimals) - those
  points are geometry: e^-K > 0, g_s 0.07-0.12, W0 10.6-12.5 along the paths; two near-zero singular values (branch points), not conifold points.
- D13 (leap catcher + endgame): at a branch point the tracer leaps (+-tangent, second kernel direction); stuck paths revived (0.015 -> 0.80, 0.246 -> 0.57). Endgame ladder
  (damped exact Newton at t -> 1) brings paths to the integer flux. FIRST COMPLETED PATHS: every one ends at a runaway far past the walls (cone -1e5 ... -3e9, g_s 1e-7 ... 4e-5,
  W0 2e2 ... 6e3) - a boundary of moduli space, not a controlled vacuum. Classified 'far phase / runaway', not accepted. Full v2 sweep (4 angles x both directions x 4 layers) launched
  with this classification; verdict rules unchanged.
- D14-D21 (Danny 23:27-23:43; all locked BEFORE the census below is scored): swarm (paths score themselves vs the goal g_s = 0.121, W0 = 10, cone >= 0.5, control < 0.1 and share one
  pool; rounds re-aim at the best diverse pool points, each with its own g_s); re-lensing (a stopped path at t >= 0.25 gets a fresh anchored lattice at its own point and swaps
  endpoint, depth <= 2); endgame only from t >= 0.5 (earlier jumps gave unphysical endpoints: e^-K < 0); leap cap 8; geared chain (centre + 4 outward rings, gear 1/(1 + k/2),
  slip clutch 0.3 |Im z|) - tested: rings stay in unison at g_s 0.12, W0 8.7-11.2 but the clutched centre stalls at t = 0.06 (kept as a tool, not in the census); sphere decoding
  (BKZ-20 + enumeration): exact closest points have tadpole ~1200 (gap 8e-5) - none within 88, LLL stays the picker; detoured homotopy: FAILED teeth (planted path lost at
  t = 0.01; real paths did worse) - off (non-holomorphic system, the gamma-trick guarantee does not apply); Gmin stepping (1e-8, stepped down per correction): passes teeth, on;
  conifold-aimed targets (slide Im z beside the most-hit faces, distance 0.5); folding of symmetric duplicates; independent re-check of any controlled hit (original
  finite-difference solver from a perturbed start must return to the same vacuum; twin integer). Census: 4 angles x 3 tip layers + 12 conifold targets, then up to 2 swarm rounds.
  Verdict rule unchanged: PASS needs a controlled, re-checked vacuum in both windows.
- D22 (06:31 check-in; recorded before any pinch result is scored): census round 0 so far (9/24 targets): 22 endpoints, all 'far phase / runaway'; the four closest to the goal sit
  AT a conifold-type point (one line at x_q = 1: control 1.0), g_s 0.031-0.039, W0 15.4-17.3, cone -36 ... -43. A GV = 1 line shrinking is a conifold, so the integer vacua want a
  throat. PINCH (GKP) added as a separate search arm: throat flux M on the line's shrinking cycle (X-slots, M q_a) and -K on its dual (F-slots), (M, K) = (11, 2) and (18, 3) from C376;
  target beside the conifold (q.Re z = 0, 2 pi q.Im z = exp(-2 pi K/(g_s M))); the rest of the flux by offset CVP to the derived W0 = 10 at g_s = 0.121; traced with every catcher.
  classify_pinch treats the pinched line exactly (it is the throat) and takes control over the OTHER lines. A pinch hit counts for the verdict only if controlled_pinch, in both
  windows, and re-checked (same rule as D21). First look: candidates N = 73 (throat included), W0 at target 10.05, IASD gap 5e-3; direct Newton runs away (as unpinched) - tracing.
- D23 (07:00, pinch arm measured): (a) the throat flux first used q on both cycles - A.B = q.q (= 5 for line 0), throat tadpole 5MK = 110 > 88. Fixed: A = X-slots along q, B = ONE
  basis cycle e^b with q_b = +-1 (all 46 lines have a unit entry): throat tadpole exactly MK (16, 22, 54). (b) Without a constraint, the anchored remaining flux overpowers the
  throat (traced paths: the pinched line moved from 2 pi q.Im z = 8e-5 to q.Im z ~ 3.5; all 6 stopped at t ~ 0.35). (c) With the remaining flux kept off the throat's cycles
  (no pairing with the A-period, nothing on B), reaching the derived W0 = 10 near-ISD at g_s = 0.121 needs a total tadpole of 1.9e4 (MK = 16), 3.6e4 (22), 9.6e4 (54) on line 0;
  lines 1-2: the pinch target lands where the Hodge form is not positive (outside the physical region). So: a clean GKP throat + the derived (g_s, W0) does not fit under N <= 88
  in this construction. Pinch arm: MISS (recorded; the census verdict stands on its own rules).
