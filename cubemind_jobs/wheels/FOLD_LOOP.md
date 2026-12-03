# Fold loop (C437): fold in -> lens -> fit -> derive ticket -> perturb -> fold back

Teeth {'T1_5pct': [('2/1*pi^1', 3, 0.226, False), ('6/1', 3, 0.226, False), ('2/3*g_s^-1', 5, 0.683, False), ('1/2*pi^-1*Vol^(1/3)', 5, 0.683, False), ('2/1*pi^-1*g_s^-1', 5, 0.683, False)], 'T1': True, 'T1_detail': [('2/1*pi^1', 3, 0.104, False), ('2/3*g_s^-1', 5, 0.426, False), ('6/1*pi^2*g_s^1', 9, 0.988, False), ('3/2*pi^-2*Vol^(1/3)', 9, 0.988, False), ('2/13*Vol^(1/3)', 10, 1.0, False)], 'T1b_reported': {'light': 'U12h:higgs_tanb', 'input': 'seq_power', 'outcome': 'LENS-WEAK', 'cands': [('1/1*g_s^-1', 0.658), ('8/1', 0.759), ('2/1*pi^1', 0.759), ('6/1', 0.759), ('5/1', 0.759)]}, 'T2': True, 'T2_detail': {'factor': 0.408248290463863, 'cands': [('2/5', 4), ('4/1*g_s^1', 4), ('1/8*pi^1', 5), ('3/8', 5), ('4/1*pi^-2', 6)]}, 'T3': True}; 28.8 s. Nothing here is DERIVED.

| light | status | last step |
|---|---|---|
| U36:O3_poles | MECHANISM-SWITCH | {"step": "FOLD", "input": "knob_NO3", "result": "discrete switch 0.0 -> 1.0 turns it IN (mechanism choice, not a number)"} |
| U36:asymmetry_tuning | MECHANISM-SWITCH | {"step": "FOLD", "input": "AD_tuning_P", "result": "discrete switch 0.0 -> 1.0 turns it IN (mechanism choice, not a number)"} |
| U36:birefringence | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U36 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['beta_c_gamma', 'beta_dtheta', 'beta_calibrated', 'strings_scale', 'W0_explicit', 'rotation_mechanism', 'knob_beta', 'knob_W0flux', 'knob_NO3', 'AD_tuning_P']"} |
| U36:matter_asymmetry | MECHANISM-SWITCH | {"step": "FOLD", "input": "rotation_mechanism", "result": "discrete switch 0.0 -> 1.0 turns it IN (mechanism choice, not a number)"} |
| U39:lvs_barrier | CONFLICT | turning it IN breaks U12h:higgs_tanb, U13:stability, U38:soft_scale, U60:moduli_last, U9w:window |
| U41:leptogenesis | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U41 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['theta_a', 'quiver_flavour_corr', 'knob_M1']"} |
| U42:CKM | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U42 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'kno |
| U42:PMNS | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U42 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'kno |
| U42:down_masses | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U42 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'kno |
| U42:lepton_masses | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U42 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'kno |
| U42:nu_split | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U42 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'kno |
| U42:up_masses | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U42 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'kno |
| U43:neutron_lifetime_beam | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U43 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['tanb_in', 'knob_n_dark']"} |
| U44:BBN_elements_Li7H | MECHANISM-SWITCH | {"step": "FOLD", "input": "knob_Li7", "result": "discrete switch 0.0 -> 3.0 turns it IN (mechanism choice, not a number)"} |
| U44:dark_energy_Omega_Lambda | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U44 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['theta_a', 'knob_Li7', 'knob_OmegaL']"} |
| U48:extra_radiation | UPSTREAM-U60 | {"step": "UPSTREAM", "input": "dN_axion", "producer": "U60"} |
| U48:lensing_S8_DES | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U48 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['dD_nu', 'mp_scale', 'knob_S8']"} |
| U50:sound | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U50 turns it IN over x10^+-3 (pairs tried); discrete switches present: []"} |
| U53:hypercharge_D7 | CANDIDATE-FIX | [lens weak p_LE 0.99] hyperD7_dev x 1/1*Vol^(-1/3) (= 0.02458); fit 1.00, robust 1.00, board net -1 |
| U53:sin2w | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U53 turns it IN over x10^+-3 (pairs tried); discrete switches present: []"} |
| U55:knob_down | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U55 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'lepton_circulant']"} |
| U55:knob_lepton | MECHANISM-SWITCH | {"step": "FOLD", "input": "lepton_circulant", "result": "discrete switch 0.0 -> 1.0 turns it IN (mechanism choice, not a number)"} |
| U55:knob_up | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U55 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'lepton_circulant']"} |
| U56:alpha_MZ | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U56 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_q_up', 'knob_q_down']"} |
| U58:drift | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U58 turns it IN over x10^+-3 (pairs tried); discrete switches present: []"} |
| U59:coupled | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U59 turns it IN over x10^+-3 (pairs tried); discrete switches present: []"} |
| U60:moduli_axionDR | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U60 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_zGM', 'knob_zD', 'quiver_higgs', 'nH_quiver', 'sfermion_channel', 'dark_higgs_pairs']"} |
| U61:IGMF | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U61 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['knob_zGM', 'knob_B', 'quiver_higgs', 'nH_quiver', 'sfermion_channel']"} |
| U62:desi_dark_energy | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U62 turns it IN over x10^+-3 (pairs tried); discrete switches present: []"} |
| U63:scalar_axion | CONFLICT | turning it IN breaks U49:chronometers, U51:growth |
| U63:scalar_dark_energy | CONFLICT | turning it IN breaks U49:chronometers, U51:growth |
| U76:cmb_spectra | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U76 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['infl_ns']"} |
| U83:pi0_BBN | MECHANISM-SWITCH | {"step": "FOLD", "input": "dark_U1_massless", "result": "discrete switch 0.0 -> 1.0 turns it IN (mechanism choice, not a number)"} |
| U83:relic | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U83 turns it IN over x10^+-3 (pairs tried); discrete switches present: ['dark_U1_massless', 'knob_etaD', 'dark_qD_set']"} |
| U83:relic_pion | MECHANISM-SWITCH | {"step": "FOLD", "input": "dark_U1_massless", "result": "discrete switch 0.0 -> 1.0 turns it IN (mechanism choice, not a number)"} |
| U84:nu_osc_scale | STRUCTURAL | {"step": "STRUCTURAL", "new_mechanism_ticket": "no input of U84 turns it IN over x10^+-3 (pairs tried); discrete switches present: []"} |
| U86:proton | CONFLICT | turning it IN breaks U12h:higgs_tanb, U13:stability, U38:soft_scale, U45:LVS_closure, U60:moduli_last, U82:vac_budget, U9w:window |
| U87:gauge_abs | CONFLICT | turning it IN breaks U45:LVS_closure, U82:vac_budget |

## Requirement windows (factor on the input that turns the light IN; a scan-edge value 0.001 or 1000 means the window is one-sided)
- U39:lvs_barrier: m32 (lead 8.92e+12) x [48.7, 1e+03]
- U48:extra_radiation: dN_axion (lead 1.43) x [0.001, 0.0533]
- U53:hypercharge_D7: hyperD7_dev (lead 0.387) x [0.001, 0.514]
- U63:scalar_axion: w0_thread (lead -1) x [0.001, 0.991]
- U63:scalar_dark_energy: w0_thread (lead -1) x [0.001, 0.991]
- U86:proton: gs_m (lead 0.106) x [0.001, 0.661]
- U86:proton: seq_power (lead 0.75) x [0.001, 0.396]
- U86:proton: m32 (lead 8.92e+12) x [151, 1e+03]
- U86:proton: Vol (lead 6.73e+04) x [0.001, 0.00125]
- U87:gauge_abs: gs_m (lead 0.106) x [0.001, 0.239]

Status counts: {'MECHANISM-SWITCH': 7, 'STRUCTURAL': 24, 'CONFLICT': 5, 'UPSTREAM-U60': 1, 'CANDIDATE-FIX': 1}
