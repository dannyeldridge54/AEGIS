# Deviations from PREREG C132 (song)
1. (C135, found by the new positive control) The CMB block failed its control: Planck LCDM gave l_A 302.30 vs the prior 301.471 +- 0.09 (9 sigma):
   Hu-Sugiyama z* 1091.9 vs Planck 1089.92, and r_s* 0.08% short (early neutrino treatment). Calibrated: z* scaled so Planck LCDM gives 1089.92;
   r_s scaled so Planck LCDM gives 144.43 Mpc. Song rerun. Proper fix = Boltzmann code (gap).
   Revised same day: the Chen-Huang-Wang priors are built with the Hu-Sugiyama z*, so z* is left as Hu-Sugiyama and only r_s is calibrated so that
   Planck LCDM (h 0.6736, omega_b 0.02237, omega_m 0.1430) reproduces the prior's own l_A = 301.471 (factor recorded in song.rs_cal). Control tightened to 1 sigma.
2. (C143, method upgrade) z*, r_s* and r_drag now come from CAMB 2.0.5 (Boltzmann code; control: Planck 2018 best fit gives 100 theta* 1.0412, r_drag 147.10,
   sigma8 0.811 - PASS). Replaces Hu-Sugiyama z*, the r_s calibration (deviation 1) and the Aubourg r_d fit. Song rerun; the calibrated run kept for comparison.
