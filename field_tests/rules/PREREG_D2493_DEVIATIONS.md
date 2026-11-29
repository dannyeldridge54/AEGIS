# PREREG D2493 — DEVIATIONS (after a crash, before any rerun)
D1. First run crashed with ZeroDivisionError inside N(y) (integrand V/V' with V' = 0 at a sampled point, near the turnover). No case result was printed or read.
Fix (code only): integrand returns 0 where |V'| < 1e-300 is never reached by guarding with max(|V'|, 1e-300) carrying the sign of V'; N_at_turn evaluated at 0.99 y_turn (still the
plateau side). Rules, cases and verdict mapping unchanged.
D2. (Written after the D1 rerun's output was read, before any further run.) A code bug found on checking the numbers by hand: the comment says d/dphi = sqrt2 d/dln y (correct
for phi = ln y / sqrt2, K = -ln(U + Ubar)), but the code DIVIDES by sqrt2 (Vp) and by 2 (Vpp) — the whole calculation was done for phi = sqrt2 ln y, i.e. a different Kähler
weight. The same bug is in D2492's script. D2492's and the D1-rerun's numbers are therefore VOID (wrong model), not evidence either way. Fix: Vp = sqrt2 d/dln y, Vpp = 2 d2/dln y2.
Cases, rule and verdict mapping unchanged. The D1-rerun output is kept in field_tests/results/d2493_e2dterm_window_VOID_d1.json.
