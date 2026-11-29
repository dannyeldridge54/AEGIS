# PREREG cm_four_engine (29 Nov 2026, Danny 10:17: give CubeMind the four-engine setup)
Locked before the job is queued. Pure Python. Re-derives, independently of the cloud code, the three analytic engines of D2576 and checks the fixed point:
 N negative space: Delta N_eff = (4/7) g_psi (g_D/g_psi)^{4/3} (10.75/g_dec)^{4/3}, g_psi = 7/4, g_D = 3 + g_psi + 3.5, g_dec = 228.75.
 D dark photon: eps = 0.36 g_D' delta/(16 pi^2), g_D' = sqrt(4 pi alpha_D), alpha_D = 0.01, delta = 1e-4; f_e = alpha eps^2/(alpha eps^2 + alpha_N), alpha = 1/137.036, alpha_N = 1e-3;
   CMB p = 3.8197e-26 x f_e/0.5 (limit 3.2e-28).
 P positive space: Vol = (40 c/(27 |xi|))^3, c = 1.62, |xi| = 12 E(rho,3/2)/(4 (2 pi)^3), E(rho,3/2) = 8.89274510040; M_s = g_s^{1/4} M_P/sqrt(4 pi Vol), g_s = 2/sqrt3, M_P = 2.435e18.
 V visible: NOT re-run here (needs the full layered engine); its fixed-point outputs are carried as data for the index.
Order test: forward N -> D -> P and backward P -> D -> N give identical numbers.
Pass rules: |dN - 0.134055411002| < 1e-9; |eps/8.081420495632e-8 - 1| < 1e-9; |Vol/11111.718849203 - 1| < 1e-9; |M_s/6.754928454074e15 - 1| < 1e-9; cmb_ok == 1; order_same == 1.
