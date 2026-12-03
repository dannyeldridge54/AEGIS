# PREREG C429 AGENTS - wiring the four agent results onto the board (written 3 Dec 2026 before the board run)
1. U83 partial dark copy (agent K, /tmp/claude-0/agentK/u57_partial.py copied verbatim as u57p.py; light rules fixed by the agent before any board run):
   inputs vD_ratio (board d), dD_p read as kappa_D = Lambda_D/Lambda_QCD (the board's tied value; darkmirror running gives ~11 - flagged, not changed),
   xi_D, M_s_in, dark_U1_massless (rail, default 0 = massive Stueckelberg U(1) at M_s), knob_etaD (KNOB, default 0 -> relic EDGE).
   Expected before running: cores OUT, pi0_BBN OUT at M_s >~ 3e8 GeV, plasma/cluster/dNeff/S8 IN. New OUT lights are kept, not hidden.
   U57 stays on the board (mirror-model unit); U83 is the partial-copy reading. Neither is removed.
2. Registry refresh (agent D, E18): replace only same-kind updates - dm21 (JUNO 2609.37895), sin2w_MZ (PDG 2026). Others (omega_b CMB-SPA, s2th13/s2th23 NuFIT 6.1,
   IGMF conservative 2e-17 G, delta_CP) added as *_alt entries, not switched.
3. LOOPTAU/VOLSTAB (agent R) reported in EXTRAS: alpha = 1/2 DERIVED (k = D_b^2 D_f = 2); tau_f = (g_s^2 V R)^(2/3) band R 0.004-2 (CONDITIONAL; default dial stays);
   beta window beta*tau_b in [0.150, 0.742] (CONDITIONAL, tuned). Master values unchanged.
4. Flavour (agent G2): rail dP_higgsing_flavour predicts 0/15; M8 ordering test r_u < r_d < r_e FAILS (r_d 0.0068 < r_u 0.0098); M8 (29 params) enters CONDITIONAL only.
Pass: board runs; goldens for the untouched points unchanged (registry change may move chi2 - reported, golden re-snapped only with this lock cited).
