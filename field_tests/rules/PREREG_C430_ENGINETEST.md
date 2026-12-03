# PREREG C430 ENGINETEST - acceptance test for the new engine from the bridge (written 3 Dec 2026 ~14:45 CT, before the engine arrives)
Reference = the engine at commit 5be66c5a + this session's C430 state (field.py, live_board.py, ufe_tiers.py, golden/GOLDEN_LIGHTS.json).
E1 Board reproduction: at the lead (W0 3.789, g_s 0.1065) the new engine returns the same 151 lights with the same IN/EDGE/OUT, or every difference is listed with its cause.
E2 Goldens: golden_snap check PASS on all 15 golden points (or listed differences, each explained).
E3 Fit: H1b chi^2 = 30.8 for 29 dof (+-0.1) at the lead.
E4 Tiers: DERIVED/RAILS/NATURAL/CONDITIONAL OUT counts 24/20/20/4 (or explained); SIMPLIFY: 12 blocks, 9 required.
E5 Today's fixes still present (regression): hypercharge running (41/6, 11); k_Y bracket [0.01, 20]; U85 coupled_on + beta default -0.066; lepto SUSY factors + modulus dilution + thermal fix; U42 saturated-fit rule (k >= n); U87 target 42.9; U83 kappa from LamD_ratio; T_d_moduli in field.
E6 Its own teeth: all pass.
E7 Speed: wall time of one lead spin and of one TIERS run, new vs reference (same container, nothing else running).
E8 Locks: every PREREG_*.md in field_tests/rules matches its .sha256.
E9 Independent check: a referee agent spot-checks 10 random lights' formulas against the reference.
Verdict: ACCEPT if E1-E6 and E8 pass (differences all explained as intended changes); E7 and E9 reported. Otherwise REJECT with the failing items.
