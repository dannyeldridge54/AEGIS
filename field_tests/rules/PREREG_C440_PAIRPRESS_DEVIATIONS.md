# DEVIATIONS for PREREG_C440_PAIRPRESS (written 3 Dec 2026 ~21:58Z after the first teeth run, before any result is read)
Observed: T1 pass, T2 FAIL. The planted pair (seq_power x10, Vol /10) breaks 16 lead-IN lights. The acceptance test 'no lead-IN light in the failing set' rejected every
partial restoration, because lights still broken from the planted state counted as 'breaking'. Bug in the rule's wording in code (C439 D1 intent: no lead-IN light may NEWLY break).
D1 acceptance (C440 and C439 code): reject a move only if it newly breaks a lead-IN light: IN_lead & (bad_after - bad_before). Starting from the lead (C439 run) the two rules coincide
   (no lead-IN light is bad at the start and none ever breaks), so the C439 result stands unchanged; it is re-run here as a check.
D2 speed only (no change in what is computed): node-local pair scans evaluate each unit once per grid point and read every failing light of that unit; pairs spread over all CPUs.
