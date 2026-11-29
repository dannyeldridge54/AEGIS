# PREREG D2537 — Set 4 (V4 + V5): the tilt as the alpha'^3 Kaehler factor, sized by the same volume that sets the string scale
Locked 29 Nov 2026 before computing. Record first: row B6 already says the tilt "needs chi > 0 and volume 1e4-3e5"; line 14747 has BBHL with the
Green-Gutperle completion xi(tau) ~ E(tau,3/2). This set turns that into one consistency number.
Formulas (standard, from memory, flagged): K = -2 ln(Vol + xi/2), xi(tau) = -chi E(tau,3/2)/(4 (2 pi)^3) (since zeta(3) g_s^{-3/2} = E/2 at leading order);
e^K multiplies the plateau by (1 - xi/Vol) = 1 + chi E/(4 (2 pi)^3 Vol)  ->  C = chi / (4 (2 pi)^3 Vol).
String scale (KKLT/LVS convention, from memory): M_s = g_s^{1/4} M_P / sqrt(4 pi Vol), M_P = 2.435e18 GeV.
Inputs: C = 3.4e-7 (D2510) to 1.25e-6 (engine); M_s = 6.6-7.0e15 GeV (D2528); g_s = 1/Im rho = 1.1547 (end of roll), and g_s = 0.2-1.1547 as a range.
Compute: Vol from M_s; then chi = 4 (2 pi)^3 Vol C.
Verdict: CONSISTENT if the implied chi range at g_s = 1.1547 contains a positive even integer with chi <= 500 AND Vol lies inside B6's 1e4-3e5;
TENSION otherwise. No retuning.
