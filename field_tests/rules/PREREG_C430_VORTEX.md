# PREREG C430 VORTEX - lens test: do the board's patterns spiral out from the lead? (LENS track, never PASS; written before running)
Data: LANDSCAPE rows (48 flux vacua x 2 dark contents x 5 dark scales, tier DERIVED as now on the board); per vacuum the best (min) OUT count.
Centre: the lead (W0 3.789, g_s 0.1065). Coordinates: x = log10(Vol/Vol_lead)/sd, y = (g_s - g_s_lead)/sd (standardised over the 48 vacua); r, theta.
Models: M0 radial OUT = a + b r. M1 log-spiral OUT = a + b r + c cos(theta - k ln r) + d sin(theta - k ln r), k on a grid -6..6 (step 0.25, k = 0 = pure angular).
Statistic: best Delta SSR of M1 over M0 (over k). Null: shuffle theta among vacua 2000 times (keeps r), same best-k search. Report p.
Also: scale ladder (P1) - fit ln(scale) vs rung index for the rung-2/3/4 board scales; constant step = log spiral in (ln scale, angle = rung) by construction of LVS (reported as STRUCTURAL, not as a vortex result).
Verdict labels: LENS-SPIRAL if p < 0.01, LENS-HINT if p < 0.05, LENS-NULL otherwise. Trials: 25 k values (inside the max) + this is the 2nd vortex test (L1 was p 0.08).
