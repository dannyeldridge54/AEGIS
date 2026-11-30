# PREREG C151 — the dark wall as an exact quiver copy broken by ONE number (locked before computing)

Date 2026-11-30. Candidate quiver_onehost (dark quiver at a second invariant dP3 point of a723d5aa1c7b:x2); also applied to quiver_mirror as a test (its dark wall has no geometric home yet — logged as a gap).

Model (fixed now):
- Same gauge group, same superpotential, same couplings at M_s on both points (exact copy; equal g_s at a singular point).
- The ONLY difference: the dark electroweak VEV, v_D = r * v (r >= 1). All dark Yukawa couplings equal the visible ones.
- Derived dilations (no other freedom):
  - d_e = r (dark electron mass m_e r).
  - d_a = alpha_D(0) / alpha(0): one-loop QED running from M_Z down, with every charged-fermion threshold multiplied by r
    (alpha_D^-1(0) = alpha^-1(0) - sum_f (2 N_c Q_f^2 / 3 pi) ln r over fermions below M_Z; thresholds above M_Z ignored — stated approximation).
  - d_p = m_pD / m_p: dark QCD scale from one-loop alpha_3 running from M_Z with every quark threshold multiplied by r (same alpha_3 at M_Z... and above max(m_t, r m_t) the two coincide);
    m_pD = max(Lambda_D / Lambda * 0.938 GeV, 3 m_q,min r) — the heavier of the confinement mass and three dark light quarks.
- r is one master dial (box 1 .. 1e6, log). xi_D and lamHD stay masters.
- Scoring: unchanged U48 lenses and thresholds (PREREG C119 and deviations), unchanged 2/3 ladder.
- Control: r = 1 must return d_e = d_a = d_p = 1 to 1e-9; the QCD routine must reproduce Lambda_QCD(5 flavour, 1-loop) within 30% of the visible value used (sanity, not a fit).
- Outcomes declared now: (a) some r in the box lights U48:self_interaction IN with dark_amount/gravity unchanged -> the three dilations become derived from one number (masters 3 -> 1);
  (b) no r works -> the exact-copy dark wall is OUT on self-interaction (reported as such; G27 stays a wall).
