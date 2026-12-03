# PREREG C438 CONFLICTFOLD - the fold loop applied to every conflict point (written 3 Dec 2026 ~21:15Z, before code or run)
Danny 15:13 CT: give every point where there is a conflict the same compiling ability.
Input: every CONFLICT from C437 (cloud_runs/C437_foldloop.json): target light T, fixing input i, its window W_T, candidates tried, broken set B. New conflicts found here join the queue.
J1 COMPILE: S = {T} u B. Pool = numeric inputs of every unit in S. The fix point: i at 3 values inside W_T (if one-sided: the bounded edge x1.1 inward, x3 and x10 inward; if two-sided: lo, geometric mid, hi).
J2 JOINT FOLD: at each fix point, for every b in B, the C437 node-local window scan on b's unit (with i applied wherever b's unit reads i) -> repair windows (j, W_b). Discrete switches recorded as MECHANISM.
J3 LENS / FIT / PERTURB / BOARD for each repair: lens = C437 proposer (top 5, p_LE carried); fit = T and b both IN at >= 90% of the 13 C437 vacua with i and j applied;
   perturb = C437 rules on both lights (>= 80%); board = full spin with both overrides: every light of S fixed and no new OUT/EDGE.
J4 FOLD BACK (max 3 rounds per conflict): a repair that breaks new lights -> those lights join S and the round repeats; a b with no repair window in its own unit -> fold upstream (its producer, depth <= 2);
   still none -> b is a BLOCKER and the conflict is PROVEN at node level (with the blocker's ticket).
Status per conflict: JOINT-FIX (lens weak or hit stated) / PARTIAL (some of B repaired) / PROVEN-CONFLICT (blocker named) / MECHANISM (only switches repair).
TEETH: T1 identity - all overrides at lead values -> net 0, no fixed, no broken. T2 reproduction - each C437 conflict's broken set is reproduced by the C438 board call (same i, same value).
Labels: nothing DERIVED; every repair is a requirement. Engine: conflictfold.py, `python wheel.py foldconflict`. Outputs: cloud_runs/C438_conflictfold.json, CONFLICT_FOLD.md.
