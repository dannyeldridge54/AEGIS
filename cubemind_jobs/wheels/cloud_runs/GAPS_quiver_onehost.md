# Full gap table — `quiver_onehost`

Counts: {'walls': 36, 'uncontained': 3, 'containers': {'open': 36, 'empty': 1}, 'assumptions': 5, 'targets': 3, 'goalposts_open': 28, 'registry_unread': 0, 'registry_stale': 0}

## Walls (lenses not IN)
| lens | light | held by | kind of work |
|---|---|---|---|
| U22:hidden_EFT | EDGE | knob_hid | derivation - the hidden sector scale (G61) |
| U36:O3_poles | EDGE | **UNCONTAINED** | tool - O3-plane geometry on the host |
| U36:W0_explicit | EDGE | knob_W0flux | tool - an explicit flux vacuum for W0 (G26) |
| U36:asymmetry_tuning | OUT | **UNCONTAINED** | derivation - AD phase must land within x2 of delta_needed (C217, G24) |
| U36:birefringence | EDGE | knob_beta | mechanism - a rolling axion for the CMB twist |
| U36:matter_asymmetry | OUT | knob_cpAD | derivation - AD diluted by the last modulus decay; L.Hu, thermal and modulus->NN routes fail; udd (n=6) / PS udd nu_H (n=8) overproduce: phase tuning (C213-C217, G24) |
| U39:lvs_barrier | OUT | **UNCONTAINED** | derivation - inflation scale vs the LVS barrier; G49/G50 are one wall (m32 ~60x too high for a modulus inflaton); exit: blow-up branch at g_s ~0.084 on the one-host (n_s -3 sigma, T_rh to derive) (C206-C227) |
| U40:nu_inverse | EDGE | knob_MN3, knob_MN2 | derivation - the heavy neutrino partners (G49) |
| U40:nu_osc_scale | OUT | g_s, knob_MN3 | derivation - the heavy neutrino partners (G49) |
| U41:leptogenesis | EDGE | knob_M1, knob_cpAD | mechanism - leptogenesis; knob_M1 is EMPTY (G24) |
| U42:CKM | EDGE | knob_ckm12, knob_ckm13, knob_ckm23, knob_ckmd | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:PMNS | OUT | knob_pmns12, knob_pmns13, knob_pmns23 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:down_masses | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:lepton_masses | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:nu_split | OUT | knob_MN2 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U42:up_masses | OUT | knob_eps_up, knob_q_up, knob_ckm12, knob_pmns12 | derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows |
| U43:neutron_lifetime_beam | EDGE | knob_n_dark | experiment/mechanism - beam-bottle gap; dark leak closed (C176), knob G57 |
| U44:BBN_elements_Li7H | OUT | knob_Li7 | mechanism - lithium-7 destruction (G58) |
| U44:dark_energy_Omega_Lambda | EDGE | knob_OmegaL | derivation - the vacuum energy Omega_L (G45) |
| U48:extra_radiation | OUT | knob_branch, knob_zGM | derivation - z (G63) |
| U48:lensing_S8_DES | OUT | knob_S8 | mechanism - extra small-scale suppression (G22) |
| U50:sound | EDGE | knob_w0, knob_wa | dial - extra radiation z (C184/C186) or evolving dark energy |
| U53:hypercharge_D7 | OUT | knob_tauY | derivation - tau_Y on the host (G33) |
| U53:sin2w | OUT | knob_tauY | derivation - tau_Y on the host (G33) |
| U56:alpha_MZ | OUT | knob_tauY, p | derivation - tau_Y on the host (G33) |
| U57:cores | OUT | dark_mismatch, knob_mgD | structural - dark plasma ions F 169-433 over the halo bound; alpha_D x9 or a different SIDM carrier needed; a sub-component explains no cores; DAO clear (C201/C213/C220, G65) |
| U57:cores_ions | OUT | dark_mismatch, knob_mgD | structural - dark plasma ions F 169-433 over the halo bound; alpha_D x9 or a different SIDM carrier needed; a sub-component explains no cores; DAO clear (C201/C213/C220, G65) |
| U57:plasma | OUT | knob_mgD | mechanism - a dark photon mass screens the dark plasma (G65) |
| U58:drift | OUT | knob_w0, knob_wa | dial - extra radiation or evolving dark energy (C183/C184) |
| U59:coupled | OUT | knob_wa | unclassified |
| U60:moduli_axionDR | OUT | knob_zGM, knob_zD | derivation - Giudice-Masiero z and the dark coupling (G63/G27) |
| U60:moduli_split | OUT | knob_zD | derivation - Giudice-Masiero z and the dark coupling (G63/G27) |
| U61:IGMF | OUT | knob_B | mechanism - magnetogenesis at a flip (G64) |
| U62:desi_dark_energy | OUT | knob_w0 | dial - evolving dark energy or the axion radiation z (C183/C186) |
| U63:scalar_axion | OUT | knob_w0, knob_wa | mechanism - axion dark energy, c ~ 18 gives the CMB twist |
| U63:scalar_dark_energy | OUT | knob_w0, knob_wa | dial - rolling dark energy as an axion (C194) |

## Containers
| knob | status | window | goalpost |
|---|---|---|---|
| knob_tauY | open | [84.12634564136245, 88.93836585202753] | G33 |
| knob_branch | open | [1e-06, 0.003966511941395795] | G27 |
| knob_MN3 | open | [7998825975995.22, 8814563804191.531] | G49 |
| knob_cpAD | open | [0.001, 1.0] | G24 |
| knob_eps_up | open | [0.0031743645876343156, 0.004269666712781552] | G48 |
| knob_eps_down | open | [0.016186264530921677, 0.0217571448398673] | G48 |
| knob_eps_lepton | open | [0.050670957920210626, 0.06839731642965452] | G48 |
| knob_q_up | open | [1.0770355619523753, 1.0888347615237055] | G48 |
| knob_q_down | open | [0.6382558461090243, 0.6424165779822041] | G48 |
| knob_q_lepton | open | [0.7358326328031066, 0.7625465496326544] | G48 |
| knob_MN2 | open | [18847053138442.31, 21788849725752.03] | G49 |
| knob_btau | open | [1.215100113667656, 2.214041141147945] | G48 |
| knob_ckm12 | open | [0.18008010687044518, 0.2701199574521891] | G48 |
| knob_ckm23 | open | [0.03354419302383059, 0.050315823851729696] | G48 |
| knob_ckm13 | open | [0.002960033798822571, 0.004439990687853252] | G48 |
| knob_ckmd | open | [0.13901611328125002, 2.13896484375] | G48 |
| knob_pmns12 | open | [0.24288110351562503, 0.3643173828124999] | G49 |
| knob_pmns13 | open | [0.017560217879728255, 0.026339809230566356] | G49 |
| knob_pmns23 | open | [0.4610045572916668, 0.661] | G49 |
| knob_nuCP | open | [1.0, 359.0] | G49 |
| knob_n_dark | open | [0.0019226982579441483, 0.014077020471613709] | G57 |
| knob_Li7 | open | [2.405999722516165, 5.593985729935206] | G58 |
| knob_OmegaL | open | [0.6701005859375, 0.6992998046874999] | G45 |
| knob_S8 | open | [0.022836674998630003, 0.031161340554473903] | G22 |
| knob_beta | open | [0.16300362610305158, 0.3909920875675212] | G59 |
| knob_W0flux | open | [0.5, 1.0] | G26 |
| knob_NO3 | open | [0.5, 64.0] | G60 |
| knob_EWSB | open | [1e-12, 1.0] | G44 |
| knob_M1 | empty | None | G24 |
| knob_hid | open | [0.002575071819718987, 0.4600902709059893] | G61 |
| knob_w0 | open | [-0.8416666666666668, -0.7333333333333334] | G62 |
| knob_wa | open | [-1.0, -0.5] | G62 |
| knob_dark_sign | open | [1.0, 1.0] | G27 |
| knob_zGM | open | [4.112158333685106, 10.0] | G63 |
| knob_zD | open | [0.001, 0.08163333800981713] | G27 |
| knob_B | open | [7.115772151511247e-16, 9.934858373986664e-10] | G64 |
| knob_mgD | open | [2.2497903658296907e-14, 0.1] | G65 |

## Assumption dials: ['beta_calibrated', 'cS', 'c_H', 'c_tree', 'rho_w']
## Targets: ['KL_bound', 'N_star', 'vol_balance_max']
## Unwired: ['infl_Nstar']

## Goalposts still open
- G01 3 families, no exotics: ['U30:PS_to_SM_library']
- G02 PS -> SM breaking curve: ['U27:PS_vectorlike']
- G04 gauge couplings / g_s: ['U27:v6_fS', 'U31:PS_coupling_match']
- G05 volume balance: ['U35:volume_balance']
- G06 inflation n_s, r: ['U37:fibre_ns', 'U37:fibre_r']
- G08 radiative EWSB at the weak scale: ['U38:radiative_EWSB']
- G09 neutrino masses: ['U34:neutrino_mass', 'U40:nu_inverse']
- G10 neutrino mixing theta12: ['U4:theta12']
- G11 dark matter identity + abundance: ['U33:dark_abundance', 'U34:dark_abundance_band', 'U31:hidden_weak']
- G12 matter asymmetry eta_B: ['U36:matter_asymmetry']
- G13 explicit flux W0 (twist / torsion): ['U36:W0_explicit']
- G14 thread static after inflation: ['U37:fibre_visible']
- G15 birefringence: ['U36:birefringence']
- G16 dark energy evolution: ['U18:PantheonP', 'U18:Union3', 'U18:DESY5']
- G19 PS leptoquarks K_L -> mu e: ['U32:KL_mue']
- G20 monopoles, strings, proton, EP, clocks: ['U28:monopoles', 'U36:cosmic_strings', 'U23:proton', 'U40:mono_r']
- G21 flavour hierarchy (masses, CKM, PMNS): ['U42:up_masses', 'U42:down_masses', 'U42:lepton_masses', 'U42:CKM', 'U42:PMNS']
- G22 lensing S8 (dark wall vs DES): ['U48:lensing_S8_DES']
- G23 lithium-7: ['U44:BBN_elements_Li7H']
- G24 matter asymmetry eta_B (both walls): ['U36:matter_asymmetry', 'U41:leptogenesis']
- G25 Hubble mass of the PS field c_H > 0: ['U29:breaking_during_inflation']
- G26 explicit W0 in 10-100 at g_s = 0.12: ['U36:W0_explicit']
- G27 dark wall from geometry: ['U48:extra_radiation']
- G30 dark energy from the geometry: ['U18:PantheonP', 'U18:Union3', 'U18:DESY5', 'U50:sound']
- G32 dP3 18-field superpotential -> Yukawas: ['U42:up_masses', 'U42:down_masses', 'U42:lepton_masses', 'U42:CKM']
- G33 unification without PS: ['U31:PS_coupling_match', 'U28:PS_scale']
- G48 quartic superpotential at the dP3 point (hierarchy source): ['U42:up_masses', 'U42:down_masses']
- G49 leptons at the dP3 point: ['U42:lepton_masses', 'U42:PMNS']

## Registry data no unit reads (0): []
## Registry data older than 2025-06 (0): []