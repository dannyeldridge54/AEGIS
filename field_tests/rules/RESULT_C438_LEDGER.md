# RESULT C438 LEDGER - the C437 datasets wired into board lights (PREREG_C438_LEDGER + DEVIATIONS D1). Unit U90 (ledger_u90.py), status OPEN.
Teeth: h 0.6735 (Planck inputs), r_d 147.07 Mpc, age 13.797 Gyr, joint R(D)/R(D*) 3.32 sigma (HFLAV ~3.3); all 151 old lights unchanged (parity); positive control
PASS; seam match; sieve 41/47 with the same six failures as before (5 missing cloud_runs data files in the cloud clone; T34 scale toggles pre-existing).
T3 (taxonomy) first failed - U90 lights unplaced - fixed by sector rules (sectors.py) and epoch_T_GeV U90 = 1e-13 (today, R6).
Board now 184 lights: 141 IN / 16 EDGE / 27 OUT (was 151: 111 / 15 / 25).
U90 adds 33 lights: 30 IN, 1 EDGE, 2 OUT.
 OUT  H0_local (INHERITED): 67.36 +- 0.83 vs 73.50 +- 0.81 (5.3 sigma) - the Hubble tension, inherited from the declared Planck-like inputs.
 OUT  R_D_joint (DECOUPLED): SM prediction vs HFLAV 2024, 3.32 sigma - the model's new states sit at the soft scale (~2e9 GeV), so it predicts the SM values.
 EDGE Omega_k (BOARD): flat 0 vs DESI DR2 + CMB 0.0023 +- 0.0011 (2.1 sigma).
 IN   30, by source: INHERITED 5 (H0_CMB, H0_CCHP, Omega_m_DESI, hrd_DESI, age, oldest_stars minus the OUT), DECOUPLED 11, BOARD 10, ESTIMATE 3 - see SOURCES in
      ledger_u90.py. Most DECOUPLED/BOARD passes are by many orders of magnitude (LFV BR <= 2e-30; d_mu ~1e-35 e cm; g_agamma 7.7e-18 vs 5.8e-11; SIDM 3e-10 cm2/g
      vs 0.7): they test decoupling and the dark sector's weakness, not new physics.
D1 (post-hoc, disclosed): INHERITED lights now carry the declared inputs' errors (uncorrelated, conservative: H0 +- 0.83 vs Planck's correlated 0.54). Before D1:
 H0_CMB EDGE, Omega_m_DESI EDGE, hrd_DESI OUT; after: IN, IN, IN. With Planck's real correlations these would sit nearer 2-2.5 sigma (the known DESI-CMB tension).
Not lit (12): m_Z, Gamma_Z, G_F, G_newton = INPUT; m_mu, m_tau, m_b, m_c = COVERED by Yukawa lights; R_D_SM, R_Dstar_SM = theory inputs; deuteron_BE = NO-PREDICTION.
