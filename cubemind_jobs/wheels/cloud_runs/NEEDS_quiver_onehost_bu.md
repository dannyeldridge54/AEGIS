# What the engine says it needs — `quiver_onehost_bu`

## Gates: 65/126 closed
- open slits by check: {'4 derived': 27, '7 lit': 42, '1 sourced': 9}
- inputs still to DERIVE (lenses waiting on each): {'p': 14, 'fermion_model': 9, 'W0': 2, 'beta_calibrated': 1, 'dark_mismatch': 1, 'eps_centre': 1}
- lenses not IN (the physics walls): ['U19:DH19', 'U19:Yp19', 'U22:hidden_EFT', 'U24:Neff', 'U36:O3_poles', 'U36:W0_explicit', 'U36:asymmetry_tuning', 'U36:birefringence', 'U36:matter_asymmetry', 'U39:lvs_barrier', 'U39:r_prediction', 'U40:nu_inverse', 'U40:nu_osc_scale', 'U41:leptogenesis', 'U42:CKM', 'U42:PMNS', 'U42:down_masses', 'U42:lepton_masses', 'U42:nu_split', 'U42:up_masses', 'U43:neutron_lifetime_beam', 'U44:BBN_elements_Li7H', 'U44:dark_energy_Omega_Lambda', 'U48:extra_radiation', 'U48:lensing_S8_DES', 'U4:n_s', 'U50:sound', 'U53:a2_a3_meet', 'U53:hypercharge_D7', 'U53:sin2w', 'U56:alpha_MZ', 'U57:cores', 'U57:cores_ions', 'U57:plasma', 'U58:drift', 'U59:coupled', 'U60:moduli_axionDR', 'U60:moduli_split', 'U61:IGMF', 'U62:desi_dark_energy', 'U63:scalar_axion', 'U63:scalar_dark_energy']

## Containers (fit windows a derivation must land in): {'open': 37}
- knob_tauY: window (1.0, 10000.0) -> derive tauY_derived (G33)
- knob_branch: window (1e-06, 1.0) -> derive branch_derived (G27)
- knob_MN3: window (10000000000.0, 1e+17) -> derive MN3_derived (G49)
- knob_cpAD: window (0.001, 1.0) -> derive cpAD_derived (G24)
- knob_eps_up: window (0.0001, 1.0) -> derive eps_up_derived (G48)
- knob_eps_down: window (0.0001, 1.0) -> derive eps_down_derived (G48)
- knob_eps_lepton: window (0.0001, 1.0) -> derive eps_lepton_derived (G48)
- knob_q_up: window (0.1, 3.0) -> derive q_up_derived (G48)
- knob_q_down: window (0.1, 3.0) -> derive q_down_derived (G48)
- knob_q_lepton: window (0.1, 3.0) -> derive q_lepton_derived (G48)
- knob_MN2: window (100000000000.0, 1000000000000000.0) -> derive MN2_derived (G49)
- knob_btau: window (1.215, 2.214) -> derive btau_derived (G48)
- knob_ckm12: window (0.1801, 0.2698) -> derive ckm12_derived (G48)
- knob_ckm23: window (0.03354, 0.05026) -> derive ckm23_derived (G48)
- knob_ckm13: window (0.002981, 0.004435) -> derive ckm13_derived (G48)
- knob_ckmd: window (0.1397, 2.127) -> derive ckmd_derived (G48)
- knob_pmns12: window (0.2452, 0.362) -> derive pmns12_derived (G49)
- knob_pmns13: window (0.01768, 0.02631) -> derive pmns13_derived (G49)
- knob_pmns23: window (0.466, 0.661) -> derive pmns23_derived (G49)
- knob_nuCP: window (1.0, 1.0) -> derive nuCP_derived (G49)
- knob_n_dark: window (0.001926, 0.01407) -> derive n_dark_derived (G57)
- knob_Li7: window (2.408, 5.547) -> derive Li7_derived (G58)
- knob_OmegaL: window (0.6722, 0.6972) -> derive OmegaL_derived (G45)
- knob_S8: window (0.02289, 0.03103) -> derive S8_derived (G22)
- knob_beta: window (0.01, 1.0) -> derive beta_derived (G59)
- knob_W0flux: window None -> derive W0flux_derived (G26)
- knob_NO3: window None -> derive NO3_derived (G60)
- knob_EWSB: window (1e-12, 1.0) -> derive EWSB_derived (G44)
- knob_M1: window (10000000.0, 100000000000000.0) -> derive M1_derived (G24)
- knob_hid: window (0.001, 1000.0) -> derive hid_derived (G61)
- knob_w0: window (-0.8417, -0.7333) -> derive w0_derived (G62)
- knob_wa: window (-1.0, -0.5) -> derive wa_derived (G62)
- knob_dark_sign: window (0.0, 1.0) -> derive dark_sign_derived (G27)
- knob_zGM: window (4.099, 10.0) -> derive zGM_derived (G63)
- knob_zD: window (0.001, 0.08146) -> derive zD_derived (G27)
- knob_B: window (7.116e-16, 9.935e-10) -> derive B_derived (G64)
- knob_mgD: window (2.472e-15, 0.1) -> derive mgD_derived (G65)

## Breath
- not solid both ways (two homes or leaning): ['knob_nuCP']
- couplings between rings (joint breath): ['knob_zGM', 'dark_mismatch', 'knob_tauY', 'lamHD', 'knob_mgD', 'knob_M1']
- containers pressed against their box edge (box may be too small): []

## Gap map: {'open': 267, 'closed': 11}
## Teething: {'T2 wiring': "unwired dials []; loose data/strings ['infl_Nstar_converged']"}