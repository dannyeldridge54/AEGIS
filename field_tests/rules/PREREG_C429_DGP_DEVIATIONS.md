# PREREG C429 DGP - deviations (written 3 Dec 2026 16:37Z, before the rerun)
D1 (coding error, found after run 1): the lead master carries dark_mismatch = 1.0, and field.wire derives vD_ratio from it and then OVERWRITES dD_e, dD_a, dD_p
(field.py C153/C151 block). So every run-1 spin used the same soft-scale dark point; only xi_D varied (r <-> 1/r difference 0.0, identical OUT sets everywhere).
Run 1 is void. Fix: each press spin also passes dark_mismatch = None and vD_ratio = None so the locked dD_e, dD_a, dD_p, dD_h are the ones the board reads.
Control added before scoring: the dark lights must differ between r = 1e-3 and r = 1e3 for the mirror content (SU(3), n_f 6); if not, the run is void again.
Nothing else in the lock changes.
D2 (infrastructure, 3 Dec 16:45Z, before rerun 3; rerun 2 hung at 1500/1599 with no result printed): a fork worker deadlocked in the board-memory sqlite
(wheel_memory._ensure_v6). Each worker now gets its own board-memory file (LB_TRACK per pid), spins are checkpointed to dgp_spins.jsonl, and a spin that
hangs 300 s stops the pool (a rerun resumes). Scoring unchanged.
D3 (coding error, 3 Dec 16:55Z, before rerun 4; rerun 3 was voided by the control added in D1): dD_e, dD_a, dD_p, dD_h are 'string'-role dials, so
master values never reach the board; only the vD_ratio block sets them. Fix: each spin passes vD_ratio = r (dD_e, dD_a, dD_h from the mirror block, as
locked) and a new optional master key dD_p_set (field.py, applied right after that block; absent = no change) carrying the content's dD_p.
Checked before the rerun: r 1e-3 vs 1e3 now give different dark OUT sets. Checkpointed spins from rerun 3 are deleted. Scoring unchanged.
