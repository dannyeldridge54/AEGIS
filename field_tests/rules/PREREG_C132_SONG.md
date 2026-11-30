# PREREG C132 — the cosmic song: every late-universe note + the standard tests (locked before scoring)
Engine cubemind_jobs/wheels/song.py. Parameters: w0, wa, omega_m (= omega_cb + omega_nu), omega_b, h; SN absolute magnitude marginalised analytically.
Notes (families):
 SN      Pantheon+ (GitHub DataRelease), Hubble-flow sample zHD > 0.01 (calibrators excluded), m_b_corr with the full STAT+SYS covariance, M marginalised.
 CMB     Planck 2018 distance priors, wCDM block (Chen-Huang-Wang 1808.05724 Table I): R 1.7493 +- 0.00465, l_A 301.462 +- 0.0895, omega_b 0.02239 +- 0.00015,
         correlations (R,lA) 0.47, (R,wb) -0.66, (lA,wb) -0.34. z* from the Hu-Sugiyama fit; r_s by integration (omega_gamma 2.469e-5).
 DESI    DR2 BAO 13 numbers with r_MH (2503.14738 Table 4); r_d from the Aubourg fit.
 CC      33 cosmic chronometers (A&A 2024).
 GROWTH  12 f sigma8 (C129 set), sigma8 normalised at z = 1000 to Planck LCDM.
 LENSING S8 = sigma8 (Omega_m/0.3)^0.5 from the growth: DES Y3 0.776 +- 0.017; KiDS-Legacy 0.815 +- 0.0185.
 H0      SH0ES 73.04 +- 1.04 (Riess 2022); CCHP JWST 69.96 +- 1.53 (Freedman 2024) - reported as notes, also shown with them dropped.
Models: LCDM (k = 3: omega_m, omega_b, h), w0waCDM (k = 5), the inherited thread (w0 -0.789, wa -0.355 fixed, k = 3).
Tests: best fits; Laplace (Hessian) 1-sigma errors; AIC = chi2 + 2k, BIC = chi2 + k ln N; leave-one-family-out refits of w0waCDM;
 injection-recovery: 5 mock skies from the w0waCDM best fit with each family's own errors (SN with its covariance), refit, report (fit - truth)/sigma;
 H0 tension readout (SH0ES vs the fit without H0 notes). Neutrino mass: Sigma m_nu fixed 0.06 eV; the DESI DR2 w0wa limit 0.16 eV is recorded for U4.
