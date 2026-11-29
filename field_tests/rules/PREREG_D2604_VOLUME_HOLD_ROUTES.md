# PREREG D2604 — the two routes past D2603 (Danny 12:05: "start that and look beyond that")
Locked 29 Nov 2026 before computing. Volume potential = D2603's P-engine two-term hold, uplifted to zero (u/x^2), x = Vol, phi = sqrt(2/3) ln x, x_min = 1.111e4; m_vol = 0.348 m3/2/sqrt(Vol); H_inf = 4.96e12 GeV.
ROUTE 2 (sequestered / weaker push): inflation energy enters as V_inf (x_min/x)^p_inf for p_inf in {2, 4/3, 1, 2/3, 1/3, 0}. For each: critical V_inf/m^2 (bracket expanded until the minimum is lost, cap 1e8 V_b, then bisect),
 m3/2_min = H_inf sqrt(Vol)/(0.348 sqrt(Vcrit/m^2 / 3)); verdict per p: HELD-WINDOW if m3/2_min < 1.43e15 (M_KK(a)), HELD-EDGE if < 4.7e15 (KK(b)/W0 cap), else NOT-HELD.
ROUTE 1 (Kallosh-Linde-type Kahler coupling to the inflation field, arXiv 1112.4488: K ⊃ -beta (T + Tbar)|X|^2 -> inflation-time minimum sigma_inf ~ 3/(8 beta), m^2 ~ O(10) H^2):
 model the inflation energy as V_inf exp[beta_eff (phi - phi_inf)^2] (its own minimum at x_inf, inflation-time mass^2 = 2 beta_eff V_inf = 6 beta_eff H^2). Held during inflation if m^2 >= 9 H^2 -> beta_eff >= 1.5.
 After inflation the volume relaxes from x_inf to x_min: dphi = sqrt(2/3) |ln(x_inf/x_min)|, r = dphi^2/6. Requirement from the D2601 Z = 1 table (log-interpolated): the alignment tolerance
 |ln(x_inf/x_min)|_max(m3/2) for m3/2 in [5e12, 1.43e15]; verdict HELD-ALIGNED (tolerance >= 0.01 everywhere, i.e. 1% alignment) / HELD-TUNED (tolerance < 0.01 somewhere).
Beyond (literature, reported not scored): perturbative LVS fixes Vol = exp(a/g_s^2 + b), a = 0.365381, b = 7/3 (arXiv 2505.01246) -> the g_s that gives Vol = 1.11e4; compare with v6's g_s = 1.155 at rho.
