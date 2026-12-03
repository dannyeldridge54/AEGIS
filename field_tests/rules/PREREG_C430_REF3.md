# PREREG C430 REF3 - referee round 3 (committed alone before code)
N6b: field.py computes T_d_moduli itself (moduli_dr.chan + calc, same z/nH/c_sf as U60; nHD = 0 for the partial copy) before the lepto block; the rail and d_C3b both use it.
  Expected: DERIVED eta_B (press) FAILS once diluted (the RESULTS line 'eta_B PASS only in DERIVED' was wrong).
R6b: U83 and cores_c read kappa from LamD_ratio (Lambda_D/Lambda_QCD), not dD_p (a mass ratio).
P1: U86 default alpha_U1^-1 = board alpha_G_inv; 1/(6 g_s) kept as the worst case in values.
P2: U86 light = EDGE when the worst case (lifted + any_match at 1/(6 g_s)) is OUT, else IN.
