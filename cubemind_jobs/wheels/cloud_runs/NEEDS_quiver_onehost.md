# What the engine says it needs — `quiver_onehost`

## Gates: 87/130 closed
- open slits by check: {'4 derived': 11, '7 lit': 35, '1 sourced': 8}
- inputs still to DERIVE (lenses waiting on each): {'fermion_model': 9, 'beta_calibrated': 1, 'eps_centre': 1}
- lenses not IN (the physics walls): ['U22:hidden_EFT', 'U36:O3_poles', 'U36:W0_explicit', 'U36:asymmetry_tuning', 'U36:birefringence', 'U36:matter_asymmetry', 'U39:lvs_barrier', 'U40:nu_inverse', 'U40:nu_osc_scale', 'U41:leptogenesis', 'U42:CKM', 'U42:PMNS', 'U42:down_masses', 'U42:lepton_masses', 'U42:nu_split', 'U42:up_masses', 'U43:neutron_lifetime_beam', 'U44:BBN_elements_Li7H', 'U44:dark_energy_Omega_Lambda', 'U48:extra_radiation', 'U48:lensing_S8_DES', 'U50:sound', 'U53:hypercharge_D7', 'U53:sin2w', 'U56:alpha_MZ', 'U57:cores', 'U57:plasma', 'U58:drift', 'U59:coupled', 'U60:moduli_axionDR', 'U60:moduli_split', 'U61:IGMF', 'U62:desi_dark_energy', 'U63:scalar_axion', 'U63:scalar_dark_energy']

## Containers (fit windows a derivation must land in): {'open': 36, 'empty': 1}
- knob_tauY: window (87.9, 92.61) -> derive tauY_derived (G33)
- knob_branch: window (1e-06, 0.003989) -> derive branch_derived (G27)
- knob_MN3: window (3718000000000.0, 1e+17) -> derive MN3_derived (G49)
- knob_cpAD: window (0.0387, 1.0) -> derive cpAD_derived (G24)
- knob_eps_up: window (0.0001, 1.0) -> derive eps_up_derived (G48)
- knob_eps_down: window (0.0001, 1.0) -> derive eps_down_derived (G48)
- knob_eps_lepton: window (0.0001, 1.0) -> derive eps_lepton_derived (G48)
- knob_q_up: window (0.1, 3.0) -> derive q_up_derived (G48)
- knob_q_down: window (0.1, 3.0) -> derive q_down_derived (G48)
- knob_q_lepton: window (0.1, 3.0) -> derive q_lepton_derived (G48)
- knob_MN2: window (100000000000.0, 1000000000000000.0) -> derive MN2_derived (G49)
- knob_btau: window (1.215, 2.214) -> derive btau_derived (G48)
- knob_ckm12: window (0.1801, 0.2701) -> derive ckm12_derived (G48)
- knob_ckm23: window (0.03354, 0.05032) -> derive ckm23_derived (G48)
- knob_ckm13: window (0.00296, 0.00444) -> derive ckm13_derived (G48)
- knob_ckmd: window (0.139, 2.139) -> derive ckmd_derived (G48)
- knob_pmns12: window (0.2429, 0.3643) -> derive pmns12_derived (G49)
- knob_pmns13: window (0.01756, 0.02634) -> derive pmns13_derived (G49)
- knob_pmns23: window (0.461, 0.661) -> derive pmns23_derived (G49)
- knob_nuCP: window (1.0, 359.0) -> derive nuCP_derived (G49)
- knob_n_dark: window (0.001923, 0.01408) -> derive n_dark_derived (G57)
- knob_Li7: window (2.406, 5.594) -> derive Li7_derived (G58)
- knob_OmegaL: window (0.6701, 0.6993) -> derive OmegaL_derived (G45)
- knob_S8: window (0.02284, 0.03116) -> derive S8_derived (G22)
- knob_beta: window (0.01, 1.0) -> derive beta_derived (G59)
- knob_W0flux: window (0.5, 1.0) -> derive W0flux_derived (G26)
- knob_NO3: window (0.5, 64.0) -> derive NO3_derived (G60)
- knob_EWSB: window (1e-12, 7.088e-06) -> derive EWSB_derived (G44)
- knob_hid: window (0.001, 1000.0) -> derive hid_derived (G61)
- knob_w0: window (-0.8417, -0.7333) -> derive w0_derived (G62)
- knob_wa: window (-1.0, -0.5) -> derive wa_derived (G62)
- knob_dark_sign: window (1.0, 1.0) -> derive dark_sign_derived (G27)
- knob_zGM: window (4.12, 10.0) -> derive zGM_derived (G63)
- knob_zD: window (0.001, 0.08163) -> derive zD_derived (G27)
- knob_B: window (7.116e-16, 9.935e-10) -> derive B_derived (G64)
- knob_mgD: window (1.518e-13, 0.1) -> derive mgD_derived (G65)
- knob_M1: EMPTY - no value works; a different mechanism is needed (G24)

## Breath
- not solid both ways (two homes or leaning): []
- couplings between rings (joint breath): []
- containers pressed against their box edge (box may be too small): []

## Gap map: {'open': 247, 'working': 1, 'closed': 70}
## Teething: {'T2 wiring': "unwired dials []; loose data/strings ['pann_planck', 'tau_reion']", 'T8 mirror': "differ ['gates.py', 'live_board.py', 'controls.py', 'data_registry.json']; not in repo []"}