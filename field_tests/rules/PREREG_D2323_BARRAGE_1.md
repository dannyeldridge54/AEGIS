# PREREG D2323 — Test barrage, run 1: everything scoreable with the data already on Danny's PC plus two small public tables (locked 28 Nov 2026 before running)
Danny 12:18/12:21: check the PC first, use our engines and test data, get it going. PC inventory (read-only, via the device link): ufe_data/packages/data holds
the full Cobaya data (Planck 2018, PR4 HiLLiPoP/LoLLiPoP, NPIPE CamSpec, ACT DR6, DESI DR1 and DR2 BAO, Pantheon, Pantheon+, DES-Y5, DES-Dovekie, Union3, JLA,
KiDS Legacy) and ufe_data/weave_pc/results holds 26 finished full-likelihood minimisations (hours each). Those RESULTS are used as a table; nothing is rerun.
Tables (hashes in field_tests/data/barrage/TABLES.sha256): pc_cosmology_results.json (six matched data sets); direct-detection limit curves LZ 2024,
XENONnT 2025, PandaX 2024 (public digitised curves, github cajohare/DirectDetectionPlots); PDG 2026 through the official `pdg` Python package (bundled database).
Model point: best fit of D2314 (C = 1.1e-6), three threshold options: none; fitted Btilde = -3.54; integer option "one extra doublet pair" Btilde = -3.27.
Checks and rules:
- R1 scoreboard: the 13 engine terms + m_tau against PDG 2026 (value and error read from the package) + sin^2(theta12) also against the PDG average (shadow).
  Report every pull, chi2 of the two-sided terms, limits satisfied.
- R2 cosmology (six matched sets): Delta chi2 = W - L and Delta AIC = Delta chi2 + 2 (one extra parameter); for CamSpec sets also C - L with + 4.
  Rule: thread PREFERRED on a set if Delta AIC < 0; report count out of 6, and W - C where available.
- R3 direct detection at m_X = 12.811 GeV: log-log interpolation of each curve; strongest limit; consistency rule: LZ 2024 within a factor 1.5 of the
  1.3e-47 cm^2 used in D1688 (else D1688's ceilings are corrected). Updated dark-photon mixing ceilings: eps_max scales as sqrt(sigma_limit):
  D1688 values 3.5e-9 (0.3 GeV), 3.9e-8 (1 GeV), 9.7e-7 (5 GeV) rescaled by sqrt(sigma_strongest/1.3e-47).
- R4 summary: number of two-sided terms within 1 and 2 sigma, number of limits satisfied, dial count 12, for each threshold option.
One run: tools/bridge/barrage.py -> field_tests/results/d2323_barrage_1.json. Fixes only via DEVIATIONS. Not covered in run 1 (no table yet): dark-photon
exclusion curves, the neutrino global fit with correlations, gravity-test rows (verdicts only).
