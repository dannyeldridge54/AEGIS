# PREREG D2610 — flip-flop engine with the decay rates in, run end-to-end to Delta N_eff and dilution; dynamical alignment tolerance by bisection (Danny 12:33: "put in the decaying rates ... adjust it and get it ready")
Locked 29 Nov 2026 before computing.
Phase 1 = the D2605 engine unchanged (with its DEVIATIONS D1 uplift fix), beta = 1.5, k = 1, stopped when m_vol/H = 50 (oscillation fast; WKB valid).
Phase 2 = fluids in ln a from that point: inflaton matter rho_inf decays at Gamma_inf = H(T_rh) with T_rh = 5e8 GeV (g* 106.75); volume oscillation energy rho_phi (matter, starting value = phase-1 kinetic + V_2t)
 decays at Gamma_phi = (Z^2 + 1) m_vol^3/(48 pi M_P^2) with Z = 1 (sequestered S: Higgs Z^2 + axion 1), branching to dark radiation Br_a = 1/(1 + Z^2), rest to SM radiation;
 integrate until rho_phi and rho_inf < 1e-12 of the total. Reference run with rho_phi = 0 gives the dilution D = [(rho_r a^4)_with/(rho_r a^4)_without]^{3/4}.
 Delta N_eff = (43/7) (rho_dr/rho_r)(10.75/g*(T_end))^{1/3} + 0.134 D^{-4/3}.
Masses m3/2 in {5e12, 2e13, 8.5e13, 3.5e14, 1.41e15} GeV (m_vol = 0.348 m3/2/sqrt(1.11e4)); misalignment delta: base runs at 0.01 and 0.1; then bisection for delta_max (tol 0.005 in [0, 0.6]) on goalposts G1+G2+G6.
Goalposts: G1 held (no barrier crossing; phase-1 end within 1% of x_min after its oscillation is averaged: |<ln x> - ln x_min| < 0.01 over the last 10% of phase 1);
 G2 Delta N_eff inside the V windows (0.0092-0.286, D2589); G3 frequency: in phase 1's last 30%, the half-period between successive zero crossings vs pi H/m_eff at the same N (m_eff from the local curvature),
 median ratio within 10% of 1 (replaces D2605's definition, which averaged across an exponential); G4 mirror corr(d rho_phi, d E_bond) over the release <= -0.5 (reported);
 G5 energy ledger phase 2: |d(total a^3...)| continuity residual < 1e-3; G6 dilution D <= 1e3 (baryon room).
Also: fit r_phase1_end(delta) = A delta^n over the base and bisection points (report A, n).
Verdict: READY (G1, G2, G3, G6 pass at delta = 0.01 for all five masses; delta_max reported per mass) / NOT-READY (name failing goalposts).
Indexing: category hold/flip-flop-decays, each run hashed, catalogue updated.
