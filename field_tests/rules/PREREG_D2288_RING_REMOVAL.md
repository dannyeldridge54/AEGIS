# PREREG D2288 — Remove a ring: where the special points go under Gamma0(N) (IF-UFE loop, direction A; locked 28 Nov 2026)
**Function.** F_N(tau) = E(tau,s) + E(N tau,s), s = 2, N = 2, 3, 4. It is invariant under Gamma0(N) (not the full group) and under the Fricke flip
tau -> -1/(N tau).
**Predictions from symmetry (before computing).**
- P1: tau = i and tau = rho are in general NO LONGER critical points (|grad| y / F > 1e-3) — the old points dissolve.
- P2: the Fricke point i/sqrt(N) IS a critical point for every N (grad < 1e-6).
- P3: the reduced group's own fixed points are critical: N = 2: (1+i)/2 (order 2); N = 3: 1/2 + i/(2 sqrt 3) (order 3, Hessian isotropic there).
  N = 4 has no such point.
- Measured, not predicted: the location and type (min/saddle) of every critical point found by a grid + local search in x in [0, 0.5], y in [0.25, 1.6].
**Method.** tools/serapis_calc/shapes.E (scipy), central finite differences h = 1e-4, scipy.optimize on |grad|^2 from a 13 x 28 grid of starts,
deduplicate to 1e-3. Run once. Output field_tests/results/d2288_ring_removal.json.
**Pass.** P1, P2, P3 hold for N = 2, 3 (P1, P2 for N = 4).
