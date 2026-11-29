# PREREG D2510 — the four branches on one board, in one engine pass (locked before running)
Danny 07:06: "do as many steps as you can at once ... level playing field ... test them all beside each other ... lock them into our engine ... see what variance, balance and what we're missing;
if you immediately see something we're missing, add it and run it."
Branches (D2508, D2509): (a) S rolls, E_{3/2} gradient (v5); (b) U rolls, E_2 ratio (HELIX, lambda = 0.063298); (c) U rolls, E_2 gradient; (d) = (a)'s inflaton + D2509's brane sector.
All on the line x = 1/2 (ending at rho), canonical phi = ln y / sqrt2 for every branch (K = -ln(Im)), plateaus normalised to 1:
 (a),(d): V = (4/9) y^2 (d_y ln E(., 3/2))^2;  (c): V = (1/4) y^2 (d_y ln E(., 2))^2;  (b): V = e/(1 + e), e = lambda (E(., 2) - E(rho, 2)).
ENGINE RULE (field engine design: a fitter and an independent tester must agree, else the point is VOID):
 FITTER = slow-roll on a spline of V in u = ln y (eps, eta; N by quadrature; end at eps = 1); TESTER = the exact background equation in N (phi'' = -(3 - eps)(phi' + V_phi/V)), Hubble-flow n_s, r.
 A branch's n_s / r row is VOID unless |n_s(fit) - n_s(test)| < 1e-3 and |r(fit)/r(test) - 1| < 5% at N* = 50 and 55.
ROWS (same for all four):
 R1 untilted n_s, r at N* = 50, 55 + pulls vs CMB-SPA 0.9684 +- 0.0030 and SPA+DESI 0.9728 +- 0.0027 [computed].
 R2 ADDED (the gap I see at once: every branch misses n_s untilted and only (a) has a tilt): give EACH branch v5's own tilt form with ITS OWN function, V_t = V (1 + C (E_s - E_s(rho))),
    solve C (fitter) so n_s(N* = 55) = 0.9684, and report r and the tester's n_s there — r at matched n_s is the level comparison [FITTED, one parameter per branch, same rule for all].
 R3-R8 from the record (cited, not recomputed): R3 switch-on (D2454, D2468, D2481, D2509), R4 visible D-term (D2489, D2493, D2509), R5 function's origin (D2495, D2496, D2501), R6 SUSY of
    the visible branes singled out at rho (D2483), R7 control at rho (D2490, D2497), R8 three families (D2453 class / D2509 toy).
Scoring per row: PASS / OPEN / FAIL as listed in the script's table, fixed here; VARIANCE = spread of each numeric row across branches (which rows discriminate); MISSING = rows OPEN for every branch.
Disclosed expectation: R1 identical within ~3e-4 (HELIX); R2 needs a tiny C everywhere; (a)/(d) lead on rows R3, R5; (b) on R6.
One run. Script tools/field_engine/branch_board_d2510.py.
