# RESULT C379 — three routes past the C378 wall (2026-12-02)
Locked: PREREG_C379_THREE_ROUTES.md (sha feddb37f...), deviations D1-D6.

## ARM B — more tadpole room: MISS (tadpole room is not the binding constraint)
Bands traced only on the candidates each band newly allows (D4), 4 targets each:
- 89-300: behaves like <= 88 - paths hold 0.93-0.98, endpoints run away; 0 controlled.
- 301-1000: no anchored candidates exist (the anchored lattice's tadpoles cluster at <= 85 and ~1100-1900).
- 1001-3000: paths lost at t = 0.003-0.39; 0 reached.

## ARM C — small-W0 route (perturbatively flat vacua): MISS
- p = smallest integer point strictly inside the Kahler cone (D2). On the slice kappa(p,p,M) = 0, small-tadpole M exist (30, 32, 52, ...),
  but N_ab = kappa_abc M^c has rank 5-10 there. Full rank 43 (all moduli fixed) needed tadpole ~713 at best (400 greedy constructions;
  rank 10 @ 62, 20 @ 132, 30 @ 248, 40 @ 606). Upper-bound estimate, not a proof of the minimum.
- Board at small W0 (g_s 0.121): W0 = 1 -> 17 OUT, W0 = 0.01 -> 14 OUT (stability, soft masses, quark masses); the board needs W0 ~ 10.
- Teeth: flatness of the DKMM flux map 2e-16 (after the D3 check fix); racetrack exact.

## PROBE (D5) — anchors off: no controlled vacuum at g_s 0.05, 0.121, 0.25, 0.5 (2 targets each; best hold 0.04). The anchored search at the
derived (g_s, W0) was the best-behaved region found.

## ARM A — fuller mirror data: NOT SCORED (moved to the PC, D6).

## Reading (numerical evidence, not proof)
Within the 43-modulus large-complex-structure model with degree-one instantons, the obstruction is the tadpole problem, not tadpole room,
W0 choice, or the search. Literature agrees at h21 ~ 50 (2207.13721: min N_flux ~1400). Next: R2_FLUX_PLAN.md routes (interior symmetric
point of this host first), carried by the PC session (bridge C014).
