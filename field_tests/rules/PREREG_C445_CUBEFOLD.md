# PREREG C445 CUBEFOLD - the 9-cell cube: split the failing set, fold each cell, split again where needed, fold back in (written 3 Dec 2026 ~22:30Z CT 15:50, before code or run)
Danny 15:45 CT: at every fold point, arrange it as a 9-number cube, split and divide as needed, fold each part, then fold it back in.
C1 CUBE: failing lights (OUT+EDGE) of a board -> 3 x 3 cells: EPOCH (from wheel_config epoch_T_GeV of the light's unit: HIGH >= 1e9 GeV, MID 1e-3 < E < 1e9, LOW <= 1e-3; missing -> MID)
   x SECTOR (from the unit's input names: DARK if any input starts with dD_, xi_D, LamD, eps_D, kappa_D, dark_, theta2_D, lamHD, knob_etaD, knob_mgD; else VISIBLE if any input is SM data or
   flavour/electroweak (m_t, m_h, alpha_s_in, alphaEM_inv_MZ, tanb_in, fermion_model, sin2w_pred, a23_split, hyperD7_dev, mu_*, knob_eps*, knob_q*, knob_ckm*, knob_pmns*, lepton_circulant); else VACUUM).
C2 SPLIT: a cell with > 6 lights is split again into up to 9 sub-cells, one per unit (units beyond 9 binned in unit order). Depth <= 2.
C3 FOLD each (sub-)cell independently from the lead: C439 single presses + C440 pair presses, candidates only from that cell's lights, alternated to null (max 4 cycles);
   accept a move if the cell's failing count drops and no lead-IN light newly breaks.
C4 FOLD BACK: merge all cell states. An input set to different values by different cells is a CROSS-CELL CONFLICT: try each value, keep the one with the fewest failing lights board-wide.
   Then a joint single + pair press from the merged state to null. Compare with the global C440/C444 result (same or better = the cube adds nothing / adds).
C5 PATTERN: report the cube counts (9 numbers) before and after, the moves per cell, the cross-cell conflicts, and the residue per cell.
TEETH: T1 the cube is an exact partition (each failing light in exactly one cell); T2 merging empty cell states reproduces the board; T3 no cell state breaks a lead-IN light.
Engine: cubefold.py, `python wheel.py cubefold`; added to the end of `foldall full` (after simplifold). Outputs: cloud_runs/C445_cubefold.json, CUBE_FOLD.md. Requirement state only; no derivation.
