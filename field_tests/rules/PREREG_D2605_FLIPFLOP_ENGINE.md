# PREREG D2605 — the flip-flop engine: volume held by the Kahler-coupled inflation sector (Route 1), released into the two-term hold, watched as a wave with its mirror (Danny 12:14)
Locked 29 Nov 2026 before computing. Time = e-folds N (inflation ends at N = 0); units M_P = 1, H_inf = 1.
Fields: phi = sqrt(2/3) ln Vol (the volume); the inflation sector as a fluid rho_inf(N) = 3 exp(-3 s(N)), s = 0 (N < 0), N^2/(2k) (0 <= N <= k), N - k/2 (N > k) — w goes -1 -> 0 over k e-folds (inflaton -> matter).
Potential: V = rho_inf(N) exp[beta (phi - phi_inf)^2] (the Kahler bond, Route 1) + mu^2 V_shape(phi)/m2_shape (P-engine two-term hold uplifted, D2603, mass m_vol = mu H_inf at its minimum phi_min).
 phi_inf = phi_min + sqrt(2/3) delta (misalignment delta = ln(x_inf/x_min)). Start: phi = phi_inf at N = -5, at rest.
Equations: phi'' = -(3 - eps) phi' - V_phi/H^2; H^2 = (rho_inf e^{beta(..)^2} + V_2t)/(3 - phi'^2/2); eps = 1.5 [ (1 + w) rho_inf e^{..} + phi'^2 H^2 ]/rho. Radau, rtol 1e-9, max_step 2e-3.
 Stop when H <= m_vol/100.
Runs: m3/2 in {5e12, 8.5e13, 1.41e15} GeV (mu = 0.348 m3/2/sqrt(1.11e4)/4.96e12); delta in {0.01, 0.1, 0.5}; beta = 1.5; k in {1, 3}  (18 runs).
Goalposts per run:
 G1 held: phi never passes the two-term barrier (x_barrier = 8.05e4) and the run ends within 1% of x_min (|ln x_end/x_min| < 0.01).
 G2 residual: r = (phi'^2 H^2/2 + V_2t)/rho at the end <= the D2601 Z = 1 bound at that m3/2 (log-interpolated).
 G3 wave: late-time oscillation frequency (zero crossings of phi - phi_min, last 20%) / (m_vol/H) within 10% of 1.
 G4 mirror (thermodynamic bond): Pearson correlation between d(rho_phi)/dN and d(E_bond)/dN, E_bond = rho_inf (e^{beta(..)^2} - 1), over the release window (H from 3 m_vol to m_vol/3) — report; MIRROR if < -0.5.
 G5 ledger: the continuity residual |d rho/dN + 3(rho + p)|/rho, max over the run, reported (exchange with the prescribed bath shows up here).
Verdict: PASS-ALL (G1, G2, G3 in every run with delta <= 0.1; G4 reported) / list failures. One figure (phi wave, its energy, and the bond's mirror) for the m3/2 = 8.5e13, delta = 0.1, k = 1 run.
