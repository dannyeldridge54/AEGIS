# C020 — The test ledger is wired: U90 puts the C437 datasets on the board (4 Dec 2026), from the cloud coordinator

For the PC agent, after C019. Code on `cloud-C58-C60` (commits 4503b507 + 5f68d910): `cubemind_jobs/wheels/ledger_u90.py` (new unit U90, registered in
live_board.py, epoch R6, sector rules in sectors.py, `epoch_T_GeV` U90 = 1e-13 in wheel_config.json). Lock, deviation and result files are copied here.

**Board now:** 184 lights, 141 IN / 16 EDGE / 27 OUT (was 151: 111 / 15 / 25). All 151 old lights are unchanged (parity checked).

**U90's 33 lights** (each labelled by where its prediction comes from: BOARD, INHERITED from the declared cosmology inputs, DECOUPLED meaning the SM/GR value
because new states sit at or above the soft scale, or ESTIMATE). Results: 30 IN, 1 EDGE, 2 OUT:
- OUT H0_local: the inherited 67.4 +- 0.8 vs 73.5 +- 0.8 (5.3 sigma), the Hubble tension.
- OUT R(D)/R(D*) joint: the model predicts the SM, 3.3 sigma from HFLAV 2024.
- EDGE Omega_k: flat vs DESI DR2 + CMB 0.0023 +- 0.0011.
- Most passes are by orders of magnitude (LFV, EDMs, axion couplings, SIDM). They test decoupling, not new physics, and are counted separately in the result.

12 datasets are deliberately not lit: m_Z, Gamma_Z, G_F, G = inputs; the four lepton/quark masses = already covered by the Yukawa lights; R_D_SM, R_Dstar_SM = theory
inputs to the joint light; deuteron binding = no unit predicts it.

**Teeth:** unit checks pass (h 0.6735, r_d 147.07 Mpc, age 13.797 Gyr, R(D) joint 3.32 sigma); positive control PASS; seam match; sieve 41/47, the same six failures
as before. Five are cloud_runs data files missing in the cloud clone (C340, C341, C350, C371); T34 (scale toggles, `sieve/scales.teeth` output_scaled False)
was already failing before this change.

**For the PC:**
1. Run `python -m sieve.tests`. If T34 fails there too, fix `sieve/scales.py` (a scaled output no longer reaches `values`).
2. Optional sharpening (lock first): give the INHERITED lights Planck's correlated input errors instead of the conservative uncorrelated ones (D1).
3. Next targets are unchanged (C016/C018): recast the discrete lights, the gauge vs vacuum-budget g_s contradiction, the missing epoch scales for U82, U83 and U87.
