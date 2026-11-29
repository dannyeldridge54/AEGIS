# PREREG D2492 — DEVIATIONS (written after the first run crashed, before any rerun)
D1. First run: the control finished; case (i) (M_s = 6.8e15) crashed with ZeroDivisionError in N(y): V'(phi) = 0 at some y between y_end and 1e3 — the D-term's slope cancelled
the plateau's (they have opposite signs, D2486). No n_s / r for case (i) was produced; nothing else was read.
Fix (code only): before the N* search, scan V' on a log grid in [y_end, 1e3]; if it changes sign, record the first crossing y_turn and report the case as SLOPE REVERSED.
Verdict mapping added here, before the rerun: SLOPE REVERSED counts as UNSAFE (a potential that turns over before N* = 55 cannot meet the SAFE rule). Everything else unchanged.
