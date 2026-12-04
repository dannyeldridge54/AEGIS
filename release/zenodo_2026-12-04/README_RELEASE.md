# AEGIS UFE engine - release 2026.12.04
Author: Danny Lee Eldridge (independent researcher, Oklahoma City). License: AEGIS Community License 1.0 (LICENSE).
Contents: engine/ (the Potter's Wheel and every module it runs: wheel.py, live_board.py, field.py, the node engine node_station.py / centre_solver.py /
fold_in.py / eft_stage.py, ledger_u90.py, prize_fold.py, ns_pc.py, the sieve package, data_registry.json with 184 measurements and sources, wheel_config.json)
and records/ (every PREREG lock with its .sha256, every DEVIATIONS and RESULT file).
Run: `python wheel.py status` (positive control), `python wheel.py nodes` (stations -> centre -> fold-in -> EFT -> prize quick), `python wheel.py prize`.
State at release: 184 lights, 141 IN / 16 EDGE / 27 OUT. Honest labels throughout: derived / postulated / knob / spec / lens; numerical evidence is not proof.
