# RESULT C378 — flux vacua built backwards (lattice construction + traced continuation)
Locked: PREREG_C378_FLUX_BY_CONSTRUCTION.md (sha 9dc6a112...), deviations D1-D23 (each recorded before the results it touched were scored).
Run: census 2026-12-02 00:12-02:27 CT (8107 s, both cores) - round 0: 4 axion angles x 3 tip layers (s = 0.7, 1, 1.5) + 12 conifold-aimed targets; rounds 1-2: 8 + 8 swarm
targets re-aimed at the best goal points the paths had passed through (best pool score 0.030: g_s and W0 within ~3% of 0.121 and 10 on REAL-flux points).
Everything on: Hodge + IASD lattice anchored at the derived g_s = 0.121 and W0 = 10, drift ranking, board-tied sieve, arclength tracer with exact Jacobian, Gmin, fold/conifold/leap
catchers, flop-wall continuation (exact polylogs both sides), runaway floor, re-lensing at stops, endgame from t >= 0.5, classification, re-check of any hit.

## VERDICT: MISS (no controlled vacuum; none in both windows)
- Endpoints reached at the integer flux (tadpole 76-85, all <= 88): 69. Controlled: 0. In windows: 0.
- Phases: 68 'far phase / runaway' (|cone| 1e1 ... 1e9 past the walls; g_s 1e-7 ... 0.04; W0 15 ... 1e4), 1 'neighbour phase' (cone -3) but unphysical (e^-K < 0, g_s 1e-6).
- Closest five (all endgame): N = 85, g_s 0.031-0.039, W0 15.4-17.3, cone -36 ... -43, AT a conifold-type point (one GV = 1 line at x = 1).
- Pinch arm (D22-D23): a clean GKP throat (throat tadpole MK = 16/22/54) plus the derived g_s, W0 needs a total tadpole 1.9e4-9.6e4 on line 0; lines 1-2 the throat point lies where the
  Hodge form is not positive. MISS.

## What the census establishes (numerical evidence, not proof)
1. Near-ISD integer fluxes at the derived (g_s, W0) exist in abundance at every target (IASD gap 1e-3 ... 5e-3 of the Hodge norm, tadpole <= 88): the board's numbers are reachable as
   REAL-flux vacua inside the cone (the paths pass through g_s 0.07-0.12, W0 10.6-12.5).
2. Forcing the flux to be INTEGER moves the vacuum out along near-flat directions (singular values 1e-5 ... 1e-7 of the largest; predicted moves 50 ... 1e4 x |Im z|), through the flop
   walls, to the edge of moduli space or onto a conifold point - with tadpole <= 88 the integer lattice is too coarse to hold a vacuum at the large-volume point the board needs.
   Consistent with the tadpole problem (Bena, Blaback, Grana, Luest 2020: stabilising many moduli at large complex structure needs flux charge growing with the moduli number).
3. Where the integer vacua DO settle near the board, it is beside a conifold (the GKP structure) - but a clean throat that also hits the derived W0 costs far more than 88.

## Honest scope
- Mirror data: 43 toric moduli of 49, 46 degree-one GV lines (higher-degree and non-toric corrections absent); past a flop wall only these lines are continued.
- Search is a census of constructed candidates (~10 traced per target, 40 targets), not an exhaustive enumeration of the flux lattice; a PASS elsewhere is not excluded.
- Labels: derived (g_s, W0 anchors), numerical evidence (all of the above), wall (integer + tadpole 88 + derived values at large volume).
