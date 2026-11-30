# PREREG C157 — supernova systematics swap (G36), locked before fitting
Date 2026-11-30. song.py fits (LCDM, w0waCDM, thread_field) rerun with the SN family swapped from Pantheon+ (1580 Hubble-flow SNe, STAT+SYS)
to DES-SN5YR Dovekie recalibration (github des-science/DES-SN5YR, 4_DISTANCES_COVMAT: DES-Dovekie_HD.csv + STAT+SYS.npz inverse covariance, all zHD > 0),
same analytic offset marginalisation. Lensing notes updated at the same time: DES Y3 -> DES Y6 (0.789 +- 0.012, as the registry, C154), stated as a second change.
Reported (no light changes from this run): w0, wa and errors; Delta chi2 (w0waCDM - LCDM); thread best amp; H0 without H0 notes and its SH0ES tension.
Verdict rule: the w0wa preference is SN-ROBUST if |w0 + 1| / sigma(w0) changes by < 1 between the two SN sets; otherwise SN-DEPENDENT (the dark-energy evidence rests on one SN calibration).
Control: the Pantheon+ rerun with the new lensing note must reproduce the C132 LCDM chi2 to within the lensing change (one note).
