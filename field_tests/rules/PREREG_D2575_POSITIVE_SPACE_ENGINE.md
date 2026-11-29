# PREREG D2575 — positive-space engine: a positive layer past the photon whose energy falls faster than the alpha'^3 term (Danny 09:52: "a point past the photon ... a positive space filled")
Locked 29 Nov 2026 before computing.
Model: D2559's full N = 1 potential for chi = +12 with the strong-coupling alpha'^3 term at rho (xi = -0.1076, D2574's value), PLUS the positive layer V_pos = + c W0^2 / Vol^{10/3}
(the form of string-loop (KK) corrections, Berg-Haack-Kors / Cicoli-Conlon-Quevedo; from memory, flagged), in the same overall normalisation as V_F's xi-term (3 xi W0^2/(4 Vol^3)).
Scan: c = 1e-3..1e3 (25 log steps), W0 in {1e-3, 1e-2, 0.1, 1}, P^2 condensate N_s in {2, 4, 8}.
Analytic expectation written now: with only the two volume terms, the minimum sits at Vol^{1/3} = (10/9) c/(3|xi|/4) -> c = 0.0807 Vol^{1/3} x ... (c ~ 1.7 for Vol = 1e4) — a natural O(1) number
for a loop term at g_s ~ 1 (g_s^2 = 1.33) would be c = 0.1-10.
Verdict: POSITIVE-HOLDS if a stable minimum (both Hessian eigenvalues > 0) with 5e3 <= Vol <= 5e4 exists for some c in 0.1-10 (natural); TUNED-HOLD if only outside 0.1-10; NONE otherwise.
Every run row is filed in geometry/engine_runs_catalog.json (category, hash, inputs, verdict).
