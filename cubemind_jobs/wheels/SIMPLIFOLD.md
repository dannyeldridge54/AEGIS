# Simplifold (C442): the folded residue reduced to its missing ingredients

Teeth {'T1': True, 'T2': True, 'T3': 'no hub', 'T1_read': True, 'T2_read': True}; 3.0 s. Grouping only - nothing here is derived.

**Headline (READ graph): residue 26 lights -> 9 ingredients + 7 hubs. Requirement moves 10 -> 6 sectors.**
Fixability view (FLIP graph): 16 groups, 8 formula-level isolates.

## READ graph: hubs (inputs read by residue lights in 4+ units)
- M_PS: U36, U41, U43, U44
- M_s_in: U41, U43, U44, U83, U84, U86
- T_rh: U41, U44, U60, U61
- Vol: U36, U42, U43, U44, U55, U56, U60, U61, U84, U86
- gs_m: U36, U84, U86, U87
- m32: U43, U44, U60, U61, U84, U86
- seq_power: U43, U60, U61, U86

## READ graph ingredients (shared non-hub inputs = shared missing physics)
| # | lights | units | shared inputs | EFT | C430 block | conflict | state moves |
|---|---|---|---|---|---|---|---|
| 1 | U42:CKM, U42:PMNS, U42:down_masses, U42:lepton_masses, U42:nu_split, U42:up_masses, U55:knob_down, U55:knob_up | U42, U55 | ckm12_gst, fermion_model, lepton_circulant | EFT-WINDOW, NOT-EFT, STRUCTURE | U55:knob_down, U55:knob_up, flavour | - | lepton_circulant |
| 2 | U48:extra_radiation, U48:lensing_S8_DES, U56:alpha_MZ, U62:desi_dark_energy, U76:cmb_spectra, U83:relic | U48, U56, U62, U76, U83 | LamD_ratio, alphaEM_inv_MZ, dD_a, dD_e, dD_h, dD_nu, dD_p, dN_axion, dN_mod_all, dNeff_coupled | EFT-WINDOW, STRUCTURE, TENSION | S8, U76:cmb_spectra, U83:relic, dark energy, dark radiation, hypercharge | - | LamD_ratio, wa_thread, xi_D |
| 3 | U41:leptogenesis, U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda | U41, U44 | H_INF, quiver_flavour_corr, theta_a | NOT-EFT, STRUCTURE, TENSION | U41:leptogenesis, U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda | - | - |
| 4 | U36:O3_poles, U36:asymmetry_tuning | U36 | AD_tuning_P, N_O3, W0_explicit, beta_c_gamma, beta_calibrated, beta_dtheta, bulk_min, room_left, rotation_mechanism, strings_scale | NOT-EFT | baryogenesis | - | beta_calibrated, beta_dtheta, rotation_mechanism |
| 5 | U60:moduli_axionDR, U61:IGMF | U60, U61 | dark_higgs_pairs, nH_quiver, quiver_higgs, sfermion_channel | NOT-EFT, TENSION | U61:IGMF, dark radiation | - | - |
| 6 | U86:proton, U87:gauge_abs | U86, U87 | alpha_G_inv | NOT-EFT, STRUCTURE | U86:proton, U87:gauge_abs | {'U86:proton': 'PARTIAL', 'U87:gauge_abs': 'PARTIAL'} | - |
| 7 | U43:neutron_lifetime_beam | U43 | tanb_in | TENSION | U43:neutron_lifetime_beam | - | - |
| 8 | U53:sin2w | U53 | a23_split, hyperD7_dev, sin2w_pred | NOT-EFT | hypercharge | - | hyperD7_dev |
| 9 | U84:nu_osc_scale | U84 |  | STRUCTURE | U84:nu_osc_scale | - | - |

# FLIP graph (fixability view)
## Hubs (centre quantities that move lights in 4+ units)

## Ingredients (each = one missing piece of physics)
| # | lights | units | own inputs | EFT class | C430 block | conflict |
|---|---|---|---|---|---|---|
| 1 | U42:CKM, U42:PMNS, U42:down_masses, U42:lepton_masses, U42:nu_split, U42:up_masses | U42 | fermion_model, knob_eps_up | EFT-WINDOW, NOT-EFT | flavour | - |
| 2 | U36:O3_poles, U36:asymmetry_tuning | U36 | AD_tuning_P, knob_NO3 | NOT-EFT | baryogenesis | - |
| 3 | U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda | U44 | knob_Li7, knob_OmegaL | STRUCTURE, TENSION | U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda | - |
| 4 | U48:extra_radiation, U48:lensing_S8_DES | U48 | dN_axion | TENSION | S8, dark radiation | - |
| 5 | U55:knob_down, U55:knob_up | U55 | (none: formula-level) | STRUCTURE | U55:knob_down, U55:knob_up | - |
| 6 | U86:proton, U87:gauge_abs | U86, U87 | Vol, alpha_G_inv, gs_m, m32, seq_power | NOT-EFT, STRUCTURE | U86:proton, U87:gauge_abs | {'U86:proton': 'PARTIAL', 'U87:gauge_abs': 'PARTIAL'} |
| 7 | U41:leptogenesis | U41 | knob_M1 | NOT-EFT | U41:leptogenesis | - |
| 8 | U43:neutron_lifetime_beam | U43 | knob_n_dark | TENSION | U43:neutron_lifetime_beam | - |
| 9 | U53:sin2w | U53 | (none: formula-level) | NOT-EFT | hypercharge | - |
| 10 | U56:alpha_MZ | U56 | (none: formula-level) | - | hypercharge | - |
| 11 | U60:moduli_axionDR | U60 | (none: formula-level) | TENSION | dark radiation | - |
| 12 | U61:IGMF | U61 | (none: formula-level) | NOT-EFT | U61:IGMF | - |
| 13 | U62:desi_dark_energy | U62 | (none: formula-level) | EFT-WINDOW | dark energy | - |
| 14 | U76:cmb_spectra | U76 | (none: formula-level) | STRUCTURE | U76:cmb_spectra | - |
| 15 | U83:relic | U83 | knob_etaD | STRUCTURE | U83:relic | - |
| 16 | U84:nu_osc_scale | U84 | (none: formula-level) | STRUCTURE | U84:nu_osc_scale | - |

## Requirement-state sectors (moves read by a common unit)
- coupled_dphi, wa_thread  (units: U18, U49, U50, U51, U58, U59, U62, U63)
- hyperD7_dev  (units: U53)
- beta_calibrated, beta_dtheta, rotation_mechanism  (units: U36)
- vol_stab_inf  (units: U39)
- lepton_circulant  (units: U42, U55)
- LamD_ratio, xi_D  (units: U48, U56, U57, U72, U77, U79, U83)
