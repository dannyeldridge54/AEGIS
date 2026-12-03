# PREREG C429 DGP - deviations (written 3 Dec 2026 16:37Z, before the rerun)
D1 (coding error, found after run 1): the lead master carries dark_mismatch = 1.0, and field.wire derives vD_ratio from it and then OVERWRITES dD_e, dD_a, dD_p
(field.py C153/C151 block). So every run-1 spin used the same soft-scale dark point; only xi_D varied (r <-> 1/r difference 0.0, identical OUT sets everywhere).
Run 1 is void. Fix: each press spin also passes dark_mismatch = None and vD_ratio = None so the locked dD_e, dD_a, dD_p, dD_h are the ones the board reads.
Control added before scoring: the dark lights must differ between r = 1e-3 and r = 1e3 for the mirror content (SU(3), n_f 6); if not, the run is void again.
Nothing else in the lock changes.
