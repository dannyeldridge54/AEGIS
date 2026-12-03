# DEVIATIONS for PREREG_C438_CONFLICTFOLD (written 3 Dec 2026 ~21:25Z after the first run, before the rerun)
Observed: the first run accepted (a) 'm_t x 1/2' as a repair of U13 stability - m_t is measured data (registry role), not a dial; (b) repairs where the repaired light itself
was still broken on the full board (the check only required no NEW broken lights outside S).
D1 role filter: inputs whose field role is registry / constant / target are DATA and never accepted as repairs (reported as 'data would have to move').
   Inputs with role geometry, or named chi / h11 / h21 / N_O3, are GEOMETRY: a repair there means a different construction; reported as GEOMETRY-CHANGE, not JOINT-FIX.
D2 a JOINT repair also needs the repaired light b absent from the full-board broken list, and the target T in the fixed list.
