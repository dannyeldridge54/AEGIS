# The UFE as derived on the Potter's Wheel — candidate `quiver_mirror`
Generated 2026-11-30 12:59 by equation.py from the live wheel. Lights: **{'IN': 92, 'EDGE': 11, 'OUT': 7}**.

## 0. The frame (sources -> master -> strings -> lenses -> collection)
One geometry (Calabi-Yau orientifold, LVS), one visible quiver of D3-branes at a singularity, a mirror dark wall across the orientifold flip, one inflaton plateau whose late copy is the dark-energy thread. 21 master choices; everything else flows along strings and is scored by 110 lenses against 95 registry anchors plus 1645 cosmological notes.

## 1. Geometry (DERIVED from the host)
- Host `adf9c88ce30c:x1`: chi_eff = 72, D3 room 264, O7 spin 0, isolated O3 1, shrinkable del Pezzo point 1.
- Visible quiver: D7 flavour branes needed 12 (of 4404 anomaly-free tadpole solutions); room left 252.
- dP3 18-field quiver and its superpotential derived (C122, C137): unique tiling; cubic Yukawas give (0, M, M) per sector.

## 2. Scales (strings)
- string scale M_s [GeV]: **9.441e+15** [string]
- visible breaking scale M_PS [GeV]: **7.749e+12** [string]
- unified alpha^-1: **41.3** [string]
- volume (string units): **6.653e+04** [string]
- gravitino m_3/2 [GeV]: **2.537e+13** [string]
- inflation scale H_inf [GeV]: **5.47e+11** [string]
- reheating T_rh [GeV]: **1.862e+07** [string]
- tensor ratio r: **4.87e-06** [string]
- soft (superpartner) scale m_3/2 Vol^-p: **6.12e+09 GeV** (p = 0.75, chosen, compass band 0.63-0.75)
- LVS closure: g_s = 0.12006688592959408 closes the host's chi with Vol (U45 IN); W0 = 10.026646925176768 (band 10-11.4).

## 3. Particles
- 3 families from the quiver; Higgs from the quiver; proton protected (U23 IN); superpartners heavy -> SM values for g-2, EDMs, mu->e gamma (U43 IN).
- Flavour (fermion wheel, PREREG C114): dP1 structure + one first-family term: chi2 181 over 15 anchors with k = 11 -> up/down/lepton masses OUT, CKM EDGE. The cubic superpotential at every del Pezzo point leaves (0, M, M); the hierarchy needs quartic terms (G48), leptons from D7 states (G49).
- Neutrinos (inverse seesaw): m3 = 0.0488 eV, sum 0.0574 eV (U40 IN, oscillation scale IN).

## 4. The dark wall (mirror across the flip)
- Dilations (chosen, compass-pinned): d_p = 1.0, d_e = 100.0, d_alpha = 100.0, xi = 0.2; kappa from gravity = 5.36.
- Laces: Higgs 1e-06 (<= 2.8e-6), neutrino theta^2 1e-20 (<= 3.6e-20), photon eps 1e-12. Lenses: dark_amount IN, gravity_omega_m IN, lensing_S8_DES OUT, lensing_S8_Planck IN, extra_radiation IN, dark_condensation IN, self_interaction IN, lace_photon_eps IN, lace_Higgs IN, lace_neutrino IN

## 5. Cosmology (the song, 1645 notes)
- LCDM chi2 1444.5; w0waCDM 1440.8 (w0 -0.951 +- 0.050, wa -0.30 +- 0.18); AIC tie, BIC prefers LCDM.
- H0 without H0 notes 67.99 +- 0.55: SH0ES tension 4.3 sigma.
- The reverse thread as a field: best starting height 1.2e-05 (cosmological-constant end), amp <= ~0.13 (sound wall); SN+DESI pull toward thawing, CMB+H0 push back.
- Inflation: r = 4.9e-06 (monopoles need <= 1.1e-4, N_eff wall 4.9e-6); reheating 1.86e+07 GeV derived from the inflaton decay (kappa assumed 1).

## 6. The ledger (what is chosen vs derived)
- **master** (21): W0, beta_dtheta, dD_a, dD_e, dD_nu, dD_p, eps_D, eps_centre, fermion_model, g_s, kappa_decay, lamHD, mu_ratio, mu_sign, p, r, tanb_in, theta2_D, theta_a, thread_amp, xi_D
- **assumption** (6): beta_calibrated, cS, c_H, c_tree, rotation_mechanism, thread_static
- **inherited** (6): ps_first_order, psi_massive, soft_corr_sign, strings_scale, whitney_flux_ok, yt_hi
- **geometry** (20): NY_d, NY_u, N_O3, Y_massless_clean, bulk_min, d7_tadpole_eff, dPn_available, fS_fold_over_v6, fold_O7_spin, fold_h21m, fold_room_whitney, higgs_genus, higgs_parity, ps_baryon_protected, ps_vectorlike, quiver_singlets, thread_on_visible, visible_local, visible_mode, yukawa_points
- **string** (24): H_INF, M_PS, M_s_in, Omega_mono_in, T_rh, Vol, W0, W0_explicit, W0_m, alpha_G_inv, chi, dN_base, d_a4_aL, fold_tadpole, gs_m, kappa_D, m32, ps_coupling_match, r_infl, room_left, seq_power, visible_p, w0_thread, wa_thread
- **registry** (4): alpha_s_in, m_h, m_t, wino_target_lo
- Compass bands (C139): W0 9.42..11.4; g_s 0.104..0.146; p 0.632..0.75; mu_ratio 0.3..3; xi_D 0.001..0.339; dD_p 0.649..1e+10; dD_e 77.7..1e+04; dD_a 78.2..1e+03; lamHD 1e-09..2.79e-06; thread_amp 1e-06..0.13; theta2_D 1e-25..3.61e-20; r 1e-07..0.000107

## 7. What is still OUT / EDGE
- U36:birefringence: EDGE
- U36:W0_explicit: EDGE
- U36:matter_asymmetry: EDGE
- U38:radiative_EWSB: EDGE
- U43:neutron_lifetime_beam: EDGE
- U44:BBN_elements_Li7H: OUT
- U44:dark_energy_Omega_Lambda: EDGE
- U48:lensing_S8_DES: OUT
- U50:sound: EDGE
- U42:up_masses: OUT
- U42:down_masses: OUT
- U42:lepton_masses: OUT
- U42:CKM: EDGE
- U42:nu_split: OUT
- U42:PMNS: OUT
- U41:leptogenesis: EDGE
- U29:breaking_during_inflation: EDGE
- U22:hidden_EFT: EDGE

## 8. Referee gates: 61 closed of 110 lenses (sourced, locked, controlled, derived, independent, ladder, lit)

## 9. Open gaps: 144 (register 135 + deep 9); full list in gaps_quiver_mirror.json. Locked forward predictions: PREREG C133 (P1-P10).