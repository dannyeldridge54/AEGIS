# The UFE as derived on the Potter's Wheel — candidate `quiver_onehost_lbu`
Generated 2026-12-01 07:21 by equation.py from the live wheel. Lights: **{'IN': 90, 'EDGE': 10, 'OUT': 26}**.

## 0. The frame (sources -> master -> strings -> lenses -> collection)
One geometry (Calabi-Yau orientifold, LVS), one visible quiver of D3-branes at a singularity, a mirror dark wall across the orientifold flip, one inflaton plateau whose late copy is the dark-energy thread. 22 master choices; everything else flows along strings and is scored by 131 lenses against 108 registry anchors plus 1645 cosmological notes.

## 1. Geometry (DERIVED from the host)
- Host `a723d5aa1c7b:x2`: chi_eff = 72, D3 room 136, O7 spin 1, isolated O3 -1, shrinkable del Pezzo point 1.
- Visible quiver: D7 flavour branes needed 24 (of 1 anomaly-free tadpole solutions); room left 88.
- dP3 18-field quiver and its superpotential derived (C122, C137): unique tiling; cubic Yukawas give (0, M, M) per sector.

## 2. Scales (strings)
- string scale M_s [GeV]: **1.902e+15** [string]
- visible breaking scale M_PS [GeV]: **1.902e+15** [string]
- unified alpha^-1: **36.35** [string]
- volume (string units): **4.521e+04** [string]
- gravitino m_3/2 [GeV]: **3.732e+13** [string]
- inflation scale H_inf [GeV]: **1.068e+12** [string]
- reheating T_rh [GeV]: **5.083e+07** [string]
- tensor ratio r: **1.857e-05** [string]
- soft (superpartner) scale m_3/2 Vol^-p: **1.2e+10 GeV** (p = 0.75, chosen, compass band 0.63-0.75)
- LVS closure: g_s = 0.12006688592959408 closes the host's chi with Vol (U45 IN); W0 = 10.026646925176768 (band 10-11.4).

## 3. Particles
- 3 families from the quiver; Higgs from the quiver; proton protected (U23 None); superpartners heavy -> SM values for g-2, EDMs, mu->e gamma (U43 IN).
- Flavour (fermion wheel, PREREG C114): dP1 structure + one first-family term: chi2 181 over 15 anchors with k = 11 -> up/down/lepton masses OUT, CKM EDGE. The cubic superpotential at every del Pezzo point leaves (0, M, M); the hierarchy needs quartic terms (G48), leptons from D7 states (G49).
- Neutrinos (inverse seesaw): m3 = 0.0000 eV, sum 0.0087 eV (U40 EDGE, oscillation scale OUT).

## 4. The dark wall (mirror across the flip)
- Dilations (chosen, compass-pinned): d_p = None, d_e = None, d_alpha = None, xi = 0.2; kappa from gravity = 1.13e-05.
- Laces: Higgs 1e-06 (<= 2.8e-6), neutrino theta^2 1e-20 (<= 3.6e-20), photon eps 1e-12. Lenses: dark_amount IN, gravity_omega_m IN, lensing_S8_DES OUT, lensing_S8_Planck IN, extra_radiation OUT, dark_condensation IN, self_interaction IN, lace_photon_eps IN, lace_Higgs IN, lace_neutrino IN

## 5. Cosmology (the song, 1645 notes)
- LCDM chi2 1443.5; w0waCDM 1439.6 (w0 -0.949 +- 0.046, wa -0.31 +- 0.19); AIC tie, BIC prefers LCDM.
- H0 without H0 notes 68.05 +- 0.54: SH0ES tension 4.3 sigma.
- The reverse thread as a field: best starting height 1.2e-05 (cosmological-constant end), amp <= ~0.13 (sound wall); SN+DESI pull toward thawing, CMB+H0 push back.
- Inflation: r = 1.9e-05 (monopoles need <= 1.1e-4, N_eff wall 4.9e-6); reheating 5.08e+07 GeV derived from the inflaton decay (kappa assumed 1).

## 6. The ledger (what is chosen vs derived)
- **master** (22): AD_cut_winding, AD_flat_n, W0, beta_dtheta, dD_nu, dark_mismatch, eps_D, eps_centre, fermion_model, g_s, kappa_decay, lamHD, mu_ratio, mu_sign, nu1_cubic_Ms, p, tanb_in, theta2_D, theta_a, thread_amp, winding_running, xi_D
- **assumption** (3): beta_calibrated, cS, c_tree
- **inherited** (3): soft_corr_sign, strings_scale, whitney_flux_ok
- **geometry** (20): NY_d, NY_u, N_O3, Y_massless_clean, bulk_min, d7_tadpole_eff, dPn_available, fS_fold_over_v6, fold_O7_spin, fold_h21m, fold_room_whitney, higgs_genus, higgs_parity, ps_baryon_protected, ps_vectorlike, quiver_singlets, thread_on_visible, visible_local, visible_mode, yukawa_points
- **string** (75): AD_tuning_P, H_INF, LamD_ratio, M_PS, M_s_in, Omega_mono_in, T_rh, Vol, W0, W0_explicit, W0_m, a23_split, alphaEM_inv_MZ, alpha_G_inv, chi, dD_a, dD_e, dD_h, dD_p, dN_axion, dN_base, fold_tadpole, gs_m, hyperD7_dev, infl_As, infl_Nstar, infl_ns, kappa_D, knob_B, knob_EWSB, knob_Li7, knob_M1, knob_NO3, knob_OmegaL, knob_S8, knob_W0flux, knob_beta, knob_btau, knob_ckm12, knob_ckm13, knob_ckm23, knob_ckmd, knob_eps_down, knob_eps_lepton, knob_eps_up, knob_hid, knob_mgD, knob_n_dark, knob_nuCP, knob_pmns12, knob_pmns13, knob_pmns23, knob_q_down, knob_q_lepton, knob_q_up, knob_zD, knob_zGM, m32, mnu1_pred_eV, nu_m2_knob, nu_m3_knob, ps_coupling_match, ps_first_order, ps_restored, psi_massive, r_infl, room_left, rotation_mechanism, seq_power, sin2w_pred, thread_static, visible_p, w0_thread, wa_thread, yt_hi
- **registry** (4): alpha_s_in, m_h, m_t, wino_target_lo
- Compass bands (C139): dark_mismatch 1.29e-09..0.000185; lamHD 1e-09..6.43e-05; theta2_D 1e-25..3.98e-20; W0 9.09..11.9; g_s 0.12..0.12; p 0.694..1.03; thread_amp 1e-06..0.0944

## 7. What is still OUT / EDGE
- U36:birefringence: EDGE
- U36:W0_explicit: EDGE
- U36:O3_poles: EDGE
- U36:matter_asymmetry: OUT
- U36:asymmetry_tuning: OUT
- U39:lvs_barrier: EDGE
- U40:nu_inverse: EDGE
- U40:nu_osc_scale: OUT
- U43:neutron_lifetime_beam: EDGE
- U44:BBN_elements_Li7H: OUT
- U44:dark_energy_Omega_Lambda: EDGE
- U48:lensing_S8_DES: OUT
- U48:extra_radiation: OUT
- U50:sound: EDGE
- U58:drift: OUT
- U59:coupled: OUT
- U60:moduli_axionDR: OUT
- U60:moduli_split: OUT
- U61:IGMF: OUT
- U62:desi_dark_energy: OUT
- U65:blowup_cobe: OUT
- U65:blowup_ns: EDGE
- U63:scalar_axion: OUT
- U63:scalar_dark_energy: OUT
- U55:knob_up: EDGE
- U55:knob_down: EDGE
- U55:knob_lepton: EDGE
- U56:alpha_MZ: OUT
- U57:cores: OUT
- U57:plasma: OUT
- U57:cores_ions: OUT
- U53:sin2w: OUT
- U53:hypercharge_D7: OUT
- U42:up_masses: OUT
- U42:down_masses: OUT
- U42:lepton_masses: OUT
- U42:CKM: EDGE
- U42:nu_split: OUT
- U42:PMNS: OUT
- U41:leptogenesis: EDGE
- U22:hidden_EFT: OUT

## 8. Referee gates: 82 closed of 126 lenses (sourced, locked, controlled, derived, independent, ladder, lit)

## 9. Open gaps: 168 (register 157 + deep 11); full list in gaps_quiver_onehost_lbu.json. Locked forward predictions: PREREG C133 (P1-P10).

## 10. Derived numbers reported (no lens scores them directly)
- d_a4_aL: 0
- tau_s_LVS: 1.638
- kY_needed: 2.266
- hyperD7_best: c=0.167 on tau_b
- tauY_needed_c1: 20.77
- visible_budget: 24
- walls: 2
- vD_ratio: 4.893e+07
- m_inflaton: 9.252e+11
- T_max: 3.13e+13
- ps_restored: 0
- y_nu1: 0.8315
- mnu1_pred_eV: 2.852e-08
- AD_delta_needed: 5.382
- mnu1_AD_max_eV: 5.3e-09
- infl_Nstar_converged: 1
- M_X_run: 1.135e+16
- As_assumed: 1

## 11. Containers (fit windows measured by turning the knobs; a derivation must land inside)
- knob_tauY: window [80.78154725866925, 85.41608668758275] [open] from lungs C166 (centre-out breath, both ways); goalpost G33
- knob_branch: window [1e-06, 0.0039797506858178875] [open] from lungs C166 (centre-out breath, both ways); goalpost G27
- knob_MN3: window [8080061410304.332, 8869926447437.068] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_cpAD: window [0.001, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G24
- knob_eps_up: window [0.003179994199846663, 0.0042620713902329] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_eps_down: window [0.016215734537172177, 0.02173356739009953] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_eps_lepton: window [0.050851011583246966, 0.06815441413189033] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_up: window [1.0959954327662829, 1.103664776544934] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_down: window [0.6497301052956849, 0.6542766603194359] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_q_lepton: window [0.7527982439339498, 0.7740915896500292] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_MN2: window [19210741249207.38, 22085787061393.184] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_btau: window [1.215274883211598, 2.213707223175124] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckm12: window [0.18008, 0.2698453139040693] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckm23: window [0.033544000000000004, 0.0502648334606736] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckm13: window [0.0029807129125780287, 0.0044354849464462755] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_ckmd: window [0.13971006247718037, 2.126560975032853] [open] from lungs C166 (centre-out breath, both ways); goalpost G48
- knob_pmns12: window [0.2451625, 0.36203749999999996] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_pmns13: window [0.017682877954348034, 0.026313214749863714] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_pmns23: window [0.46599999999999997, 0.661] [open] from lungs C166 (centre-out breath, both ways); goalpost G49
- knob_nuCP: window [1.0, 1.0] [open] from lungs C166 (centre-out breath, both ways; NOT solid: in/out walls differ); goalpost G49
- knob_n_dark: window [0.0019256644324093142, 0.014073219370641597] [open] from lungs C166 (centre-out breath, both ways); goalpost G57
- knob_Li7: window [2.453125, 5.546875] [open] from lungs C166 (centre-out breath, both ways); goalpost G58
- knob_OmegaL: window [0.6721999999999999, 0.6972] [open] from lungs C166 (centre-out breath, both ways); goalpost G45
- knob_S8: window [0.022993164891338513, 0.031032844394261516] [open] from lungs C166 (centre-out breath, both ways); goalpost G22
- knob_beta: window [0.16304913087745967, 0.3898281765667724] [open] from lungs C166 (centre-out breath, both ways); goalpost G59
- knob_W0flux: window None [open] from none yet; goalpost G26
- knob_NO3: window None [open] from none yet; goalpost G60
- knob_EWSB: window [1e-12, 1.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G44
- knob_M1: window [10000000.0, 100000000000000.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G24
- knob_hid: window [0.001, 0.078780298191351] [open] from lungs C166 (centre-out breath, both ways); goalpost G61
- knob_w0: window [-0.8416666666666668, -0.7333333333333334] [open] from lungs C166 (centre-out breath, both ways); goalpost G62
- knob_wa: window [-1.0, -0.5] [open] from lungs C166 (centre-out breath, both ways); goalpost G62
- knob_dark_sign: window [0.0, 1.0] [open] from engine breath (best island); goalpost G27
- knob_zGM: window [4.120375148527861, 10.0] [open] from lungs C166 (centre-out breath, both ways); goalpost G63
- knob_zD: window [0.001, 0.08146304842934869] [open] from lungs C166 (centre-out breath, both ways); goalpost G27
- knob_B: window [7.115772151511247e-16, 9.934858373986664e-10] [open] from lungs C166 (centre-out breath, both ways); goalpost G64
- knob_mgD: window [3.409936899394237e-15, 0.1] [open] from lungs C166 (centre-out breath, both ways); goalpost G65