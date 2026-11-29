# PREREG D2405 — the size's mass along the valley of F' — locked 29 Nov 2026 01:46Z, before any run

**Quantity.** At the valley position t0 (G = d_t ln E + 1/2 = 0), F'_tt = (8/3)(d_t^2 ln E)^2 exactly. With the metric of D2399 (g^tt = 6) the size's mass-squared is 6 F'_tt V_top, and the expansion rate squared is F V_top / 3, so
  m^2/H^2 = 18 F'_tt / F  along the valley (F = the single-field value there), and at the knots (F = 0) the comparison is to the INFLATION rate: m^2/H_inf^2 = 18 F'_tt.
**Points.** Knots rho and i (c = 0 and c = 5); x = 0.3, y = 2, 5, 10, 30, 60 (c = 0). t0 found by bisection as in D2402; d_t^2 ln E by fourth-order central difference, step 0.02.
**Words fixed now.** HEAVY = ratio >= 1; LIGHT = ratio < 1; VERY LIGHT = ratio < 0.01.
**Disclosed by hand (from D2402's barriers: curvature ~ 2 x barrier / distance^2).** Knots: about 0.09, ratio about 1.7 (c = 0). y = 60: about 9e-7, ratio about 2e-5. So I expect HEAVY only near the knots, VERY LIGHT on the plateau. No number computed.
**One run.** tools/bridge/size_mass.py -> field_tests/results/d2405_size_mass.json.
