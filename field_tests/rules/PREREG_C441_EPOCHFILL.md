# PREREG C441 EPOCHFILL - fill the EFT stage's NO-SCALE gap (written 3 Dec 2026 ~22:05Z, before editing wheel_config or re-running the EFT stage)
The C436 EFT stage (other session) flagged U82, U83, U87 as NO-SCALE: wheel_config epoch_T_GeV has no entry for U82-U87. Fill each with the energy of the process the light scores
(standard EFT counting uses the process energy E), fixed now: U82 flux/vacuum budget -> 1e15 (string scale, compactification); U83 dark pions (relic + BBN lights) -> 1e-3 (BBN era);
U84 neutrino scale -> 100 (electroweak, the Weinberg operator's v); U85 coupled S8 -> 1e-13 (late universe, as U48/U58); U86 proton decay -> 1 (the proton mass);
U87 absolute gauge coupling -> 1e15 (matching at M_s). Then re-run `python wheel.py eft` once; report the new rows; nothing else changes.
