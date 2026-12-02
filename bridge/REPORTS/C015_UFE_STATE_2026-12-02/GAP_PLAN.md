# GAP PLAN: every gap of the UFE, live status (generated 2026-12-01 15:16 from SYSTEM_MAP)

Statuses are read off the lead (quiver_onehost_lbu) by sieve.graph:
- done: closed in writing;
- done (board): every scored light IN, with no live knob holding it;
- held by knobs: IN only through a fitted knob;
- open: no scored light, or a light not IN.

Counts: {'done': 16, 'done (board)': 22, 'held by knobs': 21, 'open': 3}

| Gap | What | Status | Lights (lead) | Held by | Work this pass / what is needed |
|---|---|---|---|---|---|
| G19 | PS leptoquarks K_L -> mu e | open | - | - | waiting on data (next K_L -> mu e search) |
| G52 | K-theory / global charge consistency | open | - | - | necessary conditions now all met on the resolved host (C309 D1): D3 charge integral (N_O3/4 + chi(O7)/4 = 1 + 23 = 24 local SO(8); Whitney room 136), O7 spin (no Freed-Witten half-flux), even multiplicities (identical copies); the full probe-brane parity test needs the explicit D7 placement per divi |
| G57 | neutron dark decay | open | neutron_lifetime_beam=EDGE, neutron_lifetime_bottle=IN | - | C301: knob retired - the model forbids a dark branch (C176); bottle and J-PARC beam IN, NIST proton-counting beam EDGE (-2.6 sigma) |
| G09 | neutrino masses | held by knobs | nu_inverse=IN, nu_osc_scale=IN | MN2, MN3 | D7 folds: E3 charge-forbidden. Quiver: PS-VEV Majorana gives m_nu ~ 5 keV (OUT); inverse seesaw with 77-sector singlets available (EDGE) - quantify |
| G10 | neutrino mixing theta12 | held by knobs | PMNS=IN | pmns12, q_up | derive mixing from the fold (replace the imposed TM1 ring) |
| G13 | explicit flux W0 (twist / torsion) | held by knobs | W0_explicit=IN | W0flux | W0 explicit flux solve on the host: needs the flux vacuum search on a723 (tool) |
| G16 | dark energy evolution | held by knobs | desi_dark_energy=IN, drift=IN, growth=IN | w0, zGM | DESI DR3 |
| G21 | flavour hierarchy (masses, CKM, PMNS) | held by knobs | up_masses=IN, down_masses=IN, lepton_masses=IN, CKM=IN, PMNS=IN | pmns12, q_up | C323: eps_up + eps_down from ONE quiver flat-direction coupling kappa = 0.088 (quartic up, quintic down; post-hoc, board unchanged; 27 -> 26 knobs). Earlier: C295 lepton circulant (2 knobs -> postulate), C299 Cabibbo texture zero (1 knob retired), C290 ladder MISS, C297 b-tau OUT, C298 TM2 REJECT. L |
| G22 | lensing S8 (dark wall vs DES) | held by knobs | lensing_S8_DES=IN | S8 | S8 knob is a data-tension knob, not a missing derivation: the dark wall recombines at T ~ 0.84 MeV, so its acoustic cut sits at k ~ 170/Mpc, far below S8 scales (no dark-atom code can move S8); the knob (2.7 %) splits DES Y6 (0.789) and Planck (0.832); KiDS-Legacy (0.815, 2503.19441) sits between. C |
| G23 | lithium-7 | held by knobs | BBN_elements_Li7H=IN | Li7 | lithium-7: declared nuisance (no standard-physics solution) |
| G26 | explicit W0 in 10-100 at g_s = 0.12 | held by knobs | W0_explicit=IN, LVS_closure=IN | W0flux | see G13 |
| G28 | uncaught data | held by knobs | delta_CP=IN, matter_asymmetry=IN, nHz_GW=IN, lepton_masses=IN, alpha_s=IN, m_bb=IN, LHC_wino=IN | pmns12, q_up | all registry lenses on the board |
| G30 | dark energy from the geometry | held by knobs | sound=IN | w0, zGM | the thread computed on its own lands at w0 ~ -0.55, wa ~ -1.26 (C131); data want -0.79/-0.79: calculated, not yet matched (knobs hold) |
| G31 | hypercharge massless at the dP3 point | held by knobs | hypercharge_D7=IN, hypercharge=IN | tauY | tau_Y knob: loop stabilisation of the spare Kahler moduli (open) |
| G32 | dP3 18-field superpotential -> Yukawas | held by knobs | up_masses=IN, down_masses=IN, lepton_masses=IN, CKM=IN | pmns12, q_up | see G21; the cubic dP3 superpotential leaves (0, M, M): the hierarchy needs the quartic loops (G48) - not computable without the dP3 operator coefficients |
| G33 | unification without PS | held by knobs | a2_a3_meet=IN, sin2w=IN | tauY | see G31 |
| G41 | neutrino oscillation full fit | held by knobs | PMNS=IN, nu_split=IN, nu_CP=IN, katrin=IN, sum_mnu=IN | pmns12, q_up | PMNS knobs: see G21/C298 |
| G45 | the size of dark energy itself | held by knobs | dark_energy_Omega_Lambda=IN | OmegaL | the cosmological constant: no derivation exists anywhere; declared input |
| G48 | quartic superpotential at the dP3 point (hierarchy source) | held by knobs | up_masses=IN, down_masses=IN | pmns12, q_up | C290: the quark hierarchy is not a Vol power (MISS); the quartic coefficients Phi/Lambda remain the missing geometry input |
| G49 | leptons at the dP3 point | held by knobs | lepton_masses=IN, PMNS=IN | pmns12, q_up | C295: charged-lepton masses on the Z3 circulant (postulate); C298: the same Z3 cannot fix theta12 (TM2 3.1 sigma) |
| G54 | moduli stabilisation of the blow-up and dilaton with both walls | held by knobs | moduli_BBN=IN, moduli_last=IN, small_cycle_control=IN, moduli_volume_modulus_decays_before_BBN=IN | zD, zGM | moduli lights IN; held by zD and zGM |
| G58 | lithium-7 destruction | held by knobs | BBN_elements_Li7H=IN | Li7 | lithium-7: declared nuisance |
| G61 | hidden condensate scale | held by knobs | hidden_cosmo=IN, hidden_EFT=IN | hid | hidden condensate: hid knob (container) |
| G62 | dark energy (w0, wa) | held by knobs | desi_dark_energy=IN, drift=IN | w0, zGM | see G30 |
| G03 | Higgs curve (genus >= 1) | done (board) | higgs_count=IN | - | theta parity on B∩C needs line-bundle cohomology (install a cohomology tool) |
| G06 | inflation n_s, r | done (board) | n_s=IN, r=IN, running=IN | - | r ~ 0.005: Simons Observatory / LiteBIRD |
| G07 | SUSY scale vs Higgs mass | done (board) | soft_scale=IN, stability=IN, higgs_tanb=IN, susy_inflation=IN | - | IN for the quiver (sequestered p = 1, m_stop 1.5e9, tan beta 1.3). Fold 45 (bulk D7) OUT. |
| G08 | radiative EWSB at the weak scale | done (board) | ewsb=IN, no_tachyon=IN | - | after G07: m_Hu^2 zero crossing near 1e2-1e3 GeV |
| G11 | dark matter identity + abundance | done (board) | dark_amount=IN | - | Bogoliubov integral for the portal dark glueballs; or LSP/axion DM |
| G12 | matter asymmetry eta_B | done (board) | matter_asymmetry=IN | - | axiogenesis / Affleck-Dine unit (rotating field) |
| G14 | thread static after inflation | done (board) | thread_visible=IN, alpha_drift=IN | - | fibre modulus minimum + mass after inflation |
| G15 | birefringence | done (board) | birefringence=IN | - | calibrated beta (SO / CLASS); record lock BIREF-NULL |
| G17 | BBN / N_eff | done (board) | DH=IN | - | D/H, Y_p, N_eff refreshes |
| G18 | running of n_s | done (board) | running=IN | - | ACT/SO running |
| G20 | monopoles, strings, proton, EP, clocks | done (board) | EP=IN, alpha_drift=IN | - | quiver: PS broken during inflation needs H_inf <= M_PS/3 -> r <= 1.0e-4 (prediction); fold 45 done |
| G24 | matter asymmetry eta_B (both walls) | done (board) | matter_asymmetry=IN | - | one mechanism that makes visible and dark asymmetries together (kappa = 5.36 from gravity); wire eta_B registry |
| G27 | dark wall from geometry | done (board) | self_interaction=IN | - | dark wall from one number r (C151); C305: a closed symmetric loop (action + regularised all-mode sum + Z3) returns r = 1, so the seed is external; C306: seed = 3/Vol keeps every light (post-hoc rail dark_seed_3vol; record switch waits on the C296 posterior); mgD still fit-held |
| G38 | dark-wall direct detection | done (board) | direct_detection=IN | - | heavy dark proton (~3e8 GeV) with millicharge eps: XENONnT/LZ/PandaX limits and their reach |
| G39 | dark-wall small-scale structure | done (board) | lyman_alpha=IN, cores=IN, cluster=IN | - | dark-wall small scales IN; held by dark_mismatch (C306 rail pending) and mgD |
| G40 | GW backgrounds as notes | done (board) | nHz_GW=IN | - | NANOGrav/PTA spectrum, LIGO-Virgo O4 stochastic limit, LISA band forecast: one note per breaking point |
| G42 | the inflaton of the quiver branch | done (board) | n_s=IN, r=IN, cobe=IN | - | which field inflates (thread branch), its potential on the host, and the r <= 5e-5 prediction from it, not a dial |
| G43 | reheating derived | done (board) | reheating_T_rh_gt_5_MeV=IN, moduli_volume_modulus_decays_before_BBN=IN | - | T_rh from the inflaton decay width on the host (now a free master choice) |
| G44 | Higgs mass and EWSB from the quiver | done (board) | higgs_couplings=IN, higgs_tanb=IN, ewsb=IN | - | radiative EWSB is EDGE: soft terms at the dP point -> m_h 125 GeV |
| G53 | Freed-Witten and flux quantisation at the dP3 point | done (board) | FW=IN | - | half-integral flux conditions on the D7s meeting the dP3 point (O7 is non-spin on adf9) |
| G55 | gravity-sector tests | done (board) | fifth_force=IN, GW_speed=IN, EP=IN, superradiance=IN | - | fifth force / inverse-square law (Eot-Wash), GW speed (GW170817), Lorentz violation - no lens yet |
| G59 | birefringence angle | done (board) | birefringence=IN | - | a light-axion rotation of 0.16-0.39 deg if the angle is calibrated (knob container) |
| G01 | 3 families, no exotics | done | hypercharge=IN | - | done on fold 45 (stage 4) |
| G02 | PS -> SM breaking curve | done | - | - | done on fold 45 |
| G04 | gauge couplings / g_s | done | - | - | done: g_s 0.29-0.44 |
| G05 | volume balance | done | - | - | done on the fibre branch (Vol ~ 100) |
| G25 | Hubble mass of the PS field c_H > 0 | done | - | - | closed by scale argument: M_PS/H_inf = 1.9e3, so no natural c_H can restore PS during inflation |
| G29 | free cups | done | - | - | done: C281 Fisher + C289 census - free directions are Fisher-dead; 5 knobs retired; every remaining knob holds named lights |
| G34 | D7 tadpole 24 on 8a75f0913562:x1 | done | D7_tadpole=IN, tadpole_room=IN | - | superseded: host 8a75f0913562 dropped; the lead host a723d5aa1c7b:x2 carries the D7 tadpole on U27:D7_tadpole / U26:tadpole_room |
| G35 | full CMB power spectra (TT/TE/EE) + CMB lensing | done | cmb_spectra=IN | - | C294: fast cached check dchi2 3.19 (IN, U76); locked slow run 8.57 (EDGE) had a stuck optimiser; corrected rerun (D3) decides |
| G36 | supernova systematics swap | done | - | - | done: C287 data slots - the SN set is a rail (regcache.slot DES_SN); U18 carries Pantheon+, Union3 and DES-Y5 side by side |
| G37 | real error bars | done | - | - | C296 done: 3200 samples, acceptance 0.28, tau ~ 20 (indicative); g_s 0.1200 +- 0.0007, W0 10.0 +0.7/-1.0, Sigma m_nu 0.055-0.062 eV; rerun on the C306 record running |
| G46 | scalar field on both sides | done | - | - | done: L_dark = L_vis with the four dilations (one action); the dark breaking points (dark recombination, dark QCD, dark weak decoupling) on the same clock in C192b and the dissection timeline |
| G47 | the equation write-up | done | - | - | the presentable write-up (Docs artifact), generated from the sieve outputs |
| G50 | dark wall uses tadpole room | done | tadpole_room=IN | - | C146 already counts the mirror wall's own charge (room 136 - 2 x 24 = 88) |
| G51 | dark sector anomalies and tadpoles | done | - | - | exact copy of an anomaly-free quiver + its own D7 stack (by construction) |
| G56 | one candidate, one host | done | - | - | done: the one-host candidates (quiver_onehost, quiver_onehost_lbu) live on a723d5aa1c7b:x2 with both walls |
| G60 | isolated O3 points | done | O3_poles=IN | - | C309 D1/C310: N_O3 = 4 from the toric resolution (clean flip, phase-stable, Lefschetz window); O3 light IN; old 72 was |chi(X)|, not chi(Fix) (96) |

## Root problems (the open and held gaps tied together)

| Root | Gaps | Status now |
|---|---|---|
| R1 flavour (dP3 four-arrow couplings) | G09, G10, G21, G28, G32, G41, G48, G49 | held by knobs |
| R2 the flux number W0 (flux-vacuum search) | G13, G26 | held by knobs |
| R3 hypercharge cycle size (loop stabilisation) | G31, G33 | held by knobs |
| R4 dark energy evolution + volume-field decay (layer L2/L7) | G16, G30, G54, G62 | held by knobs |
| R5 dark photon and hidden condensate | G39, G61 | done (board), held by knobs |
| R6 the cosmological constant (no derivation exists) | G45 | held by knobs |
| R7 data tensions (surveys disagree) | G22, G23, G58, G57 | held by knobs, open |
| R8 waiting on data / exact brane placement | G19, G52 | open |
