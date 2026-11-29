# PREREG D2493 — DEVIATIONS (after a crash, before any rerun)
D1. First run crashed with ZeroDivisionError inside N(y) (integrand V/V' with V' = 0 at a sampled point, near the turnover). No case result was printed or read.
Fix (code only): integrand returns 0 where |V'| < 1e-300 is never reached by guarding with max(|V'|, 1e-300) carrying the sign of V'; N_at_turn evaluated at 0.99 y_turn (still the
plateau side). Rules, cases and verdict mapping unchanged.
