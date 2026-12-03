# UFE work queue C430 (3 Dec 2026, 13:05) — everyone busy, refilled as each lane lands

Rule for every lane: lock first (PREREG + sha256), drop-in function returned, I wire it onto the board, rerun TIERS + goldens + press, record, ship to PC. Each lane is refilled from the backlog below the moment it lands.

## Running now (9 agent lanes + me)
| # | lane | light(s) it targets | agent workdir |
|---|---|---|---|
| A1 | dark pion fate: anomaly decays, cannibal relic, portals | U83:pi0_BBN, U83:relic | agentP |
| A2 | neutrino scale for SM at dP3 (Weinberg / instanton M_R / Dirac) | U40:nu_osc_scale | agentN |
| A3 | inflaton -> hypercharge coupling, helical IGMF | U61:IGMF | agentB |
| A4 | Li7 from late decays (dark pion window?) | U44:Li7H | agentL |
| A5 | S8 from the coupled dark energy | U48:lensing_S8_DES | agentS |
| A6 | Higgs VEV direction from the dP3 quiver | U42 x6 flavour | agentH |
| A7 | leptogenesis rail -> derived? (instanton M1, non-thermal eta_B) | U36 x2 | agentLG |
| A8 | dark energy field from the LVS moduli (fibre / axion) | U58, U59, U62, U63 x2 | agentDE |
| R  | referee audit of today's commits | all | referee |
| me | U57 mirror unit vs U83 partial copy (supersede lock); generic drop-in adapter; engine speed plan items; landscape refresh after each wire | | |

## Backlog (next to launch, in order)
1. Dark cores alternative (light mediator / dark-atom branch with neutral DM) — after A1.
2. Hypercharge loop: fix R (C^KK, C^W) from the dP3/fibre geometry (Berg-Haack-Kors normalisation) — U53, U56.
3. LVS barrier U39 with the VOLSTAB coupling: derive beta (X metric) from the inflaton sector — U39.
4. Moduli dark radiation without the sfermion rail — U60, U48:extra_radiation.
5. CT running done properly (two-loop, threshold at m_3/2) + same for s/b, mu/tau.
6. Vacuum: 0.2b flat direction to 6th order; twisted-moduli count vs h21 = 49 (plan A1/A2).
7. Kahler-side r from t_E (FI term) — ties flavour r to geometry.
8. Dark BBN (dark nuclei, n/p never relaxes) — U83 follow-up.
9. Kinetic-mixing millicharge bounds (massless U(1) branch).
10. Lens track L1/L4 regressions refreshed; vortex funnel on the new landscape.
11. Registry: decide omega_b / NuFIT 6.1 switch (Danny's call) — prepared as alt entries.

## Fold-in ladder (3 Dec, C436-C441) - engine modes run in order
1. `nodedials` (C436) - each failing node's own inputs -> requirement values. DONE.
2. `foldloop` (C437) - fold / lens / fit / derive ticket / perturb / fold back per light. DONE (24 structural, 7 switch, 5 conflict, 1 upstream, 1 fix).
3. `foldconflict` (C438) - every conflict compiled with its broken set. DONE (3 partial, 2 proven).
4. `foldall` (C439) - requirement state by single-move presses to null. DONE (38 -> 32 with 5 moves).
5. `pairpress` (C440) - two-input presses alternated with single presses to null. RUNNING.
6. `eft` epoch fill (C441) - process scales for U82-U87 so the EFT stage can quantify them. NEXT.
7. Simplification pass over the irreducible residue (group by missing ingredient). AFTER 5-6.
