# PREREG D2595 — full ladder: every layer we can set, all goalposts, Sets 1-4 locked at once and run to completion (Danny 11:25: "layer in as many as you can ... next set and the next set until completion")
Locked 29 Nov 2026 before computing. Model = D2594 (D2589 cascade model + inflation-fixed phi0 + leptogenesis). One lock covers all four sets; branches are fixed here.
Constants: M_P 2.435e18; Vol 1.111e4; g_s = 2/sqrt3; c_K = (g_s/8 pi)^{1/2} (gravitino normalisation m3/2 = c_K W0 M_P/Vol; x0.5 and x2 in Set 3); M_s 6.755e15; r 4e-4, A_s 2.10e-9;
 m_nu3 0.050 eV, v 174 GeV; Y_B target 8.7e-11 (eta 6.1e-10).
Dials: log10 m3/2 in [9, 16] (57 pts), Z in [0, 3] (31), log10 M1 in [8, 16] (33; only M1 < m_vol/2 used for the decay route).
phi0 (derived, D2594): M_P if m_vol < H_inf, else (H_inf/m_vol)^2 M_P (Set 3 also 0.1 M_P).
SET 1 — 17-layer cascade (stack order; survivor %, medians, IQR at each):
 L0 inflation H_inf < M_s. L1 tilt (n_s, r, running). L2 alpha_s. L3 hold Vol in [5e3, 5e4]. L4 EFT: m3/2 < M_s and m_vol < M_s. L5 flux: W0 = m3/2 Vol/(c_K M_P) in [0.1, 100].
 L6 modulus decay T_R > 5 MeV. L7 baryogenesis: EITHER decay route (m_vol > 2 M1, M1 > T_R, Y_B = (28/79) eps_DI (3 T_R/4 m_vol) 2 >= target, Br_N = 1)
 OR thermal route after the decay (T_R >= M1 >= 1e9 GeV and eta = 0.96e-2 eps_DI kappa >= 6.1e-10 with kappa = 0.01).
 L8 D/H. R9 Y_p. R10 N_eff. R11 gravitino before wino freeze-out. R12 Omega_wino <= 0.12. R13 dark-photon CMB. R14 particle items. R15 modulus -> gravitino pairs closed (m_vol < 2 m3/2).
 C16 centre: reverse-order cascade gives the same final set; four-engine forward = backward at the final median; half-resolution medians within 2% of range.
 FLAG (reported, not a veto): sequestered gaugino scale M_1/2 ~ m3/2/sqrt(Vol) vs the v6 wino 0.687 TeV.
SET 2 — if Set 1 is non-empty: helix-bisect every dial edge from the median (tol 1e-6, flip confirmed at +-1e-4); predictions at the median (m3/2, W0, Z, M1, T_R, D, Delta N_eff, Y_B, n_s, r, M_s, M_1/2);
 H-D2592 vortex-funnel test: coefficient of variation of the survivor ratios of the cutting layers in stack order vs 200 random layer orders — FUNNEL if the stack order is below the 5th percentile, else NO-FUNNEL.
 If Set 1 is empty: name the emptying layer and helix-bracket the minimum change in its quantity that would let the region open.
SET 3 — robustness: rerun Set 1 with (c_K x0.5), (c_K x2), (phi0 = 0.1 M_P where light), (r = 3e-4), (r = 5e-4); report survivor % and median for each.
SET 4 — completion: one table of every goalpost (L0-R15 + flag) with status PASS / FAIL / FLAG at the Set 1 median, and the list of remaining derivations with their requirement.
Verdict: CLOSED (Set 1 non-empty, C16 passes, region survives all Set 3 variations) / FRAGILE (non-empty but some variation empties it — named) / EMPTY (layer named).
