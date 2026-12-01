# The UFE as derived on the Potter's Wheel — candidate `quiver_mirror`
Generated 2026-12-01 06:53 by equation.py from the live wheel. Lights: **{'IN': 86, 'EDGE': 10, 'OUT': 38}**.

## 0. The frame (sources -> master -> strings -> lenses -> collection)
One geometry (Calabi-Yau orientifold, LVS), one visible quiver of D3-branes at a singularity, a mirror dark wall across the orientifold flip, one inflaton plateau whose late copy is the dark-energy thread. 21 master choices; everything else flows along strings and is scored by 139 lenses against 108 registry anchors plus 1645 cosmological notes.

## 1. Geometry (DERIVED from the host)
- Host `adf9c88ce30c:x1`: chi_eff = 72, D3 room 264, O7 spin 0, isolated O3 1, shrinkable del Pezzo point 1.
- Visible quiver: D7 flavour branes needed 12 (of 4404 anomaly-free tadpole solutions); room left 240.
- dP3 18-field quiver and its superpotential derived (C122, C137): unique tiling; cubic Yukawas give (0, M, M) per sector.

## 2. Scales (strings)
- string scale M_s [GeV]: **9.441e+15** [string]
- visible breaking scale M_PS [GeV]: **7.749e+12** [string]
- unified alpha^-1: **41.3** [string]
- volume (string units): **1834** [string]
- gravitino m_3/2 [GeV]: **9.199e+14** [string]
- inflation scale H_inf [GeV]: **5.47e+11** [string]
- reheating T_rh [GeV]: **1.862e+07** [string]
- tensor ratio r: **4.87e-06** [string]
- soft (superpartner) scale m_3/2 Vol^-p: **3.28e+12 GeV** (p = 0.75, chosen, compass band 0.63-0.75)
- LVS closure: g_s = 0.12006688592959408 closes the host's chi with Vol (U45 EDGE); W0 = 10.026646925176768 (band 10-11.4).

## 3. Particles
- 3 families from the quiver; Higgs from the quiver; proton protected (U23 IN); superpartners heavy -> SM values for g-2, EDMs, mu->e gamma (U43 IN).
- Flavour (fermion wheel, PREREG C114): dP1 structure + one first-family term: chi2 181 over 15 anchors with k = 11 -> up/down/lepton masses OUT, CKM EDGE. The cubic superpotential at every del Pezzo point leaves (0, M, M); the hierarchy needs quartic terms (G48), leptons from D7 states (G49).
- Neutrinos (inverse seesaw): m3 = 10.6551 eV, sum 10.6638 eV (U40 EDGE, oscillation scale OUT).

## 4. The dark wall (mirror across the flip)
- Dilations (chosen, compass-pinned): d_p = None, d_e = None, d_alpha = None, xi = 0.2; kappa from gravity = 4.14e-08.
- Laces: Higgs 1e-06 (<= 2.8e-6), neutrino theta^2 1e-20 (<= 3.6e-20), photon eps 1e-12. Lenses: dark_amount IN, gravity_omega_m IN, lensing_S8_DES OUT, lensing_S8_Planck IN, extra_radiation OUT, dark_condensation IN, self_interaction IN, lace_photon_eps IN, lace_Higgs IN, lace_neutrino IN

## 5. Cosmology (the song, 1645 notes)
- LCDM chi2 1443.5; w0waCDM 1439.6 (w0 -0.949 +- 0.046, wa -0.31 +- 0.19); AIC tie, BIC prefers LCDM.
- H0 without H0 notes 68.05 +- 0.54: SH0ES tension 4.3 sigma.
- The reverse thread as a field: best starting height 1.2e-05 (cosmological-constant end), amp <= ~0.13 (sound wall); SN+DESI pull toward thawing, CMB+H0 push back.
- Inflation: r = 4.9e-06 (monopoles need <= 1.1e-4, N_eff wall 4.9e-6); reheating 1.86e+07 GeV derived from the inflaton decay (kappa assumed 1).

## 6. The ledger (what is chosen vs derived)
- **master** (21): AD_flat_n, W0, beta_dtheta, dD_nu, dark_mismatch, eps_D, eps_centre, fermion_model, g_s, kappa_decay, lamHD, mu_ratio, mu_sign, nu1_cubic_Ms, p, r, tanb_in, theta2_D, theta_a, thread_amp, xi_D
- **assumption** (4): beta_calibrated, cS, c_H, c_tree
- **inherited** (3): soft_corr_sign, strings_scale, whitney_flux_ok
- **geometry** (20): NY_d, NY_u, N_O3, Y_massless_clean, bulk_min, d7_tadpole_eff, dPn_available, fS_fold_over_v6, fold_O7_spin, fold_h21m, fold_room_whitney, higgs_genus, higgs_parity, ps_baryon_protected, ps_vectorlike, quiver_singlets, thread_on_visible, visible_local, visible_mode, yukawa_points
- **string** (72): AD_tuning_P, H_INF, LamD_ratio, M_PS, M_s_in, Omega_mono_in, T_rh, Vol, W0, W0_explicit, W0_m, alphaEM_inv_MZ, alpha_G_inv, chi, dD_a, dD_e, dD_h, dD_p, dN_axion, dN_base, d_a4_aL, fold_tadpole, gs_m, infl_As, infl_ns, kappa_D, knob_B, knob_EWSB, knob_Li7, knob_M1, knob_NO3, knob_OmegaL, knob_S8, knob_W0flux, knob_beta, knob_btau, knob_ckm12, knob_ckm13, knob_ckm23, knob_ckmd, knob_eps_down, knob_eps_lepton, knob_eps_up, knob_hid, knob_mgD, knob_n_dark, knob_nuCP, knob_pmns12, knob_pmns13, knob_pmns23, knob_q_down, knob_q_lepton, knob_q_up, knob_zD, knob_zGM, m32, mnu1_pred_eV, nu_m2_knob, nu_m3_knob, ps_coupling_match, ps_first_order, ps_restored, psi_massive, r_infl, room_left, rotation_mechanism, seq_power, thread_static, visible_p, w0_thread, wa_thread, yt_hi
- **registry** (4): alpha_s_in, m_h, m_t, wino_target_lo
- Compass bands (C139): W0 0.211..0.229; thread_amp 1e-06..0.0943; p 1.31..1.43; dark_mismatch 8.97e-07..6.55e-06; lamHD 1e-09..5.97e-06; theta2_D 1e-25..3.99e-20; g_s 0.05..0.183

## 7. What is still OUT / EDGE
- U36:birefringence: EDGE
- U36:W0_explicit: EDGE
- U36:matter_asymmetry: OUT
- U36:asymmetry_tuning: OUT
- U38:soft_scale: OUT
- U40:nu_inverse: EDGE
- U40:nu_osc_scale: OUT
- U43:neutron_lifetime_beam: EDGE
- U44:BBN_elements_Li7H: OUT
- U44:dark_energy_Omega_Lambda: EDGE
- U45:LVS_closure: EDGE
- U48:lensing_S8_DES: OUT
- U48:extra_radiation: OUT
- U50:sound: EDGE
- U58:drift: OUT
- U59:coupled: OUT
- U60:moduli_axionDR: OUT
- U60:moduli_split: OUT
- U60:moduli_last: OUT
- U61:IGMF: OUT
- U62:desi_dark_energy: OUT
- U65:blowup_cobe: OUT
- U65:blowup_ns: EDGE
- U63:scalar_axion: OUT
- U63:scalar_dark_energy: OUT
- U55:knob_up: EDGE
- U55:knob_down: EDGE
- U55:knob_lepton: EDGE
- U57:cores: OUT
- U57:plasma: OUT
- U57:cores_ions: OUT
- U42:up_masses: OUT
- U42:down_masses: OUT
- U42:lepton_masses: OUT
- U42:CKM: EDGE
- U42:nu_split: OUT
- U42:PMNS: OUT
- U41:leptogenesis: EDGE
- U29:breaking_during_inflation: EDGE
- U4:alpha_s: OUT
- U4:n_s: OUT
- U4:r: OUT
- U4:running: OUT
- U4:dNeff: OUT
- U4:alpha_drift: OUT
- U4:sum_mnu: OUT
- U4:delta_CP: OUT
- U4:m_bb: OUT
- U4:Yp: OUT
- U4:DH: OUT
- U12h:higgs_tanb: OUT
- U13:stability: OUT
- U22:hidden_EFT: OUT

## 8. Referee gates: 77 closed of 134 lenses (sourced, locked, controlled, derived, independent, ladder, lit)

## 9. Open gaps: 180 (register 170 + deep 10); full list in gaps_quiver_mirror.json. Locked forward predictions: PREREG C133 (P1-P10).

## 10. Derived numbers reported (no lens scores them directly)
- d_a4_aL: 0.007999
- visible_budget: 12
- walls: 2
- vD_ratio: 1.334e+10
- m_inflaton: 4.737e+11
- T_max: 9.8e+10
- ps_restored: 0
- y_nu1: 0.7801
- mnu1_pred_eV: 4.44e-06
- AD_delta_needed: 208.7
- mnu1_AD_max_eV: 2.127e-08

## 11. Containers (fit windows measured by turning the knobs; a derivation must land inside)
- knob_tauY: window None [n/a] from not a gap on this candidate (the knob moves no lens); goalpost G33
- knob_branch: window [1e-06, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G27
- knob_MN3: window [3708785499635.8315, 16310353693325.5] [open] from lungs C166 (centre-out breath, both ways; NOT solid: in/out walls differ); goalpost G49
- knob_cpAD: window [0.001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G24
- knob_eps_up: window [0.0001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_eps_down: window [0.0001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_eps_lepton: window [0.0001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_up: window [0.1, 3.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_down: window [0.1, 3.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_lepton: window [0.1, 3.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_MN2: window [100000000000.0, 1000000000000000.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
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
- knob_EWSB: window [1e-12, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G44
- knob_M1: window None [empty] from EMPTY: no value of the knob lights its lens; goalpost G24
- knob_hid: window [0.001, 0.15798477206917783] [open] from lungs C166 (centre-out breath, both ways); goalpost G61
- knob_w0: window [-0.8579166666666668, -0.7170833333333334] [open] from lungs C166 (centre-out breath, both ways); goalpost G62
- knob_wa: window [-1.0, -0.5] [open] from lungs C166 (centre-out breath, both ways); goalpost G62
- knob_dark_sign: window [1.0, 1.0] [open] from knob fit C162 (rolled with its group held at data centres); goalpost G27
- knob_zGM: window [4.093458902565191, 10.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G63
- knob_zD: window [0.001, 0.08163333800981713] [open] from lungs C166 (centre-out breath, both ways); goalpost G27
- knob_B: window [7.115772151511247e-16, 9.934858373986664e-10] [open] from lungs C166 (centre-out breath, both ways); goalpost G64
- knob_mgD: window [2.863765185361739e-13, 0.1] [open] from lungs C166 (centre-out breath, both ways); goalpost G65