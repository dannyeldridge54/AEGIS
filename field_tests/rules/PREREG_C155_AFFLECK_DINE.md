# PREREG C155 — matter asymmetry by Affleck-Dine along L Hu (locked before computing)
Date 2026-11-30. Candidates quiver_onehost, quiver_mirror.
Mechanism: the L Hu flat direction of the visible quiver's MSSM content, lifted by the Weinberg operator W = (L Hu)^2 / (2 M_eff), M_eff = v_u^2 / m_nu1 (lightest neutrino direction;
Fujii-Hamaguchi-Yanagida hep-ph/0102187). Oscillation starts at H = m_soft (the wheel's M_soft = m32 Vol^-p); reheating T_R from the wheel (C140 string).
- Normalisation (published): n_B/s = 1.0e-10 delta_eff (1e-9 eV / m_nu1) (T_R / 1e6 GeV), 0 < delta_eff <= 1. Cross-check by hand: n_B/s = (8/23) delta T_R M_eff / (4 M_P^2) (expected within a factor ~5).
- Target: n_B/s = 8.7e-11 (from omega_b, registry).
- Validity (all must hold for the mechanism to count): (V1) the effective operator holds at the AD amplitude: phi_osc = sqrt(m_soft M_eff) < M_N, the inverse-seesaw heavy mass
  (taken as the wheel's M_PS string); (V2) phi_osc < M_P; (V3) T_R < phi_osc (field not thermally restored before it starts).
- Output: required m_nu1 at delta_eff = 1 (upper bound on the lightest neutrino mass). If V1-V3 hold and m_nu1 > 0 is allowed by oscillation data (always), rotation_mechanism becomes a string = 1
  and U36:matter_asymmetry turns IN (rule unchanged: IN if a mechanism is on the wheel). Otherwise it stays EDGE and the failure is reported.
- Forward prediction (scored only on future data): lightest neutrino mass <= the bound, sum m_nu at the ordering minimum, m_bb ~ 1-4 meV (normal ordering).
- Not modelled (stated): thermal-log early oscillation and Q-ball formation; the dark copy runs its own AD (dark asymmetry) - not used for kappa_D here.
