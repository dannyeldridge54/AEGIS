# PREREG D2513 — DEVIATIONS (run 1 stopped by me before any output, before any rerun)
D1. Run 1 was stopped after ~10 min with no result read: one engine evaluation takes ~1.8 s, so popsize 15 x 4 knobs x 200 generations (up to ~12,000 evaluations, ~6 h) cannot finish in the
time limit, and the stop rule only fires if EVERY goal is met (if a goal is structurally unreachable it never fires). Fix (budget only): popsize 8 (32 points per generation), maxiter 8
(<= ~290 evaluations, ~9 min), the best point written to the result file after every generation. Goals, knobs, bounds, penalty, seed and the read-out are unchanged.
