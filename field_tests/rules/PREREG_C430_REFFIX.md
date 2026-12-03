# PREREG C430 REFFIX - referee findings + dark pion patch (written 3 Dec 2026 13:40, committed ALONE before any code change)
Referee report (cloud_runs/C429/agents/REFEREE_C430.md) - fixes, no reruns before this lock:
R1 BLOCKER: hypercharge running for unnormalised alpha_Y^-1 uses (3/5) b1; correct is (5/3) b1: 41/6 below the soft scale, 11 above (field.py aY_MZ and _run). Applies in every tier.
R2: VOLSTAB light = window 0.15 <= beta_vol * Vol^(2/3) <= 0.742 (no 'or 1.0' fallback; beta_vol None -> 1.0 default kept explicit). TUNED gets beta_vol = (1/3)/Vol^(2/3) computed at the lead (2.0e-4).
R5: U83 - S8 light removed (no dynamics); dNeff OUT above 0.3; plasma uses the lightest-baryon dark charge from the charge set.
R8: U42 returns EDGE (not IN) for any light of a fit with k >= n anchors or without predictive = true (M8: k 29 >= 15 -> EDGE).
m1: EXTRAS ct_conditional compares with 3.26e-3 at 1e16 GeV. m5: eta_obs from the registry (6.163e-10).
Dark pion (agent P, /tmp/claude-0/agentP/u57p_patch.py copied verbatim as u57pp.py): U83 uses u83p with new lights relic_pion, charge_neutral, pi0_BBN (new rule).
  RAILS gains dark_U1_massless = 1 with qD_set = 2 (neutral dark proton) - a CHOICE (rail), chosen before the run because it is the agent's only set with plasma IN;
  massive branch stays the DERIVED default (qD_set 0, no portal).
Also recorded (no code): agent DE - no LVS field is the quintessence; slope 1.5 matches no geometric slope; coupled rail IN depends on anchoring rho_c today (CMB-anchored: OUT 3.7 sigma). Agent L - no late decayer fixes Li7 (D/H floor, 1404.3090): U44 stays OUT. Agent F - r = m32/(sqrt2 M_s) ~ 0.004 with tachyonic bifundamental (CONDITIONAL) explains the Vol^-1/2 numerology.
Expected: hypercharge lights go OUT in RAILS/NATURAL; CONDITIONAL rises (M8 lights EDGE). Recorded as they come.
