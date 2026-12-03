# DEVIATIONS for PREREG_C437_FOLDLOOP (written 3 Dec 2026 ~21:25Z, after the first teeth run, before any light was run)
Observed: T2, T3 pass. T1 fails: the first plantable light (U12h:higgs_tanb, input seq_power / 2 pi) has an IN window spanning factor [4.07, 18.9] (x4.7 wide).
Inside it sit many simpler numbers (9/2, 5, 6, 7, 8); p_LE = 0.44, so the guard correctly refuses to name any one of them. T1 as written tested the window width of whatever light came first, not the lens.
D1: T1 is replaced by a synthetic unit: light IN iff |ln(x/x_t)| < 0.05 with x_t = 2 pi * x0 (x0 = 1.7, arbitrary); the loop's window + lens must return the form 2/1*pi^1 as a LENS-HIT.
   T1b (kept, reported only): the real planted light above; its expected outcome is LENS-WEAK (window too wide to identify a factor).
D2: candidates inside a window are ranked by complexity, then by distance of ln(value) from the window centre (was: |ln value|). Fixed now, before any light is run.
