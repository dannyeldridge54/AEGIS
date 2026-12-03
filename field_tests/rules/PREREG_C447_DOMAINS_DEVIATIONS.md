# DEVIATIONS for PREREG_C447_DOMAINS (written 3 Dec 2026 ~23:05Z after the first pack run, before any rerun)
Observed: med_pk and cs_queue pass D4 (windows contain the truth; foldall fixes the planted light, no lead-IN break). chem_arrhenius FAILS T_window: the Ea IN window is
~+-0.5% wide around 50 kJ/mol and the x10^0.25 grid jumps from 33.7 to 60, so the window scan never lands inside it (foldall still fixed the light through A x55).
This is a real blind spot of every stage that uses foldloop.window, the UFE included: windows narrower than ~x1.8 between grid points are invisible.
D1 foldloop.grid (multiplicative case) adds a fine band e in [-0.5, 0.5] step 0.02 around the current value (x0.32 .. x3.2 at 4.7% steps) to the coarse x10^+-3 grid.
   Applies to every stage. After D1: re-run the pack teeth, the UFE regression (goldens, C437 teeth) and the UFE chain C439 -> C440 -> C442 -> C445 (requirement state may grow).
# D2 (written ~23:20Z after the D1 UFE rerun's first stage, before its results are used)
Observed: with the fine band, the C439 press accepted fermion_model 5 -> 4.07 - a non-integer value of a discrete model selector (only integers 0..3 were protected).
D2 every input whose lead value is an integer in 0..10 is discrete: integer grid 0..max(3, v+2) (excluding v). The D1 UFE chain is stopped and re-run from the start with D1 + D2.
# D3 (written ~23:25Z, D2 too broad: it made med_pk's clearance CL = 8 L/h discrete and the pack teeth crashed)
D3 discrete = integer value in 0..3 (flags), OR integer value in 0..10 whose NAME marks a selector: model, mechanism, _set, switch, circulant, channel, pairs, ^n[A-Z_], ^N_, _on$,
   OR listed in a pack's DISCRETE set. All other inputs keep the multiplicative + fine grid. Re-run pack teeth, goldens, then the UFE chain.
