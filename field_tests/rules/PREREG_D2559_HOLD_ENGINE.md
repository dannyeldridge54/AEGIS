# PREREG D2559 — N3 on the engine: can a chi = +12 shape hold its volume near 1e4 with flux (W0) + a hidden condensate on its P^2 ("layered resonance", Danny 09:02)?
Locked 29 Nov 2026 before computing.
Model (full N = 1 supergravity F-term potential, computed numerically, no large-volume approximation): two Kaehler moduli T_b (big), T_s (the P^2), Swiss-cheese volume
Vol = (tau_b^{3/2} - tau_s^{3/2})/(9 sqrt 2) [the P(1,1,1,6,9) normalisation, used as a proxy: our shapes' intersection numbers are not computed — flagged];
K = -2 ln(Vol + xi/2), xi = -chi zeta(3)/(2 (2 pi)^3) g_s^{-3/2}; W = W0 + A_s e^{-a_s T_s} (+ A_b e^{-a_b T_b} in variant B); axions at the phase that makes the cross term negative.
V = e^K (K^{ij} D_iW D_jW - 3|W|^2) (overall positive normalisation dropped).
Validation (lock rule, must pass first): chi = -540 (P(1,1,1,6,9)), g_s = 0.1, W0 = 10, A = 1, a_s = 2 pi/10: a large-volume minimum (both Hessian eigenvalues > 0, Vol > 100) must be found.
Target scans (UFE parameters): chi = +12, g_s = 1/Im rho = 1.1547; a_s = 2 pi/N_s, N_s in {2, 3, 4, 6, 8}; W0 in {1e-4, 1e-3, 1e-2, 0.1, 1, 10}; A_s = 1.
Variant A: P^2 condensate only. Variant B: plus a big-cycle condensate a_b = 2 pi/N_b, N_b in {10, 30, 100, 300}, A_b = 1.
Search: minimise V from a grid of starts (tau_s 1-60, tau_b up to Vol 1e6); keep points with gradient ~0 and positive Hessian.
Verdict: HOLD-FOUND if any stable minimum with 5e3 <= Vol <= 5e4 exists; report its moduli masses (Hessian eigenvalues, in units of the potential) and N_b, W0. Else NONE (and report
what the potential does: runaway direction). Prediction stated before running (reading): variant A finds NONE for chi > 0 (xi < 0 removes the large-volume minimum).
