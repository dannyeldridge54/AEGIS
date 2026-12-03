# PREREG C430 BEND - do the derived ratios step out from the centre on the bending ratios? (LENS track; written before running)
Danny 13:37: everything comes from the centre; the steps/spirals carry the bending ratios (golden phi^2 = 2.618, silver (1+sqrt2)^2 = 5.828, Markov multipliers; WEAVE_INSIDE_OUTSIDE_MAP) plus ladders up/down from different sequences.
Numbers (fixed now; not built from Vol): agent Y two-loop values at M_s (p 0.75, tan beta 10): c/t 3.156e-3, s/b 1.996e-2, mu/tau 5.873e-2, u/t 6.24e-6, d/b 1.005e-3, e/tau 2.788e-4, theta12 0.2271, theta23 0.04465, theta13 3.94e-3 (9 numbers, all from the centre value 1).
Generators: sqrt(Vol_lead) = 259.6 (the volume ladder), phi^2, (1+sqrt2)^2, Markov m=5 (14.93), m=13 (38.97), plus 3 and 10 as plain controls.
Score for generator g: mean over numbers of the distance of log_g(x) to the nearest multiple of 1/q, q = 4 (rungs in quarter steps, up or down), normalised by the max 1/(2q).
Null: 20000 random generators, log-uniform in [2, 500]; p = fraction with score <= the real one. Trials: 7 generators -> report raw p and Bonferroni x7.
Labels: LENS-LADDER if p x7 < 0.01; LENS-HINT if raw p < 0.05; LENS-NULL otherwise.
