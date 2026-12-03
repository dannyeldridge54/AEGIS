# PREREG C439 FOLDALL - grab, press, fix, fold back until null; the requirement state (written 3 Dec 2026 ~21:30Z, before code or run)
Danny 15:21 CT: keep grabbing, pressing, fixing with the same method; fold it all in; whatever is not, fold in and upgrade the engine; full thing done.
Idea: the lead stays the DERIVED board. FOLDALL builds a separate REQUIREMENT STATE: the smallest set of moves (each a number or a switch the theory would have to deliver)
that turns the most failing lights IN without breaking any. It never replaces the lead; every move is a requirement, never a derivation.
R1 GRAB: spin the board under the current state (overrides on dials or on producer outputs). Failing set F = OUT+EDGE among the lead's 151 lights.
R2 FOLD: for each f in F, node-local windows of its unit's inputs under the state (C437 window method). Candidate moves: continuous -> the window point nearest the current value
   (bounded edge x1.1 inward for one-sided windows, else the IN point nearest in log); discrete -> the switch value. Roles from the field ledger: DATA (registry/constant/target) excluded;
   GEOMETRY moves allowed but tagged (= construction change); everything else DIAL. Knob dials (knob_*) excluded (knobs are never fixes).
R3 PRESS: each candidate move alone on the full board -> net (OUT+EDGE change), fixed, broke. Accept greedily: sort by (net, number broken, |ln factor|); add a move only if the joint
   state improves the failing count and breaks nothing that was IN in the current state. Re-spin after each acceptance.
R4 FOLD BACK: next round from the new state (max 8 rounds); stop at null (a round accepts nothing).
R5 LENS: every accepted continuous move gets the C437 proposer (top 3 forms, p_LE carried). Not evidence.
R6 RESIDUE: failing lights at the end = the irreducible set under single-move presses; each gets its C437 class at the final state and the C436-EFT verdict where available.
TEETH (before results are read): T1 identity: empty state reproduces the lead board exactly. T2 planted: state {seq_power: lead/(2 pi)} (breaks U12h:higgs_tanb) - FOLDALL from that
   state must return U12h to IN. T3 knob guard: no accepted move is a knob_* dial or a DATA input.
Outputs: cloud_runs/C439_foldall.json, FOLD_ALL.md; engine: foldall.py, `python wheel.py foldall` (runs foldloop -> foldconflict -> foldall in sequence with `wheel.py foldall full`).
