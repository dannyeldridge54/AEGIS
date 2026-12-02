# Dissection of the UFE field: quiver_onehost_bu

764 nodes; 344 equations taken apart into their terms; 46 unit-to-unit strings; built in 0.47 s.

## Through time: Big Bang to today
| ring | era | units | lights IN | not IN | hands to later rings |
|---|---|---|---|---|---|
| R1 | R1 at the Big Bang (strings, inflation, unification) | 16 | 35 | U31:dark_mixing, U31:hidden_clean, U31:hidden_weak, U33:dark_Neff, U33:dark_abundance, U33:dark_decoupled, U33:dark_slot, U37:fibre_EFT, U37:fibre_W0, U37:fibre_ns, U37:fibre_r, U39:lvs_barrier, U39:r_prediction, U4:n_s, U4:theta12, U53:a2_a3_meet | - |
| R2 | R2 the first fracture (PS breaking, seesaw, asymmetry, reheating) | 22 | 25 | U28:PS_scale, U29:breaking_during_inflation, U34:dark_abundance_band, U34:neutrino_mass, U35:volume_balance, U36:asymmetry_tuning, U36:cosmic_strings, U36:matter_asymmetry, U40:nu_PSvev, U41:flavour_hierarchy, U41:leptogenesis, U41:nu_ordering, U65:blowup_ns | R4: dN_mod; R5: dN_mod_all, sum_mnu_eV; R1: Lambda_hid, M_KK, M_s, W0, m_vol, sum_mnu_eV; R6: sum_mnu_eV; R3: sum_mnu_eV |
| R3 | R3 the particles (soft masses, Higgs, flavour) | 19 | 30 | - | R2: M_S, T_d_moduli; R1: M_S, m_taub; R4: T_d_moduli, alpha_s; R5: dN_axion |
| R4 | R4 nucleons and nuclei (proton, neutron, BBN) | 7 | 25 | - | R6: dnpD_MeV, dnp_MeV |
| R5 | R5 atoms and the dark wall | 5 | 17 | U47:chain_energy_lattice, U47:chain_length_lattice, U72:lyman_alpha, U76:cmb_spectra | - |
| R6 | R6 the sky today | 18 | 25 | U57:cores, U63:scalar_axion, U63:scalar_dark_energy | R1: soft_scale_GeV; R5: dNeff_coupled |

**How the universe is shared out at each time (fractions of the total energy density):**
| z | T [eV] | baryons | dark matter | radiation | dark energy |
|---|---|---|---|---|---|
| 1e+09 | 2.35e+05 | 5.34e-07 | 2.85e-06 | 1 | 7.37e-33 |
| 1e+06 | 235 | 0.000532 | 0.00284 | 0.997 | 7.34e-21 |
| 3.4e+03 | 0.799 | 0.0787 | 0.42 | 0.501 | 2.76e-11 |
| 1.1e+03 | 0.259 | 0.119 | 0.635 | 0.246 | 1.23e-09 |
| 10 | 0.00258 | 0.157 | 0.838 | 0.00324 | 0.00163 |
| 1 | 0.00047 | 0.124 | 0.662 | 0.000465 | 0.214 |
| 0 | 0.000235 | 0.0497 | 0.265 | 9.3e-05 | 0.685 |

## Visible and dark side by side (P1)
| pair | visible | dark | dark/visible |
|---|---|---|---|
| proton mass [GeV] | 0.9383 | 41.15 | 43.86 |
| electron mass [GeV] | 0.000511 | 2.31 | 4521 |
| fine-structure constant | 0.007297 | 0.007807 | 1.07 |
| temperature ratio T_dark/T | 1 | 0.2 | 0.2 |
| matter density omega (h^2) | 0.0225 | 0.12 | 5.333 |
| recombination temperature [GeV] | 2.6e-10 | 6.409e-06 | 2.465e+04 |
| radiation (extra N_eff) | 3.044 | 0.1341 | 0.04404 |
| Higgs mass [GeV] | 125.2 | 5.66e+05 | 4521 |

## Patterns
**P2: the same equation shape in different units** (10 groups):
- U31:light_higgs_count, U32:light_alpha_drift, U32:light_EP, U36:light_matter_asymmetry, U40:light_nu_inverse, U72:light_lyman_alpha, U73:light_superradiance, U57:light_cores
- U75:kappa_chi2, U42:light_up_masses, U42:light_down_masses, U42:light_lepton_masses, U42:light_b_tau, U42:light_CKM, U42:light_nu_split, U42:light_PMNS
- U36:room_shift_O3, U28:c_A_needed
- U40:mu_S, U52:m_modulus_GeV
- U67:Bsmumu_pull, U66:MW_pull
- U80:bind_centre_m32_over_Mp, U28:M_PS_over_H
- U54:soft_scale_GeV, U13:M_S
- U29:N_roll, U11:Br_min
- U9w:M_KK, U22:M_KK
- U23:M_V, U22:M_s

**P3: lights that move together across sectors** (2 groups):
- U40:nu_inverse, U40:nu_osc_scale, U42:down_masses, U42:lepton_masses, U42:up_masses, U43:electron_EDM, U43:neutron_EDM, U4:cobe, U4:n_s, U4:running, U53:a2_a3_meet, U55:knob_down, U55:knob_lepton, U55:knob_up, U57:cluster, U57:cores, U66:MW, U67:Bsmumu, U68:direct_detection, U72:lyman_alpha, U74:katrin
- U49:chronometers, U50:sound, U51:growth

**P4: knots, one quantity read in 3 or more sectors** (56):
- Vol: S0, S1, S10, S11, S12, S13, S14, S15, S3, S4, S5, S6, S7, S8, S9
- M_PS: S0, S1, S11, S12, S13, S14, S3, S4, S5, S6, S7, S8, S9
- m32: S0, S1, S10, S11, S12, S13, S14, S3, S4, S5, S6, S9
- H_INF: S0, S11, S12, S13, S3, S4, S5, S6, S7, S8, S9
- T_rh: S0, S11, S12, S13, S3, S4, S5, S6, S7, S8, S9
- M_s_in: S11, S12, S14, S3, S4, S5, S6, S7, S8, S9
- gs_m: S0, S1, S10, S11, S12, S14, S3, S4, S7
- theta_a: S11, S12, S3, S4, S5, S6, S7, S8, S9
- knob_Li7: S11, S12, S3, S4, S5, S6
- knob_OmegaL: S11, S12, S3, S4, S5, S6
- beta_c_gamma: S0, S1, S12, S3, S7
- beta_dtheta: S0, S1, S12, S3, S7
- beta_calibrated: S0, S1, S12, S3, S7
- strings_scale: S0, S1, S12, S3, S7
- room_left: S0, S1, S12, S3, S7
- bulk_min: S0, S1, S12, S3, S7
- W0_explicit: S0, S1, S12, S3, S7
- N_O3: S0, S1, S12, S3, S7
- rotation_mechanism: S0, S1, S12, S3, S7
- knob_beta: S0, S1, S12, S3, S7
