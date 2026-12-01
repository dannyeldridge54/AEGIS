# Full gap table — `quiver_mirror`

Counts: {'walls': 21, 'uncontained': 2, 'containers': {'n/a': 2, 'open': 30, 'empty': 1}, 'assumptions': 5, 'targets': 3, 'goalposts_open': 21, 'registry_unread': 9, 'registry_stale': 74}

## Walls (lenses not IN)
| lens | light | held by | kind of work |
|---|---|---|---|
| U22:hidden_EFT | EDGE | knob_hid | unclassified |
| U29:breaking_during_inflation | EDGE | **UNCONTAINED** | theory - PS breaking during inflation rests on the assumption dial c_H |
| U36:W0_explicit | EDGE | knob_W0flux | tool - an explicit flux vacuum for W0 (G26) |
| U36:birefringence | EDGE | knob_beta | mechanism - a rolling axion for the CMB twist |
| U38:radiative_EWSB | EDGE | knob_EWSB | derivation - the sign of the soft terms for radiative EWSB (G44) |
| U41:leptogenesis | EDGE | knob_M1, knob_cpAD | mechanism - leptogenesis; knob_M1 is EMPTY (G24) |
| U42:CKM | EDGE | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:PMNS | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:down_masses | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:lepton_masses | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:nu_split | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:up_masses | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U43:neutron_lifetime_beam | EDGE | knob_n_dark | unclassified |
| U44:BBN_elements_Li7H | OUT | knob_Li7 | unclassified |
| U44:dark_energy_Omega_Lambda | EDGE | knob_OmegaL | unclassified |
| U48:lensing_S8_DES | OUT | knob_S8 | unclassified |
| U50:sound | EDGE | knob_w0, knob_wa | unclassified |
| U57:cores | OUT | dark_mismatch, p | dial - dark_mismatch window (+ G65) |
| U57:cores_ions | OUT | dark_mismatch | dial - dark_mismatch window (+ G65) |
| U57:plasma | OUT | **UNCONTAINED** | mechanism - a dark photon mass screens the dark plasma (G65) |
| U58:drift | OUT | knob_w0, knob_wa | dial - extra radiation or evolving dark energy (C183/C184) |

## Containers
| knob | status | window | goalpost |
|---|---|---|---|
| knob_tauY | n/a | None | G33 |
| knob_branch | open | [1e-06, 0.006399327362894828] | G27 |
| knob_MN3 | open | [5341846168019.004, 5826766478734.917] | G49 |
| knob_cpAD | open | [0.8250055082511721, 1.0] | G24 |
| knob_eps_up | open | [0.0001, 1.0] | G48 |
| knob_eps_down | open | [0.0001, 1.0] | G48 |
| knob_eps_lepton | open | [0.050670957920210626, 0.06839731642965452] | G48 |
| knob_q_up | open | [1.054779591242301, 1.0621605228174669] | G48 |
| knob_q_down | open | [0.6269885479912256, 0.6303735222290919] | G48 |
| knob_q_lepton | open | [0.7233179355831789, 0.7503295378995812] | G48 |
| knob_MN2 | open | [100000000000.0, 1000000000000000.0] | G49 |
| knob_btau | open | [0.3, 10.0] | G48 |
| knob_ckm12 | open | [0.02, 0.6] | G48 |
| knob_ckm23 | open | [0.003, 0.3] | G48 |
| knob_ckm13 | open | [0.0001, 0.05] | G48 |
| knob_ckmd | open | [0.1, 3.1] | G48 |
| knob_pmns12 | open | [0.05, 0.9] | G49 |
| knob_pmns13 | open | [0.001, 0.2] | G49 |
| knob_pmns23 | open | [0.1, 0.9] | G49 |
| knob_nuCP | open | [1.0, 359.0] | G49 |
| knob_n_dark | open | [0.0019226982579441483, 0.014077020471613709] | G57 |
| knob_Li7 | open | [2.405999722516165, 5.593985729935206] | G58 |
| knob_OmegaL | open | [0.6701005859375, 0.6992998046874999] | G45 |
| knob_S8 | open | [0.022836674998630003, 0.031161340554473903] | G22 |
| knob_beta | open | [0.16300362610305158, 0.3909920875675212] | G59 |
| knob_W0flux | open | [0.5, 1.0] | G26 |
| knob_NO3 | n/a | None | G60 |
| knob_EWSB | open | [1e-12, 1.0] | G44 |
| knob_M1 | empty | None | G24 |
| knob_hid | open | [0.001, 0.5356023780947232] | G61 |
| knob_w0 | open | [-1.0583333333333336, -0.30000000000000004] | G62 |
| knob_wa | open | [-2.1666666666666665, -0.16666666666666652] | G62 |
| knob_dark_sign | open | [1.0, 1.0] | G27 |

## Assumption dials: ['beta_calibrated', 'cS', 'c_H', 'c_tree', 'rho_w']
## Targets: ['KL_bound', 'N_star', 'vol_balance_max']
## Unwired: none

## Goalposts still open
- G01 3 families, no exotics: ['U30:PS_to_SM_library']
- G05 volume balance: ['U35:volume_balance']
- G06 inflation n_s, r: ['U37:fibre_ns', 'U37:fibre_r']
- G08 radiative EWSB at the weak scale: ['U38:radiative_EWSB']
- G09 neutrino masses: ['U34:neutrino_mass']
- G10 neutrino mixing theta12: ['U4:theta12']
- G11 dark matter identity + abundance: ['U33:dark_abundance', 'U34:dark_abundance_band', 'U31:hidden_weak']
- G13 explicit flux W0 (twist / torsion): ['U36:W0_explicit']
- G14 thread static after inflation: ['U37:fibre_visible']
- G15 birefringence: ['U36:birefringence']
- G16 dark energy evolution: ['U18:PantheonP', 'U18:Union3', 'U18:DESY5']
- G21 flavour hierarchy (masses, CKM, PMNS): ['U42:up_masses', 'U42:down_masses', 'U42:lepton_masses', 'U42:CKM', 'U42:PMNS']
- G22 lensing S8 (dark wall vs DES): ['U48:lensing_S8_DES']
- G23 lithium-7: ['U44:BBN_elements_Li7H']
- G24 matter asymmetry eta_B (both walls): ['U41:leptogenesis']
- G25 Hubble mass of the PS field c_H > 0: ['U29:breaking_during_inflation']
- G26 explicit W0 in 10-100 at g_s = 0.12: ['U36:W0_explicit']
- G30 dark energy from the geometry: ['U18:PantheonP', 'U18:Union3', 'U18:DESY5', 'U50:sound']
- G32 dP3 18-field superpotential -> Yukawas: ['U42:up_masses', 'U42:down_masses', 'U42:lepton_masses', 'U42:CKM']
- G48 quartic superpotential at the dP3 point (hierarchy source): ['U42:up_masses', 'U42:down_masses']
- G49 leptons at the dP3 point: ['U42:lepton_masses', 'U42:PMNS']

## Registry data no unit reads (9): ['COB_excess_nW', 'DESI_w0wa_DESY5', 'DESI_w0wa_PantheonP', 'DESI_w0wa_Union3', 'FIRAS_mu_95', 'FIRAS_y_95', 'alpha_s_lattice', 'm_tau_over_m_mu', 'tau_reio']
## Registry data older than 2025-06 (74): [('BR_h_inv_95', '2023'), ('COB_excess_nW', '2024-07'), ('DESI_w0wa_DESY5', '2025-03'), ('DESI_w0wa_PantheonP', '2025-03'), ('DESI_w0wa_Union3', '2025-03'), ('EP_eta_microscope', '2022'), ('E_H_ion', '2024'), ('EotWash_lambda_um', '2020'), ('FIRAS_mu_95', '1996'), ('FIRAS_y_95', '1996'), ('GW_speed_bound', '2017'), ('Gmu_cosmic_strings_max', '2023'), ('H2_2Be_eV', '1979'), ('H2_D0_eV', '2010'), ('H2_Te_B_eV', '1979'), ('H2_bond_A', '2010'), ('H2_omega_e_eV', '1979'), ('He4_BperA_MeV', '2021'), ('He4_radius_fm', '2021'), ('IGMF_lower_G', '2023-06'), ('KL_mue_90', '1998'), ('Li7_H', '2024-06'), ('Li7_H_SBBN', '2024-06'), ('Li7_H_diffusion', '2006'), ('M_W', '2024-06'), ('NANOGrav_A_GWB', '2023'), ('OH_bond_A', '1956'), ('Omega_L', '2018'), ('S8_DESY3', '2022'), ('S8_Planck', '2018'), ('T_cmb', '2009'), ('Vud', '2020-10'), ('a0_A', '2024'), ('a_e', '2023-02'), ('a_mu_SM', '2025-05'), ('alpha2_inv_MZ', '2024'), ('alpha_dot_over_alpha', '2021'), ('alpha_inv', '2024-05'), ('beta_birefringence_deg', '2025'), ('beta_iso_axion', '2018'), ('cRinf_Hz', '2024-05'), ('d_e_90', '2023-07'), ('d_n_90', '2020-02'), ('dalpha_quasar', '2022'), ('dm3l', '2024-10'), ('dmu_methanol', '2013'), ('gA_lambda', '2024-06'), ('g_p', '2024-05'), ('ice_a_A', '2000'), ('ice_sub_eV', '2005'), ('m_bb_90', '2024-06'), ('m_e_MeV', '2024-05'), ('m_n_minus_m_p', '2024-05'), ('m_p_GeV', '2024'), ('m_tau_over_m_mu', '2024'), ('me_over_mp', '2024-05'), ('monopole_flux_90', '2002'), ('mu_e_gamma_90', '2025-04'), ('nnbar_free_90', '1994'), ('nu_21cm', '1971'), ('omega_c', '2018'), ('omega_m', '2018'), ('proton_e_pi0_90', '2020-12'), ('r_p', '2024-05'), ('running', '2025-03'), ('s2th13', '2024-10'), ('s2th23', '2024-10'), ('sin2w_MZ', '2024'), ('sum_mnu_95', '2025-03'), ('sum_mnu_95_w0wa', '2025-03'), ('tau_n_beam', '2013-11'), ('tau_n_bottle', '2021-10'), ('tau_reio', '2018-07'), ('z_star', '2018')]