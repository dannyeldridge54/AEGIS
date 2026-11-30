# PREREG D2633 — RH ladder: tau sweep (R3b), pair-correlation fit (R2), geometry sweep (2026-11-29, Danny 19:47 "fit and sweep now")
## R3b tau sweep
Path: tau on the arc |tau| = 1 from rho (120 deg) to i (90 deg) at 7 points, then up the axis i*y for y in {1.0, 1.25, 1.5, 2.0, 3.0}. T = 40.
Compass per tau:
 - V1 = sign changes of Lambda on Re s = 1/2 (grid 0.05, t in [1, 40]);
 - V2 = the same at grid 0.025;
 - V3 = argument-principle count of ALL zeros in the rectangle 0.5-1.5 <= sigma <= 0.5+1.5, 1 <= t <= 40 (adaptive steps, total change in arg Lambda / 2 pi).
 Off-line zeros = V3 - median(V1, V2); they come in pairs (s, 1-s).
Engine: epstein.lam_v1 (Q in mpmath, D2631 fix), with V2 (Chowla-Selberg) as the spot-check at 5 random points per tau (|rel| <= 1e-8).
Result: the first tau along the path with off-line zeros > 0 (to T = 40), or NULL (all on the line to T = 40 for every tau).
## R2 pair correlation
Data: the 2000 zeta zeros, unfolded. Histogram of pair differences u in (0, 3) with bin widths 0.05 / 0.1 / 0.15 (the three compass vectors).
Model: Montgomery 1 - (sin pi u/pi u)^2, normalised to the pair count. PASS if chi2/dof <= 2 for all three.
 Contrast: Poisson (flat 1).
## Geometry sweep
Do the 11 zero heights of zeta x L(chi_-3) to t = 30, and the R1 spacing statistics, relate to the 773 CY shapes beyond chance?
 - Test G1: is the fraction of shapes whose chi, h11 or h21 equals round(zero height) above a shuffled-height null (500 draws of uniform heights in [1, 30])?
 - Report p-values. A hit needs p < 0.01 after a Bonferroni factor of 3.
