# DEVIATIONS for PREREG_C437_FOLDLOOP (written 3 Dec 2026 ~21:25Z, after the first teeth run, before any light was run)
Observed: T2, T3 pass. T1 fails: the first plantable light (U12h:higgs_tanb, input seq_power / 2 pi) has an IN window spanning factor [4.07, 18.9] (x4.7 wide).
Inside it sit many simpler numbers (9/2, 5, 6, 7, 8); p_LE = 0.44, so the guard correctly refuses to name any one of them. T1 as written tested the window width of whatever light came first, not the lens.
D1: T1 is replaced by a synthetic unit: light IN iff |ln(x/x_t)| < 0.05 with x_t = 2 pi * x0 (x0 = 1.7, arbitrary); the loop's window + lens must return the form 2/1*pi^1 as a LENS-HIT.
   T1b (kept, reported only): the real planted light above; its expected outcome is LENS-WEAK (window too wide to identify a factor).
D2: candidates inside a window are ranked by complexity, then by distance of ln(value) from the window centre (was: |ln value|). Fixed now, before any light is run.
# D3 (written ~21:30Z after the D1 teeth run, before any light is run)
Observed: synthetic T1 (+-5% window around 2 pi) FAILS: 2/1*pi^1 is in the window but p_LE = 0.83 at its complexity, because the digit-count complexity makes
~thousands of members (p, q <= 12, the geometry integers 49/72/100) 'complexity <= 1'. A +-5% requirement cannot single out 2 pi with that library: the lens has no teeth.
D3a complexity becomes a description length: ceil(log2 p) + ceil(log2 q) + 2|a| + 2|b| + 2|c|, +3 if p or q is a geometry integer, exp forms 4 + ceil(log2 k) + ceil(log2 n).
D3b T1 gate: synthetic window +-2% must return 2/1*pi^1 as LENS-HIT; the +-5% synthetic is reported (T1_5pct) as the resolution limit, not gated.
Consequence stated before running: any real requirement window wider than a few % will come out LENS-WEAK; that is a resolution limit of the method, not a verdict on the physics.
# D4 (written ~21:35Z after the D3 teeth run, before any light is run) - no further changes to the library or windows
Observed: even at +-2%, 2/1*pi^1 is the top candidate but p_LE = 0.10 (0.23 at +-5%). Result recorded: a single constant factor matched inside a window of a few % is NOT
statistically identifiable against a simple-number library. The lens cannot be evidence. I stop tuning the library (further tuning would be fitting the test).
D4a the lens becomes a proposer only: the top 5 candidates (complexity, then centre distance) all go on to FIT / PERTURB / BOARD; p_LE is carried on every result.
D4b status: CANDIDATE-FIX if fit >= 0.9, robust, board net <= 0; it is labelled 'lens weak (p_LE = x)' whenever p_LE >= 0.05. Evidence only ever comes from a later referee/derivation.
D4c T1 gate becomes: the synthetic +-2% window returns 2/1*pi^1 as its TOP candidate (identification as a proposal). T1_5pct and T1b reported.
# D5 (written ~21:45Z after the first full run; stricter, applied to all lights)
Observed: (a) U48 dN_axion x0.0078 passes node-local but the full-board spin does not fix U48 (other channels feed it); (b) g_s x0.025 on gs_m fixes U86+U87 and breaks U45 LVS_closure + U82 vac_budget (net 0).
D5a CANDIDATE-FIX also requires the light itself to be in the board's 'fixed' list; otherwise BOARD-UNCONFIRMED (fold back: next candidate / upstream).
D5b net == 0 with any broken light is a TRADE, not a fix: recorded with both lists and handled as CONFLICT (joint constraint).
