# Node dials (C436): the fold-in on each failing node's own dials

Teeth {'T1': True, 'T2': True, 'T3': True}; lead OUT+EDGE 34; 185 dials, 898 single + 241 pair evaluations, 6.4 s.
A value that turns a light IN is a REQUIREMENT, not a derivation. board net = change in OUT+EDGE count (negative = net gain).

| light | class | movers | best fixers (dial [tier] lead -> needed, board net) |
|---|---|---|---|
| U36:O3_poles | FIX-KNOB | knob_NO3 | knob_NO3 [KNOB] 0 -> 1 (-1) |
| U36:birefringence | NO-SINGLE-DIAL | - | - |
| U39:lvs_barrier | NO-SINGLE-DIAL | - | - |
| U41:leptogenesis | NO-SINGLE-DIAL | knob_M1, T_rh | - |
| U42:CKM | NO-SINGLE-DIAL | fermion_model, knob_eps_up | - |
| U42:PMNS | NO-SINGLE-DIAL | fermion_model, knob_eps_up | - |
| U42:down_masses | NO-SINGLE-DIAL | fermion_model, knob_eps_up | - |
| U42:lepton_masses | NO-SINGLE-DIAL | fermion_model, knob_eps_up | - |
| U42:nu_split | FIX-KNOB | fermion_model, knob_eps_up | fermion_model [KNOBS] 5 -> 4 (-1) |
| U42:up_masses | NO-SINGLE-DIAL | fermion_model, knob_eps_up | - |
| U43:neutron_lifetime_beam | NO-SINGLE-DIAL | knob_n_dark | - |
| U44:BBN_elements_Li7H | FIX-KNOB | knob_Li7 | knob_Li7 [KNOBS] 0 -> 3 (-1) |
| U44:dark_energy_Omega_Lambda | NO-SINGLE-DIAL | - | - |
| U48:extra_radiation | NO-SINGLE-DIAL | xi_D, T_rh, knob_zGM | - |
| U48:lensing_S8_DES | NO-SINGLE-DIAL | knob_S8 | - |
| U50:sound | NO-SINGLE-DIAL | coupled_de | - |
| U53:hypercharge_D7 | NO-SINGLE-DIAL | - | - |
| U53:sin2w | NO-SINGLE-DIAL | - | - |
| U55:knob_down | NO-SINGLE-DIAL | - | - |
| U55:knob_lepton | NO-SINGLE-DIAL | - | - |
| U55:knob_up | NO-SINGLE-DIAL | - | - |
| U58:drift | NO-SINGLE-DIAL | coupled_de | - |
| U59:coupled | NO-SINGLE-DIAL | coupled_de | - |
| U60:moduli_axionDR | NO-SINGLE-DIAL | knob_zGM | - |
| U61:IGMF | NO-SINGLE-DIAL | knob_B | - |
| U62:desi_dark_energy | FIX-DERIVED | coupled_de | coupled_de [RAILS] 0 -> 1 (-1) |
| U63:scalar_axion | NO-SINGLE-DIAL | - | - |
| U76:cmb_spectra | NO-SINGLE-DIAL | - | - |
| U83:pi0_BBN | NO-SINGLE-DIAL | - | - |
| U83:relic | NO-SINGLE-DIAL | - | - |
| U83:relic_pion | FIX-TUNED | dark_U1_massless, xi_D | dark_U1_massless [TUNED] 0 -> 1 (-1) |
| U84:nu_osc_scale | NO-SINGLE-DIAL | - | - |
| U86:proton | NO-SINGLE-DIAL | - | - |
| U87:gauge_abs | NO-SINGLE-DIAL | - | - |

Classes: {'FIX-KNOB': 3, 'NO-SINGLE-DIAL': 29, 'FIX-DERIVED': 1, 'FIX-TUNED': 1}

## S5 node-local fold (DEVIATIONS D1-D2): each failing light's own unit, one input at a time

| light | class | inputs that turn it IN: input [role] lead -> needed (x factor) |
|---|---|---|
| U36:O3_poles | NODE-FIXABLE-DIAL | N_O3 [geometry] -1 -> 1 (x-1); knob_NO3 [string] 0 -> 1 |
| U36:asymmetry_tuning | NODE-FIXABLE-DIAL | AD_tuning_P [string] 0 -> 1 |
| U36:birefringence | NODE-STUCK | pair ['beta_calibrated', 'knob_beta']: 0 hits, e.g. [] |
| U36:matter_asymmetry | NODE-FIXABLE-DIAL | rotation_mechanism [string] 0 -> 1 |
| U39:lvs_barrier | NODE-FIXABLE-DIAL | m32 [string] 8.92e+12 -> 5.02e+14 (x56.2); vol_stab_inf [string] 0 -> 1 |
| U41:leptogenesis | NODE-STUCK | pair ['knob_M1', 'M_s_in']: 0 hits, e.g. [] |
| U42:CKM | NODE-STUCK | pair ['fermion_model', 'knob_eps_up']: 0 hits, e.g. [] |
| U42:PMNS | NODE-STUCK | pair ['fermion_model', 'Vol']: 0 hits, e.g. [] |
| U42:down_masses | NODE-STUCK | pair ['fermion_model', 'Vol']: 0 hits, e.g. [] |
| U42:lepton_masses | NODE-STUCK | pair ['fermion_model', 'Vol']: 0 hits, e.g. [] |
| U42:nu_split | NODE-STUCK | pair ['fermion_model', 'Vol']: 0 hits, e.g. [] |
| U42:up_masses | NODE-STUCK | pair ['fermion_model', 'Vol']: 0 hits, e.g. [] |
| U43:neutron_lifetime_beam | NODE-STUCK | pair ['knob_n_dark', 'm32']: 0 hits, e.g. [] |
| U44:BBN_elements_Li7H | NODE-FIXABLE-KNOB | knob_Li7 [string] 0 -> 3 |
| U44:dark_energy_Omega_Lambda | NODE-STUCK | pair ['knob_OmegaL', 'M_s_in']: 0 hits, e.g. [] |
| U48:extra_radiation | NODE-FIXABLE-UPSTREAM | dN_axion [upstream:U60] 1.43 -> 0.0452 (x0.0316) |
| U48:lensing_S8_DES | NODE-STUCK | pair ['mp_scale', 'xi_D']: 0 hits, e.g. [] |
| U50:sound | NODE-STUCK | pair ['w0_thread', 'wa_thread']: 0 hits, e.g. [] |
| U53:hypercharge_D7 | NODE-FIXABLE-DIAL | hyperD7_dev [string] 0.387 -> 0.122 (x0.316) |
| U53:sin2w | NODE-STUCK | pair ['sin2w_pred', 'a23_split']: 0 hits, e.g. [] |
| U55:knob_down | NODE-STUCK | pair ['Vol', 'knob_eps_up']: 0 hits, e.g. [] |
| U55:knob_lepton | NODE-FIXABLE-DIAL | lepton_circulant [master] 0 -> 1 |
| U55:knob_up | NODE-STUCK | pair ['Vol', 'knob_eps_up']: 0 hits, e.g. [] |
| U56:alpha_MZ | NODE-STUCK | pair ['Vol', 'alphaEM_inv_MZ']: 0 hits, e.g. [] |
| U58:drift | NODE-STUCK | pair ['w0_thread', 'wa_thread']: 0 hits, e.g. [] |
| U59:coupled | NODE-STUCK | pair ['w0_thread', 'wa_thread']: 0 hits, e.g. [] |
| U60:moduli_axionDR | NODE-STUCK | pair ['m32', 'Vol']: 0 hits, e.g. [] |
| U61:IGMF | NODE-STUCK | pair ['m32', 'Vol']: 0 hits, e.g. [] |
| U62:desi_dark_energy | NODE-STUCK | pair ['w0_thread', 'wa_thread']: 0 hits, e.g. [] |
| U63:scalar_axion | NODE-FIXABLE-DIAL | w0_thread [string] -1 -> -0.562 (x0.562); coupled_dphi [string] 0 -> 1 |
| U63:scalar_dark_energy | NODE-FIXABLE-DIAL | w0_thread [string] -1 -> -0.562 (x0.562); coupled_dphi [string] 0 -> 1 |
| U76:cmb_spectra | NODE-STUCK | pair ['infl_ns', 'r_infl']: 0 hits, e.g. [] |
| U83:pi0_BBN | NODE-FIXABLE-DIAL | dark_U1_massless [string] 0 -> 1 |
| U83:relic | NODE-STUCK | pair ['knob_etaD', 'dark_qD_set']: 0 hits, e.g. [] |
| U83:relic_pion | NODE-FIXABLE-DIAL | dark_U1_massless [string] 0 -> 1 |
| U84:nu_osc_scale | NODE-STUCK | pair ['M_s_in', 'm32']: 0 hits, e.g. [] |
| U86:proton | NODE-FIXABLE-DIAL | gs_m [string] 0.106 -> 0.0599 (x0.562); seq_power [string] 0.75 -> 0.237 (x0.316); m32 [string] 8.92e+12 -> 1.59e+15 (x178); Vol [string] 6.73e+04 -> 67.3 (x0.001) |
| U87:gauge_abs | NODE-FIXABLE-DIAL | gs_m [string] 0.106 -> 0.0189 (x0.178) |

S5 classes: {'NODE-FIXABLE-DIAL': 12, 'NODE-STUCK': 24, 'NODE-FIXABLE-KNOB': 1, 'NODE-FIXABLE-UPSTREAM': 1}

## Reading (the 9 required failures, as requirements; every value is a target, not a derivation)
| required failure | what the node itself needs (S5) | where that requirement lands |
|---|---|---|
| volume hold (U39) | m32 x56 (8.9e12 -> 5.0e14 GeV) at fixed H_inf, or the volume-stabilised-inflation switch on (the TUNED infl_vol_coupling) | moduli sector: a heavier gravitino or a coupling that holds Vol during inflation |
| baryogenesis (U36, U41) | U36 turns IN only with a mechanism switch (AD_tuning_P or rotation_mechanism = 1); U41 stuck over M_s, H_inf, T_rh x10^+-3 (only knob_M1 moves it) | a new source (Affleck-Dine / axion rotation) - discrete choice, not a number |
| gauge absolute (U87) | g_s 0.106 -> 0.019 (x0.18) | conflicts with the flux budget (needs g_s >= 0.54, C434) and with U86 (g_s <= 0.06): the g_s ladder below |
| hypercharge (U53) | hyperD7_dev 0.387 -> 0.122 (x0.32) | D7 U(1) mixing; the selection table (C436 agent SEL) shows the D3-only hypercharge is anomalous, so D7 U(1)s are required |
| neutrino scale (U84) | no input moves it over x10^+-3 (M_s, m32, Vol, g_s) | structural: Weinberg operator and N N are exact zeros of the quiver (SEL table); needs the E3/LVS Weinberg route |
| dark radiation (U48 via U60) | U48 IN if dN_axion (from U60) x0.032 (1.43 -> 0.045); U60 itself moves under none of its 10 inputs over x10^+-3 | moduli -> axion branching must drop ~30x: an extra visible decay channel of the volume modulus |
| dark pions (U83) | dark_U1_massless 0 -> 1 (already the TUNED setting) | stays TUNED until the dark U(1) is derived |
| flavour (U42) | only fermion_model moves it (21 flips, none IN); Vol and 20 knobs do nothing single or in pairs | structural: the toric superpotential shape (SEL table) |
| dark energy (U62, U58, U59) | w0_thread = -1, wa ~ 0 (no rolling field); U63 IN at w0 -0.56 or coupled_dphi = 1; the S5 grid is too coarse for the DESI (w0, wa) band | needs a thawing field (root 4: no quintessence) |

g_s ladder (pattern P25): U87 wants g_s ~ 0.019, U86 proton wants <= 0.06, the lead sits at 0.106, the flux budget U82 wants >= 0.54. One number, four demands spanning x30: no single vacuum can meet them, so at least one of the gauge, proton or budget formulas must carry a missing factor.
Grid limits: S5 uses one input at a time on fixed grids; lights reported STUCK may turn IN on combinations not scanned. wa_thread (v0 ~ -2e-8) was scanned multiplicatively, which is uninformative.
