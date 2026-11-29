# PREREG D2492 — the SU(2) D-term on the E_2 (U-inflaton) plateau, single-field slow roll (locked before running)
Model: V(y) = 1 - c2 / y^3 (c2 = 5.2337, D2372; asymptotic plateau law of the s = 2 member) + A theta(y)^2, canonical phi = ln y / sqrt2 (K = -ln(U + Ubar)), theta from D2483's
angle (b = 1/2, varrho = sqrt3 y / 2) for the cycle (4,-2,6,-3) (k = 1/sqrt3, the best of D2489). A = (1/(4 pi alpha)) M_s^4 / (8 pi^2 V_inf) with V_inf = (3 pi^2/2) A_s r_c M_P^4 from
the CONTROL's own r_c at N* = 50 (A_s = 2.1e-9, M_P = 2.435e18 GeV). Slow-roll: eps = (1/2)(V'/V)^2, eta = V''/V in phi; end at eps = 1; N by quadrature; n_s = 1 - 6 eps + 2 eta, r = 16 eps.
Cases: (i) M_s = 6.8e15 GeV, 1/alpha = 28.9 (v4 data-fixed, D2488); (ii) M_s = 4.0e15 GeV, 1/alpha = 28.9.
Rule (as D2437/D2454/D2487): SAFE if |n_s shift| < 0.0015 and |r shift| < 10% vs control at N* = 50 and 55; else UNSAFE.
Disclosed expectation (D2491 estimate: slope ratios ~0.23 and ~0.025): (i) UNSAFE, (ii) SAFE.
Caveat in advance: asymptotic plateau law, single field, no copy/racetrack, angle formula a reading — this tests the D2491 estimate, not v4 as a whole.
One run. Script tools/bridge/e2dterm_d2492.py.
