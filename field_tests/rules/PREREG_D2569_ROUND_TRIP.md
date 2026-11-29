# PREREG D2569 — at the stable field, the dials check themselves: run backwards, then forwards again, twice (Danny 09:40)
Locked 29 Nov 2026 BEFORE D2568 finishes.
Start (pass 0): the stable field = D2568's converged E (negative-space side, pulse-stable) feeding D2565's chain in scenario S3: chi = 12, Vol = 1.1e4, alpha_s = 0.1175, Delta N_eff = 0.134.
Backwards (pass 1): take the forward run's engine outputs (n_s, running, alpha_s, N_eff, Y_p, D/H, theta12, delta_CP) as targets and solve for the dials that produce them, one at a time with
the others held: chi from n_s (through C = chi/(4(2pi)^3 Vol)), Delta N_eff from N_eff/Y_p/D/H, the threshold Delta3 from alpha_s. Each recovered dial must equal its forward value to 1%.
Forwards again (pass 2): run the chain from the recovered dials; every output must reproduce pass 0 to 1e-3 (relative or absolute pull 0.01).
Repeat (pass 3-4): the same backwards/forwards cycle once more from pass 2's outputs.
Also the data round trip: solve the same three dials from the OBSERVED central values (not the model's) and report how far they land from the geometry's values (chi vs 12, Delta N_eff vs 0.134,
alpha_s threshold vs 0.1175) — reported, not pass/fail.
Verdict: CLOSES if passes 1-4 all meet their tolerances; else name the dial that does not come back.
