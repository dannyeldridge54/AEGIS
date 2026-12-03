# PREREG C440 PAIRPRESS - press harder on the C439 residue: two-input moves, then fold back (written 3 Dec 2026 ~21:45Z, before code or run)
Start: the C439 requirement state (cloud_runs/C439_foldall.json 'state'). Residue = its failing lights.
P1 for each residue light, every pair (j, k) of its unit's numeric non-DATA non-KNOB inputs: node-local grid v*10^e, e in {-3,-2.5,...,3} (13 values incl. current) on both;
   IN points recorded; the pair's move = the IN point with the smallest |ln fj| + |ln fk| (discrete inputs use their integer grid).
P2 press every pair move on the full board under the state; accept greedily (joint failing count drops; no lead-IN light breaks; state-gained lights tradeable), as C439 D1.
P3 fold back: after any acceptance, run the C439 single-move press again from the new state; alternate single / pair rounds until both null (max 6 cycles).
P4 the final residue is the IRREDUCIBLE set under one- and two-input moves; each light tagged with its unit and with the C436-EFT class where the EFT stage lists it.
TEETH: T1 the empty pair press on a state with no residue changes nothing (checked on a single light: a light IN in the state yields no move). T2 planted pair: on the lead,
   the state {seq_power: lead*10, Vol: lead/10} (two inputs shared by U13/U38) - if it breaks a lead-IN light, the pair press from that state must restore it.
Labels: requirement state only; no derivation; the lead board is untouched. Engine: pairpress.py; `python wheel.py foldall` gains the pair rounds (FOLDALL v2).
