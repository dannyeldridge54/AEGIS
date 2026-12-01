# What the engine says it needs — `quiver_mirror`

## Gates: 90/132 closed
- open slits by check: {'4 derived': 18, '7 lit': 28, '1 sourced': 9}
- inputs still to DERIVE (lenses waiting on each): {'fermion_model': 9, 'g_s': 5, 'W0': 3, 'beta_calibrated': 1, 'kappa_decay': 1, 'nu1_cubic_Ms': 1, 'r': 1, 'c_H': 1, 'eps_centre': 1, 'whitney_flux_ok': 1}
- lenses not IN (the physics walls): ['U22:hidden_EFT', 'U29:breaking_during_inflation', 'U36:W0_explicit', 'U36:birefringence', 'U41:leptogenesis', 'U42:CKM', 'U42:PMNS', 'U42:down_masses', 'U42:lepton_masses', 'U42:nu_split', 'U42:up_masses', 'U43:neutron_lifetime_beam', 'U44:BBN_elements_Li7H', 'U44:dark_energy_Omega_Lambda', 'U48:extra_radiation', 'U48:lensing_S8_DES', 'U50:sound', 'U57:cores', 'U57:cores_ions', 'U57:plasma', 'U58:drift', 'U59:coupled', 'U60:moduli_axionDR', 'U60:moduli_split', 'U61:IGMF', 'U62:desi_dark_energy', 'U63:scalar_axion', 'U63:scalar_dark_energy']

## Containers (fit windows a derivation must land in): {'n/a': 2, 'open': 34, 'empty': 1}
- knob_branch: window (1e-06, 0.003039) -> derive branch_derived (G27)
- knob_MN3: window (10000000000.0, 1e+17) -> derive MN3_derived (G49)
- knob_cpAD: window (0.001, 1.0) -> derive cpAD_derived (G24)
- knob_eps_up: window (0.003175, 0.004268) -> derive eps_up_derived (G48)
- knob_eps_down: window (0.01619, 0.02176) -> derive eps_down_derived (G48)
- knob_eps_lepton: window (0.05067, 0.0684) -> derive eps_lepton_derived (G48)
- knob_q_up: window (1.055, 1.062) -> derive q_up_derived (G48)
- knob_q_down: window (0.627, 0.6304) -> derive q_down_derived (G48)
- knob_q_lepton: window (0.7233, 0.7503) -> derive q_lepton_derived (G48)
- knob_MN2: window (100000000000.0, 1000000000000000.0) -> derive MN2_derived (G49)
- knob_btau: window (1.221, 2.201) -> derive btau_derived (G48)
- knob_ckm12: window (0.02, 0.6) -> derive ckm12_derived (G48)
- knob_ckm23: window (0.003, 0.3) -> derive ckm23_derived (G48)
- knob_ckm13: window (0.0001, 0.05) -> derive ckm13_derived (G48)
- knob_ckmd: window (0.1, 3.1) -> derive ckmd_derived (G48)
- knob_pmns12: window (0.05, 0.9) -> derive pmns12_derived (G49)
- knob_pmns13: window (0.001, 0.2) -> derive pmns13_derived (G49)
- knob_pmns23: window (0.1, 0.9) -> derive pmns23_derived (G49)
- knob_nuCP: window (1.0, 359.0) -> derive nuCP_derived (G49)
- knob_n_dark: window (0.001923, 0.01408) -> derive n_dark_derived (G57)
- knob_Li7: window (2.406, 5.594) -> derive Li7_derived (G58)
- knob_OmegaL: window (0.6701, 0.6993) -> derive OmegaL_derived (G45)
- knob_S8: window (0.0229, 0.03113) -> derive S8_derived (G22)
- knob_beta: window (0.163, 0.391) -> derive beta_derived (G59)
- knob_W0flux: window (0.5, 1.0) -> derive W0flux_derived (G26)
- knob_EWSB: window (1e-12, 1.0) -> derive EWSB_derived (G44)
- knob_hid: window (0.001, 0.3915) -> derive hid_derived (G61)
- knob_w0: window (-0.8417, -0.7333) -> derive w0_derived (G62)
- knob_wa: window (-1.0, -0.5) -> derive wa_derived (G62)
- knob_dark_sign: window (1.0, 1.0) -> derive dark_sign_derived (G27)
- knob_zGM: window (3.047, 10.0) -> derive zGM_derived (G63)
- knob_zD: window (0.001, 0.08163) -> derive zD_derived (G27)
- knob_B: window (7.116e-16, 9.935e-10) -> derive B_derived (G64)
- knob_mgD: window (1.971e-14, 0.1) -> derive mgD_derived (G65)
- knob_M1: EMPTY - no value works; a different mechanism is needed (G24)

## Breath
- not solid both ways (two homes or leaning): []
- couplings between rings (joint breath): ['W0', 'g_s', 'knob_hid', 'p', 'knob_zGM', 'knob_mgD', 'dark_mismatch']
- containers pressed against their box edge (box may be too small): []

## Gap map: {'open': 221, 'working': 5, 'closed': 83}
## Teething: {'T6 numbers': "crashed []; non-finite outputs ['U64 portals stay cold after the last reheating (C205).lam_max_contact', 'U64 portals stay cold after the last reheating (C205).lam_max_mixing']"}