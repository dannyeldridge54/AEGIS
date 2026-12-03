# PREREG C430 REF2 - referee round 2 fixes (committed alone, before code; times are commit times)
N1: k_Y solve bracket back to [0.01, 20] with a sign check; NaN only without a sign change there.
N2: U85 - rail off: S8 light IN by construction (U48 carries S8; no double count). Rail on: always the coupled background (continuous at beta -> 0); field coupled_beta default = -0.066, the same default the DE projection uses.
N3: derive stage C3b reads the board's lepto rail value (lepto_eta_max incl. dilution) when the rail is on, so press and board agree.
N4: u57pp root wrapper flags 'unsolved'; U83 then reports relic_pion and pi0_BBN as EDGE (never IN from an endpoint).
N5: dark_U1_massless + qD_set 2 move from RAILS to TUNED (chosen because it passes).
N6: lepto dilution uses the board's T_d_moduli when present.
N7: U42 saturated rule = k >= n only (the predictive flag alone no longer blocks), and it also covers light_nu_CP.
N10: s8c path from __file__.
R6: one dark scale - DERIVED/RAILS/NATURAL use the running scale (no dD_p_set); the steered tie dD_p_set 3460 moves to TUNED and, when set, LamD_ratio = dD_p_set (one number for both).
Expected: counts move both ways; recorded as they come.
