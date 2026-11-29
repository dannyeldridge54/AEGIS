# PREREG D2493 — D2492 redone with the window-correct rule (locked before running; D2492's result stands as recorded)
Model, inputs, cases: identical to PREREG_D2492 (E_2 asymptotic plateau 1 - 5.2337/y^3 + A theta^2, cycle (4,-2,6,-3), M_s = 6.8e15 and 4.0e15 GeV, 1/alpha = 28.9, A from the
control's V_inf). Change (the design fix D2492 named): find the first slope turnover y_turn on [y_end, 1e3]; if y_turn exists and N(y_turn) < 55 -> UNSAFE (TURNS OVER IN WINDOW);
otherwise search N* only on [y_end, y_turn) and apply the SAFE rule (|n_s shift| < 0.0015, |r shift| < 10% at N* = 50, 55). y_turn and N(y_turn) reported for every case.
Disclosed expectation (D2491's slope ratios 0.23 and 0.025): 6.8e15 UNSAFE by the shift rule; 4.0e15 SAFE.
One run. Script tools/bridge/e2dterm_d2493.py (a copy of D2492's with only this change).
