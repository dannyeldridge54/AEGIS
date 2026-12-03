# Fold all (C439): the requirement state

Teeth {'T1': True, 'T2_planted_breaks': 'OUT', 'T2': True, 'T2_detail': {'final_state': {'seq_power': 0.5950097471657809, 'wa_thread': -0.3, 'coupled_dphi': 1.0, 'sin2w_pred': 0.22525394982081293, 'fermion_model': 4.0, 'hyperD7_dev': 0.18150687135828855, 'rotation_mechanism': 1.0, 'vol_stab_inf': 1.0, 'lepton_circulant': 1.0}, 'rounds': 2}, 'T3': True}
Lead OUT+EDGE 38 -> requirement state 27 after 2 rounds (37.3 s).
Every move is something the theory must deliver (a requirement), never a derivation. The lead board is unchanged.

| move | role | lead value | required | factor | lights it serves | lens proposals (not evidence) |
|---|---|---|---|---|---|---|
| wa_thread | DIAL | -1.864e-08 | -0.3 | 1.61e+07 | U50:sound, U58:drift, U59:coupled | [('8/1*pi^1*g_s^-1*Vol^(3/3)', 1.0), ('8/3*g_s^-2*Vol^(3/3)', 1.0), ('11/4*g_s^-2*Vol^(3/3)', 1.0)] |
| coupled_dphi | DIAL | 0 | 1 | nan | U63:scalar_axion, U63:scalar_dark_energy | - |
| sin2w_pred | DIAL | 0.2586 | 0.2253 | 0.871 | U53:sin2w | [('8/1*g_s^1', 0.68), ('1/11*g_s^-1', 0.88), ('5/6', 0.88)] |
| fermion_model | DIAL | 5 | 4 | 0.8 | U42:nu_split | - |
| hyperD7_dev | DIAL | 0.3871 | 0.1815 | 0.469 | U53:hypercharge_D7 | [('2/1*g_s^-1*Vol^(-1/3)', 0.68), ('3/2*pi^-1', 0.68), ('1/1*g_s^2*Vol^(1/3)', 0.88)] |
| rotation_mechanism | DIAL | 0 | 1 | nan | U36:matter_asymmetry | - |
| vol_stab_inf | DIAL | 0 | 1 | nan | U39:lvs_barrier | - |
| lepton_circulant | DIAL | 0 | 1 | nan | U55:knob_lepton | - |

**Fixed by the state (11):** U36:matter_asymmetry, U39:lvs_barrier, U42:nu_split, U50:sound, U53:hypercharge_D7, U53:sin2w, U55:knob_lepton, U58:drift, U59:coupled, U63:scalar_axion, U63:scalar_dark_energy

**Residue (27) - irreducible under single-move presses:** U36:O3_poles, U36:asymmetry_tuning, U36:birefringence, U41:leptogenesis, U42:CKM, U42:PMNS, U42:down_masses, U42:lepton_masses, U42:up_masses, U43:neutron_lifetime_beam, U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda, U48:extra_radiation, U48:lensing_S8_DES, U55:knob_down, U55:knob_up, U56:alpha_MZ, U60:moduli_axionDR, U61:IGMF, U62:desi_dark_energy, U76:cmb_spectra, U83:pi0_BBN, U83:relic, U83:relic_pion, U84:nu_osc_scale, U86:proton, U87:gauge_abs
