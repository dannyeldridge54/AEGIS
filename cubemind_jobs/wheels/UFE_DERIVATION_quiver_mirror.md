# The UFE as derived on the Potter's Wheel — candidate `quiver_mirror`
Generated 2026-12-01 20:54 by equation.py from the live wheel. Lights: **{'IN': 131, 'EDGE': 6, 'OUT': 5}**.

## 0. The frame (sources -> master -> strings -> lenses -> collection)
One geometry (Calabi-Yau orientifold, LVS), one visible quiver of D3-branes at a singularity, a mirror dark wall across the orientifold flip, one inflaton plateau whose late copy is the dark-energy thread. 66 master choices; everything else flows along strings and is scored by 145 lenses against 129 registry anchors plus 1645 cosmological notes.

## 1. Geometry (DERIVED from the host)
- Host `adf9c88ce30c:x1`: chi_eff = 72, D3 room 264, O7 spin 0, isolated O3 1, shrinkable del Pezzo point 1.
- Visible quiver: D7 flavour branes needed 12 (of 4404 anomaly-free tadpole solutions); room left 240.
- dP3 18-field quiver and its superpotential derived (C122, C137): unique tiling; cubic Yukawas give (0, M, M) per sector.

## 2. Scales (strings)
- string scale M_s [GeV]: **1.441e+15** [string]
- visible breaking scale M_PS [GeV]: **7.749e+12** [string]
- unified alpha^-1: **41.3** [string]
- volume (string units): **7.894e+04** [string]
- gravitino m_3/2 [GeV]: **4.421e+13** [string]
- inflation scale H_inf [GeV]: **5.513e+11** [string]
- reheating T_rh [GeV]: **1.884e+07** [string]
- tensor ratio r: **4.87e-06** [string]
- soft (superpartner) scale m_3/2 Vol^-p: **2.78e+09 GeV** (p = 0.858, chosen, compass band 0.63-0.75)
- LVS closure: g_s = 0.12082465578591517 closes the host's chi with Vol (U45 IN); W0 = 20.66900572596758 (band 10-11.4).

## 3. Particles
- 3 families from the quiver; Higgs from the quiver; proton protected (U23 IN); superpartners heavy -> SM values for g-2, EDMs, mu->e gamma (U43 IN).
- Flavour (fermion wheel, PREREG C114): dP1 structure + one first-family term: chi2 181 over 15 anchors with k = 11 -> up/down/lepton masses OUT, CKM EDGE. The cubic superpotential at every del Pezzo point leaves (0, M, M); the hierarchy needs quartic terms (G48), leptons from D7 states (G49).
- Neutrinos (inverse seesaw): m3 = 0.0781 eV, sum 0.0867 eV (U40 IN, oscillation scale IN).

## 4. The dark wall (mirror across the flip)
- Dilations (chosen, compass-pinned): d_p = None, d_e = None, d_alpha = None, xi = 0.2; kappa from gravity = 0.000886.
- Laces: Higgs 1e-06 (<= 2.8e-6), neutrino theta^2 1e-20 (<= 3.6e-20), photon eps 1e-12. Lenses: dark_amount IN, gravity_omega_m IN, lensing_S8_DES IN, lensing_S8_Planck IN, lensing_S8_KiDS IN, dark_condensation IN, self_interaction IN, lace_photon_eps IN, lace_Higgs IN, lace_neutrino IN

## 5. Cosmology (the song, 1645 notes)
- LCDM chi2 1443.5; w0waCDM 1439.6 (w0 -0.949 +- 0.046, wa -0.31 +- 0.18); AIC tie, BIC prefers LCDM.
- H0 without H0 notes 68.05 +- 0.54: SH0ES tension 4.3 sigma.
- The reverse thread as a field: best starting height 1.2e-05 (cosmological-constant end), amp <= ~0.13 (sound wall); SN+DESI pull toward thawing, CMB+H0 push back.
- Inflation: r = 4.9e-06 (monopoles need <= 1.1e-4, N_eff wall 4.9e-6); reheating 1.88e+07 GeV derived from the inflaton decay (kappa assumed 1).

## 6. The ledger (what is chosen vs derived)
- **master** (66): AD_flat_n, W0, beta_dtheta, ckm12_gst, dD_nu, dark_mismatch, dark_photon_plasma, dark_seed_3vol, eps_D, eps_centre, fermion_model, flavour_vev, g_s, hid_balance, kappa_decay, knob_B, knob_Li7, knob_M1, knob_MN3, knob_OmegaL, knob_S8, knob_W0flux, knob_beta, knob_branch, knob_btau, knob_ckm12, knob_ckm13, knob_ckm23, knob_ckmd, knob_eps_down, knob_eps_lepton, knob_eps_up, knob_hid, knob_mgD, knob_n_dark, knob_nuCP, knob_pmns12, knob_pmns13, knob_pmns23, knob_q_down, knob_q_lepton, knob_q_up, knob_w0, knob_wa, knob_zD, knob_zGM, lamHD, lepton_circulant, loop_a, loop_lambda, loop_selfconsistent, mp_scale, mu_ratio, mu_sign, mu_tau_mirror, nH_quiver, nu1_cubic_Ms, p, r, sfermion_channel, tanb_in, theta2_D, theta_a, thread_amp, winding_running, xi_D
- **assumption** (4): beta_calibrated, cS, c_H, c_tree
- **inherited** (3): soft_corr_sign, strings_scale, whitney_flux_ok
- **geometry** (20): NY_d, NY_u, N_O3, Y_massless_clean, bulk_min, d7_tadpole_eff, dPn_available, fS_fold_over_v6, fold_O7_spin, fold_h21m, fold_room_whitney, higgs_genus, higgs_parity, ps_baryon_protected, ps_vectorlike, quiver_singlets, thread_on_visible, visible_local, visible_mode, yukawa_points
- **string** (74): AD_tuning_P, H_INF, LamD_ratio, M_PS, M_s_in, Omega_mono_in, T_rh, Vol, W0, W0_explicit, W0_m, alphaEM_inv_MZ, alpha_G_inv, chi, coupled_dphi, dD_a, dD_e, dD_h, dD_p, dN_axion, dN_base, d_a4_aL, fold_tadpole, gs_m, infl_As, infl_ns, kappa_D, knob_B, knob_EWSB, knob_Li7, knob_M1, knob_NO3, knob_OmegaL, knob_S8, knob_W0flux, knob_beta, knob_btau, knob_ckm12, knob_ckm13, knob_ckm23, knob_ckmd, knob_eps_down, knob_eps_lepton, knob_eps_up, knob_hid, knob_mgD, knob_n_dark, knob_nuCP, knob_pmns12, knob_pmns13, knob_pmns23, knob_q_down, knob_q_lepton, knob_q_up, knob_zD, knob_zGM, m32, mnu1_pred_eV, nu_m2_knob, nu_m3_knob, ps_coupling_match, ps_first_order, ps_restored, psi_massive, r_infl, room_left, rotation_mechanism, seq_power, thread_static, visible_p, w0_thread, wa_thread, xi_D, yt_hi
- **registry** (4): alpha_s_in, m_h, m_t, wino_target_lo
- Compass bands (C139): W0 9.21..23.2; g_s 0.1..0.146; thread_amp 1e-06..0.0943; p 0.809..0.896; dark_mismatch 0.00133..0.00999; lamHD 1e-09..0.000433; theta2_D 1e-25..3.99e-20

## 7. What is still OUT / EDGE
- U36:matter_asymmetry: OUT
- U39:r_prediction: EDGE
- U39:lvs_barrier: EDGE
- U63:scalar_axion: EDGE
- U55:knob_up: OUT
- U55:knob_down: OUT
- U55:knob_lepton: OUT
- U42:nu_CP: EDGE
- U42:up_masses: OUT
- U42:down_masses: OUT
- U42:lepton_masses: OUT
- U42:nu_split: OUT
- U29:breaking_during_inflation: EDGE
- U76:cmb_spectra: EDGE

## 8. Referee gates: 103 closed of 149 lenses (sourced, locked, controlled, derived, independent, ladder, lit)

## 9. Open gaps: 173 (register 158 + deep 15); full list in gaps_quiver_mirror.json. Locked forward predictions: PREREG C133 (P1-P10).

## 10. Derived numbers reported (no lens scores them directly)
- d_a4_aL: 0.007999
- visible_budget: 12
- walls: 2
- vD_ratio: 1.13e+07
- m_inflaton: 4.774e+11
- T_max: 9.877e+10
- ps_restored: 0
- y_nu1: 0.7801
- mnu1_pred_eV: 1.395e-06
- AD_delta_needed: 310.2
- mnu1_AD_max_eV: 4.498e-09
- M_X_run: 9.441e+15
- coupled_beta: 0

## 11. Containers (fit windows measured by turning the knobs; a derivation must land inside)
- knob_tauY: window None [n/a] from not a gap on this candidate (the knob moves no lens); goalpost G33
- knob_branch: window [1e-06, 0.003978684474038423] [open] from lungs C166 (centre-out breath, both ways); goalpost G27
- knob_MN3: window [2145083579272.7625, 1e+17] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_cpAD: window [0.9557176132461008, 1.0] [open] from knob fit C162 (rolled with its group held at data centres); goalpost G24
- knob_eps_up: window [0.0001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_eps_down: window [0.0001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_eps_lepton: window [0.0001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_up: window [0.1, 3.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_down: window [0.1, 3.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_lepton: window [0.1, 3.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_MN2: window [13424469589348.213, 15596740779572.898] [open] from knob fit C162 (rolled with its group held at data centres); goalpost G49
- knob_btau: window [1.221427313220187, 2.2012210972663047] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckm12: window [0.1811000927739598, 0.26846153932298883] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckm23: window [0.03359919376187007, 0.05003858348917294] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckm13: window [0.0029733909161607187, 0.004420794598919987] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckmd: window [0.13945901803348112, 2.129597141434769] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_pmns12: window [0.24812499999999998, 0.36417187500000003] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_pmns13: window [0.017665051567963885, 0.026311847330199582] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_pmns23: window [0.462359375, 0.65634375] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_nuCP: window [1.0, 359.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_n_dark: window [0.0019226982579441483, 0.014077020471613709] [open] from lungs C166 (centre-out breath, both ways); goalpost G57
- knob_Li7: window [2.405999722516165, 5.593985729935206] [open] from lungs C166 (centre-out breath, both ways); goalpost G58
- knob_OmegaL: window [0.6701005859375, 0.6992998046874999] [open] from lungs C166 (centre-out breath, both ways); goalpost G45
- knob_S8: window [0.022858825057609635, 0.031183078761859388] [open] from lungs C166 (centre-out breath, both ways); goalpost G22
- knob_beta: window [0.16300362610305158, 0.3909920875675212] [open] from lungs C166 (centre-out breath, both ways); goalpost G59
- knob_W0flux: window [0.5, 1.0] [open] from knob fit C162 (rolled with its group held at data centres); goalpost G26
- knob_NO3: window None [n/a] from not a gap on this candidate (the knob moves no lens); goalpost G60
- knob_EWSB: window [1e-12, 9.110270035699162e-06] [open] from knob fit C162 (rolled with its group held at data centres); goalpost G44
- knob_M1: window None [empty] from EMPTY: no value of the knob lights its lens; goalpost G24
- knob_hid: window [0.001, 0.07701363150520178] [open] from lungs C166 (centre-out breath, both ways); goalpost G61
- knob_w0: window [-0.8416666666666668, -0.7333333333333334] [open] from lungs C166 (centre-out breath, both ways); goalpost G62
- knob_wa: window [-1.0, -0.5] [open] from lungs C166 (centre-out breath, both ways); goalpost G62
- knob_dark_sign: window [1.0, 1.0] [open] from knob fit C162 (rolled with its group held at data centres); goalpost G27
- knob_zGM: window [4.108527937423653, 10.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G63
- knob_zD: window [0.001, 0.08163333800981713] [open] from lungs C166 (centre-out breath, both ways); goalpost G27
- knob_B: window [7.115772151511247e-16, 9.934858373986664e-10] [open] from lungs C166 (centre-out breath, both ways); goalpost G64
- knob_mgD: window [2.464060352517285e-15, 0.1] [open] from lungs C166 (centre-out breath, both ways); goalpost G65
- knob_kappa: window None [open] from none yet; goalpost G-new