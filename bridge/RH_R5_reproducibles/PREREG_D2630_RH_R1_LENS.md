# PREREG D2630 — Riemann ladder rung 1 (lens): zero-spacing statistics (2026-11-29)
Ladder (Danny 19:35; loop until finished): R1 lens, R2 fit, R3 derive (zeros of the Epstein zeta E(tau,s) as tau leaves rho), R4 rigorous zero count, R5 reproducibles.
No rung claims anything about a proof of RH.
R1 data: the first 2000 nontrivial zeros of zeta (mpmath.zetazero, 25 digits).
 Unfold with the smooth counting function N(t) = (t/2pi) ln(t/2pi e) + 7/8.
Statistic: nearest-neighbour spacings s, mean 1 after unfolding.
 Compare by KS distance and by log-likelihood per spacing to:
 (a) GUE, Wigner surmise p(s) = (32/pi^2) s^2 exp(-4 s^2/pi);
 (b) GOE, (pi/2) s exp(-pi s^2/4);
 (c) Poisson, exp(-s).
 Control: 200 synthetic Poisson sets of the same size through the same pipeline.
PASS (calibration of our lens on known mathematics, Odlyzko):
 - GUE is the best of the three by likelihood;
 - KS(GUE) < KS(Poisson);
 - the real zeros' small-spacing fraction (s < 0.25) is below the 1st percentile of the Poisson controls.
Fractal lens v2 (D2620a) on the unfolded spacing series: report only.
