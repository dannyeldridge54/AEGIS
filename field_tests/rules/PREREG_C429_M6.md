# PREREG C429 M6 - flavour texture with the radiative light family and the volume-fixed blow-up (written 3 Dec 2026 20:24Z, before fitting)
M5 (dP1 texture, blow-up r free, Y_e = Y_d, 11 effective params) fails: chi^2 181 for 4 dof. M6 keeps M5's structure but
 (a) fixes the blow-up split r = Vol^-1/2 = 6.74e4^-1/2 = 0.003852 (C149 range 0.004-0.02; hypothesis H-rVol), and
 (b) adds the radiative first-family masses (agent RADFLAV loop, hep-ph/9902443): Y_f[0,0] += a_f * Vol^-1/2 * y_f,3 for f = u, d, e separately (a_f real, O(1)),
     which also breaks Y_e = Y_d only in the first family.
Parameters: M5's 15 minus r plus a_u, a_d, a_e = 17 (effective 13, dof 2). Same 15 anchors, same fit (Nelder-Mead, 64 seeds, seed 1).
Verdict: PASS if chi^2/dof <= 2 AND every a_f in [1/10, 10] (O(1)); EDGE if chi^2 < 50; else FAIL. Also reported with r free (M6r) for comparison.
A PASS is a fit with 2 dof - labelled NATURAL-O(1) at best, never DERIVED.
