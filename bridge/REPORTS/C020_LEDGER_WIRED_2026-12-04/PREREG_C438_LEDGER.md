# PREREG C438 LEDGER - wire the 45 datasets added in C437 into board lights (written 4 Dec 2026 ~09:35Z, before any scoring)
Danny 03:28 CT: "Do it" (wire the test ledger). One new unit U90 (module ledger_u90.py), status OPEN, epoch 4. Light rule unless stated: pull = |pred - data| /
sqrt(s_data^2 + s_theory^2): IN <= 2, EDGE <= 3, OUT > 3. Bound: IN if the prediction satisfies it, OUT if not (no EDGE for hard bounds unless stated).
Every light carries its SOURCE label: BOARD (a board value predicts it), INHERITED (from declared inputs omega_b, omega_m, Omega_L, T_cmb - the model takes the
background cosmology as input; the light tests that input set against newer data), DECOUPLED (the prediction is the SM/GR value because the model's new states sit
at or above the soft scale m_s = m32 Vol^-p or the modulus mass; the light tests that decoupling), ESTIMATE (standard order-of-magnitude formula, stated).
Lights (33), fixed now:
 INHERITED background (flat; Omega_m = 1 - Omega_L - Omega_r; h = sqrt(omega_m/Omega_m)):
  H0_CMB, H0_local, H0_CCHP (pulls on 100 h); Omega_m_DESI (pull); hrd_DESI: r_d by the Aubourg et al. 2015 fit
  r_d = 55.154 exp(-72.3 (omega_nu + 0.0006)^2) / (omega_cb^0.25351 omega_b^0.12807) Mpc, omega_nu = sum_mnu(board)/93.14, then h r_d (pull, s_theory 0.3 %);
  age: t0 = integral of the flat LCDM + radiation (N_eff 3.044) background (pull on age_Gyr); oldest_stars: IN if t0 >= stars - 2 sigma, else OUT.
 BOARD/ESTIMATE: Omega_k = 0 (inflation, N* ~ 50; |Omega_k| < 1e-4) pull; fNL: single-field slow roll |fNL| = (5/12)(1 - n_s) (n_s from the registry) pull.
 DECOUPLED flavour/precision (new-physics coefficient (m_W/m_s)^2, m_s from board):
  mu_3e, mu_e_conv_Au, tau_mu_gamma: predicted BR <= (m_W/m_s)^4 -> bound; d_mu <= e m_mu/(16 pi^2 m_s^2) -> bound; d_Hg: theta_QCD relaxed by the axion,
  CP-odd sources <= e m_q/(16 pi^2 m_s^2) -> bound;
  R(D), R(D*): prediction = SM average (HFLAV 2024 SM values as theory error); ONE joint light from the 2-dof chi^2 with corr -0.39, converted to Gaussian sigma
   by the p-value (IN <= 2, EDGE <= 3, OUT > 3); R_K: prediction 1.00 +- 0.01, pull;
  kappa_lambda: 1 (SM-like Higgs) vs [-1.2, 7.2] bound; Gamma_H: SM 4.1 MeV vs 3.2 (+2.4 -1.7) pull with the upper error.
 BOARD proton: tau_Knu_yr (U86 output) vs > 5.9e33 yr, the U86 convention (ratio >= 10 IN, >= 1 EDGE, < 1 OUT).
 BOARD/DECOUPLED gauge: Z' (extra D7/anomalous U(1)s get Stueckelberg masses ~ g M_s; predicted mass M_s(board)/sqrt(gs-scaled) >= M_s/10) vs > 5.1 TeV bound;
  dark photon: eps_D (board) vs 1e-3 bound; photon mass 0 (U(1)_EM unbroken) vs bound.
 ESTIMATE neutrino magnetic moment: mu_nu = 3.2e-19 mu_B (m_nu / eV), m_nu = sqrt(dm3l) (registry), vs both bounds.
 DECOUPLED gravity: lightest modulus m_modulus_GeV (board) -> Yukawa range hbar c / m; PPN gamma - 1 = 0 and Gdot/G = 0 if the range < 1 AU (pull on the data);
  graviton mass 0 vs bound.
 BOARD dark sector: fermi dwarfs: SM-photon annihilation of the model's DM suppressed by eps_D^2 (dark atoms annihilate into dark photons; axion stable) ->
  predicted sigma v <= eps_D^2 x 3e-26 vs bound; SIDM: max(sidm_cluster, sidm_cluster_ions) (board) vs 0.7 cm^2/g; WDM: the axion is cold (misalignment) -> IN;
  FDM: m_a_eV (board) vs > 2e-20 eV.
 BOARD axion: g_agamma_max (board) vs CAST 5.8e-11; g_ae <= m_e / f_a (board f_a, C_e <= 1) vs 1.6e-13.
NOT LIT (12): m_Z, Gamma_Z, G_F, G_newton = INPUT (scoring them would be circular); m_mu, m_tau, m_b, m_c = COVERED by the Yukawa lights; R_D_SM, R_Dstar_SM =
 theory inputs to the joint light; deuteron_BE = NO-PREDICTION (no unit computes nuclear binding); (count: 33 lights cover 31 data + the 4 R(D) entries -> 1 light).
TEETH (before scoring): h from Planck 2018 omega_m 0.143 and Omega_L 0.6847 = 0.6735 +- 0.001; the r_d fit gives 147.1 +- 0.5 Mpc at Planck 2018 values; age 13.80 +-
 0.03 Gyr at Planck values; the R(D) joint chi^2 reproduces the HFLAV ~3.3 sigma; on the full board every old light is unchanged (parity on all 151), U90 adds its lights,
 positive control PASS, and the sieve suite gives the same pass/fail set as before (41/47).
Labels: DECOUPLED and INHERITED passes test decoupling and the input set, not new physics; they are reported as their own counts, never folded into a 'derived' claim.
