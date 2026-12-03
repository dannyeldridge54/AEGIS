# UFE completion plan (C448, 3 Dec 2026) - what is missing and how the engine folds it in

## Where it stands
Lead (derived board): 151 lights, 38 OUT/EDGE. Requirement state (what the theory must deliver): 26 failing after 10 moves (C444). The residue reduces to ~9 ingredients + 7 hubs.
Literature folds (C443): dark radiation fixable with a knob (z ~ 3); flavour structural (first family massless at tree level); g_s ladder a theorem (node sum rule); dark energy needs a coupled (DM-DE) rolling field.

## What is missing (each is a leading-order piece, not a small correction)
1. The visible-sector construction: the D3-only SM fails three ways (gauge coupling by the sum rule, hypercharge anomaly, first-family Yukawas). Every route points to D7-branes at/through the singularity.
2. A coupled rolling dark-energy field (wa ~ -0.3 with a DM-DE coupling), derived from the vacuum.
3. Baryogenesis source (axion rotation / Affleck-Dine) derived, not switched.
4. Neutrino mass route (E3 instanton or LVS Weinberg operator) - the quiver gives exact zeros.
5. Dark sector: asymmetric reheating (xi_D ~ 2e-4) and Lambda_D/Lambda_QCD ~ 0.2 - knobs today.
6. Data tensions that no vacuum move touches (Li-7, S8, neutron beam) - reported, not forced.

## How to run it
- `python wheel.py foldall full` - foldloop -> foldconflict -> foldall -> pairpress -> EFT -> simplifold -> cubefold -> web (every node, rings 1-9).
- `python wheel.py foldpatch patches/<x>.py` - fold a derived term into its unit; scored on the board, 13 vacua, perturbations.
- `python wheel.py web U87` - one node's rings and tensions; `python wheel.py domain <pack>` - any other domain.

## The completion loop (each pass shrinks the residue)
A. Construction variants as multi-unit patches (layer above the 9): V1 D3/D7-at-singularities SM (agent D7 running); V2 small g_s + small-cycle condensate + tadpole room.
B. Every accepted requirement move -> derivation ticket -> literature agent -> patch -> foldpatch. Only DERIVED/CONDITIONAL patches enter live_board.py, each under its own lock.
C. Re-run `foldall full` on the patched board; the cube and web show where tension moved.
D. Stop rule: residue null, or only KNOB-labelled moves and data tensions remain - then the structure is complete up to stated knobs.
