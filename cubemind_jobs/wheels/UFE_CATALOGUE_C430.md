# UFE catalogue C430 (3 Dec 2026, ~14:00) - every UFE item in one place, for the simplification pass

Sources (repo, read only): cubemind_jobs/wheels/UFE_DERIVE_ALL_RESULTS.md (to line 294, incl. SIMPLIFY), UFE_DERIVE_ALL_PLAN.md, PATTERN_CHART_C430.md (P1-P21 + SIMPLIFY readout),
UFE_THEORY_S7_C430.md, WIRING_MAP_C429.md, WORK_QUEUE_C430.md, ufe_tiers.py, ufe_simplify.py, wheel_config.json (lead = quiver_onehost 'na' list), live_board.py unit list,
golden/GOLDEN_LIGHTS.json (13:52; tier lights), cloud_runs/C429/*.json, field_tests/rules/PREREG_C427-C430_*, UFE_FINAL_REPORT.md (10:39, older), theory/UFE_DERIVATION_*.md.
Current tiers (goldens 13:52 = RESULTS:286): 151 lights; OUT DERIVED 24 | RAILS 20 | NATURAL 20 | CONDITIONAL 4. SIMPLIFY: 24 OUT = 12 blocks = 9 REQUIRED + 1 LENS + 2 DATA.

**Verdicts:** DERIVED (follows from geometry+flux+quiver, incl. derived negatives) / CONDITIONAL (holds given a labelled model choice or uncomputed O(1)) / TUNED (needs a dial outside its band) /
KNOB (a put-in number or fitted texture) / BLOCKED (no route in the model found) / OUT (computed and fails) / LENS / DATA (data-side tension or needs data).
**Tier IN:** D / R / N / C = first tier where the light reads IN; "-" never (EDGE/OUT in all); n/a = on the lead's na list.
**Pattern tags:** P1 ladder rung, P2 unheld volume, P3 selection-rule ring, P4 tuned Kahler coefficient, P5 one-number block, P6 separable side, P7 flavour step,
P8 model mismatch, P9 dark scale, P10 requirement-contested, P11 data tension, P12 DESI-vs-S8, P13 small-cycle closure, P14 node-coupling sum rule, P15 seesaw (H_inf vs m32),
P16 small-g_s pull, P18/P19 coil/ring, P20 outer layer of the map.
**Roots:** SW shape weights (7,2,12,6,3), FX flux (N 100), QV dP3 quiver, DC dark copy (partial), HI H_inf (from A_s data), FT fitted textures (M1-M8), DE dark-energy dials,
KD kappa_decay (-> T_rh), SD steered dark point (vD_ratio 3000, xi_D 0.075, dD_p_set 3460), RR registry gauge running (alpha_G).

## 1. Board lights that are not IN in every tier (43 lights; goldens 13:52)
| id | statement | verdict | IN at | patterns | roots |
|---|---|---|---|---|---|
| L01 | U36:matter_asymmetry - eta_B from non-thermal leptogenesis, diluted by the displaced volume (3.7e-12) | TUNED | C (phi0 0.014, lepto_tau_M 1.847) | P2 P5 P13 P1 P20 | HI KD SW |
| L02 | U36:asymmetry_tuning - same block | TUNED | C | P2 P5 | HI KD SW |
| L03 | U39:lvs_barrier - H_inf below the LVS barrier (violated x312) | TUNED | C (beta_vol, no band) | P2 P15 P1 P16 | HI |
| L04 | U42:up_masses | KNOB | - (EDGE in C, M8 saturated) | P7 P3 P5 | FT QV |
| L05 | U42:down_masses | KNOB | - (EDGE C) | P7 P3 P5 | FT QV |
| L06 | U42:lepton_masses (quiver has no lepton fields) | KNOB | - (EDGE C) | P7 P3 P5 | FT QV |
| L07 | U42:nu_split | KNOB | - (EDGE C) | P7 P5 P8 | FT |
| L08 | U42:PMNS | KNOB | - (EDGE C) | P7 P5 P8 | FT |
| L09 | U42:CKM (EDGE all tiers) | KNOB | - | P7 P5 | FT |
| L10 | U42:b_tau (IN D-N from the default texture's Y_e = Y_d, EDGE in C) | CONDITIONAL | D | P8 P5 | FT |
| L11 | U42:nu_CP (IN D-N, EDGE C) | CONDITIONAL | D | P8 P5 | FT |
| L12 | U55:knob_up / knob_down / knob_lepton (3 lights, EDGE all) | KNOB | - | P7 P5 | FT |
| L13 | U53:sin2w - weak angle from hypercharge on the K3 fibre | TUNED | C (loop_R 0.185 vs band <= 0.071; EDGE at R/N) | P4 P5 P14 P16 | RR SW |
| L14 | U53:hypercharge_D7 (EDGE D-N) | TUNED | C | P4 P5 P14 | RR SW |
| L15 | U56:alpha_MZ | TUNED | C | P4 P5 P14 | RR SW |
| L16 | U87:gauge_abs - absolute node couplings, sum 1/g_s = 9.4 vs SM ~35-45 | OUT | - (WALL; needs g_s 0.004-0.035) | P14 P16 | FX QV RR |
| L17 | U86:proton - perturbatively forbidden by U(1)_5 = 3B; worst-case instanton EDGE | CONDITIONAL | - (EDGE all) | P3 P14 | QV RR |
| L18 | U84:nu_osc_scale - LVS Weinberg m3 5e-4 eV vs 0.05 | OUT | - (needs Vol 6.6e10) | P1 P13 P16 P3 | SW FX QV |
| L19 | U48:extra_radiation - volume-modulus axion dN_eff | BLOCKED | - (EDGE C with p 0.57) | P3 P5 P4 | QV SW |
| L20 | U60:moduli_axionDR - same root (z forbidden, floor dN 0.145) | BLOCKED | - (EDGE C) | P3 P5 P4 | QV SW |
| L21 | U61:IGMF - blazar lower bound; no magnetogenesis in the model | KNOB | C (knob_B 1e-15 G) | P10 P5 | none (no mechanism) |
| L22 | U83:pi0_BBN - dark pi0 lifetime vs BBN | TUNED | C (dark_U1_massless, qD_set 2) | P9 P5 P6 | DC SD |
| L23 | U83:relic_pion - dark pion relic | TUNED | C | P9 P5 P6 | DC SD |
| L24 | U83:relic - asymmetric 3.2 TeV dark baryons, needs n_BD/n_b 1.5e-3 (EDGE all) | KNOB | - | P9 P6 | DC SD |
| L25 | U72:lyman_alpha - dark acoustic cut-off (EDGE all) | CONDITIONAL | - | P9 P6 | SD DC |
| L26 | U44:BBN_elements_Li7H (with diffusion: IN) | DATA | C (knob_Li7) | P11 P10 P5 | data |
| L27 | U48:lensing_S8_DES | DATA | - (EDGE C) | P11 P12 P5 | DE DC |
| L28 | U85:S8_coupled - growth with the coupled field (IN D, EDGE R/N, OUT C) | TUNED | D (breaks when dd_beta -0.2 is on) | P12 P4 | DE |
| L29 | U85:beta_CMB - abs(beta) < 0.073 (OUT only in C) | TUNED | D | P12 P4 | DE |
| L30 | U62:desi_dark_energy (IN from R via coupled_de rail; CMB-anchored OUT 3.7 sigma) | CONDITIONAL | R | P11 P12 P5 | DE |
| L31 | U63:scalar_axion | CONDITIONAL | R | P5 | DE |
| L32 | U63:scalar_dark_energy | CONDITIONAL | R | P5 | DE |
| L33 | U58:drift - sound-ruler drift | TUNED | C (dd_beta, dd_slope 1.5) | P5 P4 P12 | DE |
| L34 | U59:coupled | TUNED | C | P5 P4 P12 | DE |
| L35 | U50:sound (EDGE D-N) | TUNED | C | P5 | DE |
| L36 | U44:dark_energy_Omega_Lambda (EDGE all; Lambda not derived, A4) | KNOB | - | P11 | DE (knob_OmegaL) |
| L37 | U36:O3_poles - 7 O3 planes after resolving Z12 (dQ3 1.75) (EDGE) | CONDITIONAL | - | P18 P19 | SW |
| L38 | U36:birefringence (EDGE; beta uncalibrated) | DATA | - | P11 | SW |
| L39 | U41:leptogenesis (EDGE; U41 still reads PS-branch inputs M_PS, knob_M1) | CONDITIONAL | - | P8 P2 | HI KD |
| L40 | U43:neutron_lifetime_beam (EDGE; beam-bottle) | DATA | - | P11 | data |
| L41 | U76:cmb_spectra (EDGE; cmb_stale flag) | DATA | - | P11 | HI DE |
| L42 | U83:cores - dark self-interaction for cores (natural 3.5e-12 cm^2/g) | LENS | n/a | P10 P9 P8 | DC SD |
| L43 | U53:a2_a3_meet - ratio only (IN all) - listed because it shares the hypercharge root | DERIVED | D | P14 P5 | RR |

## 2. Board light groups IN in every tier (108 lights)
| id | group (lights) | verdict | IN at | patterns | roots |
|---|---|---|---|---|---|
| G01 | U4 n_s, r, running (3) - SERAPIS with H_inf from A_s | CONDITIONAL | D | P2 P15 | HI SW FX |
| G02 | U4 DH, Yp, dNeff, alpha_s, delta_CP, m_bb, sum_mnu, alpha_drift (8) | DERIVED | D | P1 | SW FX |
| G03 | U39 r_prediction, susy_inflation (2) | CONDITIONAL | D | P2 P15 | HI |
| G04 | SUSY/Higgs: U13, U38 x2, U12h, U12t, U13w, U13w0, U23 gluino, U54 x3, U66 x2, U67 x2, U75, U70, U73 (18) | DERIVED | D | P1 P15 | SW FX |
| G05 | BBN/reheating timing: U19 x2, U24 x2, U52 x3, U44 x7 others, U60 moduli_split/last (16) | DERIVED | D | P1 | SW FX KD |
| G06 | Vacuum/assumption: U26 x4, U27 x2, U82 x3 (one-D7-wall choice), U25, U31 x2, U34 x2, U6, U9w, U36 G3_room/W0_explicit (18) | DERIVED | D | P16 | SW FX QV |
| G07 | U45 LVS_closure, small_cycle_control (2) - read at lambda = 1 | CONDITIONAL | D | P13 | SW |
| G08 | Late-time monitors at w = -1: U32 x2, U46 x4, U49, U51 x2, U43 x7, U74, U77 x2, U20, U61 FIRAS (21) | DERIVED | D | P11 | SW FX |
| G09 | Dark wall on the partial copy: U48 x9, U64 x2, U68, U69, U83 charge_neutral/cluster/dNeff/plasma (17) | CONDITIONAL | D | P9 P6 | DC SD |
| G10 | U42:fcontrol, U56:np (2) | DERIVED | D | - | QV |
| G11 | Lead na list (26 lights; U22 x2, U65 x2, U40 x4, U57 x3, U83:cores, PS-branch U23/U27/U28/U29/U31/U32/U36 strings/U16) | OUT (not this model) | n/a | P8 | - |

## 3. Derived quantities and derive-stage items
| id | statement | verdict | IN at | patterns | roots |
|---|---|---|---|---|---|
| Q01 | Lead vacuum N 100, W0 3.79, g_s 0.1065 (walker v2 + T1b one D7 wall) | CONDITIONAL | - | P16 | SW FX |
| Q02 | Vol 6.74e4 (lambda = 1 closure; exact minimum 9.1e4-1.2e5) | CONDITIONAL | - | P13 P1 | SW FX |
| Q03 | M_s 1.5e15 (rung 1), m32 8.9e12 (2), m_Phi 3.4e10 (3), H ceiling 1.7e10 (3; exact 0.9-3.8e9) | DERIVED | - | P1 | SW FX |
| Q04 | m_soft = m32 Vol^-p, p 0.75 (half rung); p 0.57 for the DR channel | DERIVED | - | P1 P4 | SW FX |
| Q05 | tau_s 1.85 (lambda 1) vs ~5.5 (dP3 lambda 1/(3 sqrt3)) = SU(3) condensate reading | CONDITIONAL | - | P13 | SW |
| Q06 | E3 Majorana M1 = M_s e^(-2 pi tau_s): collapses at tau_s 5.5; needs a cycle tau <= 1.86 | BLOCKED | - | P13 P1 | SW |
| Q07 | H_inf 5.8e12 - put in from A_s; no inflaton of this geometry | KNOB | - | P2 P15 | HI |
| Q08 | T_rh 6.4e8 from kappa_decay (off-ladder c 1.2) | KNOB | - | P1 | KD |
| Q09 | T_d modulus decay (computed in field.py, N6b); C2 no moduli/gravitino problem | DERIVED | - | P1 | SW FX |
| Q10 | h11 13, h21 49 = 43 + 6 twisted, chi -72 (A2/A2b) | DERIVED | - | P18 | SW |
| Q11 | Twisted moduli massless at quadratic order (A2c); quartic coefficients need 4-pt correlators | BLOCKED | - | P3 | SW |
| Q12 | Flat direction lifted at order 8 by X^7 Y (A1); coefficient 20 %, massive fields not integrated | CONDITIONAL | - | P3 P19 | SW FX |
| Q13 | A3 full-lattice flux integrality (glue vectors need twisted periods) | BLOCKED | - | - | SW FX |
| Q14 | A4 Lambda count (cannot calibrate Ashok-Douglas) | BLOCKED | - | - | SW FX |
| Q15 | A5 D3/D7 tadpole + FW IN; A5c 7 O3 planes | CONDITIONAL | - | P18 | SW FX |
| Q16 | A6 uplift Minkowski/dS (two-field truncation) | DERIVED | - | - | SW FX |
| Q17 | A7 control: tau_s 1.75-1.85 < 3 | CONDITIONAL | - | P13 | SW |
| Q18 | 3-7 spectrum 6 doublets / 3 coloured / 15 singlets; Witten anomaly cancels (B3b) | DERIVED | - | P3 | QV |
| Q19 | No renormalisable lepton Yukawa (B3b) | BLOCKED | - | P3 | QV |
| Q20 | B1 perturbative flavour: m1 = 0, tripartite quiver | OUT | - | P3 | QV |
| Q21 | B2/B2c E3 flavour lift at dP3: no involution, no lifting E3 | BLOCKED | - | P3 P13 | QV |
| Q22 | Higgs pairs = 1; Giudice-Masiero forbidden (z ~7e-5) | DERIVED | - | P3 | QV |
| Q23 | Higgs quartic lambda2 >= 0 -> democratic branch (no hierarchy) | DERIVED | - | P3 | QV |
| Q24 | S3 breaking by one resolved curve: wrong sign (1312.0014) / single r for all sectors | BLOCKED | - | P3 P7 | QV |
| Q25 | Three blow-up sizes per sector (agent B3) | BLOCKED | - | P7 | QV |
| Q26 | c/t = Vol^-1/2 (CT lock EDGE +18 %; threshold-correct +21-33 %) | CONDITIONAL | - | P7 P1 | SW FX |
| Q27 | r = m32/(sqrt2 M_s) from a tachyonic bifundamental (agent F) | CONDITIONAL | - | P7 P1 | QV SW |
| Q28 | Radiative light family m_d 3.0, m_u 3.9, m_e 0.21 MeV (RADFLAV/BFPT) | CONDITIONAL | - | P1 | SW FX |
| Q29 | Sector ladder Vol^-1/2, -1/3, -1/4 | LENS | - | P7 P17 | - |
| Q30 | M6, M7 textures (chi^2 160, 178) | OUT | - | P8 | FT |
| Q31 | M8 one blow-up per sector (chi^2 0, 29 params; ordering FAIL) | KNOB | - | P7 | FT |
| Q32 | Loop alpha = 1/2; divisor (4,-1) is a K3 fibre (nef, c2.D 24) | DERIVED | - | - | SW |
| Q33 | Loop ratio R (needs 0.185; literature 0.0127, band <= 0.071) | TUNED | - | P4 | SW |
| Q34 | DFLAT: D-term allows but does not pick tau_Y | CONDITIONAL | - | P4 | SW |
| Q35 | Node coupling sum rule 1/g_s = 9.4 (U87); k_Y >= 1.123, B6 gap 2.42 | DERIVED | - | P14 | FX QV RR |
| Q36 | Two-loop flavour targets at M_s (agent Y) | DERIVED | - | - | RR |
| Q37 | SERAPIS C1s n_s 0.9727, r 4.6e-4; H1b chi^2 30.8/29 | CONDITIONAL | - | P2 | HI |
| Q38 | Kahler-moduli inflation at the lead (blow-up runs away, n_s 0.957; fibre A_s x1.6e-7) | OUT | - | P2 P15 P16 | SW FX |
| Q39 | Second lead: fibre inflation at Vol ~700 (MIXED, Danny's call) | CONDITIONAL | - | P15 P4 | SW FX |
| Q40 | C1/U65 blow-up reference inflaton | LENS | n/a | P2 | SW |
| Q41 | VOLSTAB hold beta*tau_b = 1/3 (window 0.15-0.74) | TUNED | - | P2 P4 | HI |
| Q42 | Lepto eta_max 6.5e-10 undiluted; needs phi0 <= 0.014-0.056 M_P | TUNED | - | P2 P4 P20 | HI KD SW |
| Q43 | Moduli DR via sfermion channel p 0.57 +- 0.01 | TUNED | - | P4 P3 | SW |
| Q44 | D7 gauge-boson escape for DR (needs >= 8 x U(3)) | BLOCKED | - | P3 | QV |
| Q45 | B8/U22 hidden EFT: n/a by E3SMALL; B8b own cycle tau_h >= 8.8 | CONDITIONAL | n/a | P13 P16 | SW |
| Q46 | B5 strong CP: bulk axion f_a 9.5e14, theta ~0.02 | CONDITIONAL | - | - | SW |
| Q47 | U84 seesaw: instanton S ~11 with y_D 7e-3 / Dirac y 3e-13 | CONDITIONAL / BLOCKED | - | P1 P13 | SW QV |
| Q48 | D1b mirror dark wall; DGP 41 dark forces: none lights every dark light | OUT | - | P9 P6 | DC SD |
| Q49 | Danny's inverse hypothesis r < 1 (DGP) | OUT | - | P9 | DC |
| Q50 | Dark scale kappa: running 11.33 vs steered 3460 (pull 2.06 dex) | TUNED | - | P9 | SD |
| Q51 | Dark photon: Stueckelberg 0 or >= 6e12 GeV; light dark photon | BLOCKED | - | P3 P9 | DC |
| Q52 | Dark transition crossover: no GW, no IGMF | DERIVED | - | - | DC |
| Q53 | IGMF from inflaton phi F Ftilde (f_a pinned at dP) | BLOCKED | - | P3 P10 | HI |
| Q54 | w = -1 (no light modulus; DE stage) | DERIVED | - | P11 | SW FX |
| Q55 | Dark energy as an LVS field (volume/fibre too heavy; slope 1.5 not geometric) | BLOCKED | - | P4 | DE |
| Q56 | Coupled DE anchored at recombination: no DESI + abs(beta) + S8 point | OUT | - | P12 | DE |
| Q57 | D2b S8 via 0.5-1.3 % non-clustering DM | CONDITIONAL | - | P11 | DC |
| Q58 | Li7: no late decayer works (57k scan); E2 1.6 sigma with diffusion | DATA | - | P11 P10 | data |
| Q59 | T1 tadpole vs n_s (two walls) FAIL; T1b one wall PASS | CONDITIONAL | - | P16 | FX DC |
| Q60 | Z7: 7 Z12 cycles do not set the board rungs; condensate N ~3 | DERIVED | - | P13 P19 | SW |
| Q61 | E3 birefringence (plan E3) | DATA | - | P11 | SW |
| Q62 | H1 coverage: threshold lights carry no sigma; block scoring (P5) not yet in H1 | BLOCKED | - | P5 | - |

## 4. Lens track
| id | statement | verdict | IN at | patterns | roots |
|---|---|---|---|---|---|
| N01 | L1/VFUNNEL vortex funnel (p 0.08; family p 0.21) | LENS | - | P17 | - |
| N02 | L2 torsion F(a) vs w0wa (planned, no result recorded) | LENS | - | - | - |
| N03 | L3 dual residue engines (exact) | LENS | - | - | - |
| N04 | L4 E(rho,s) identity (known mathematics) | LENS | - | - | - |
| N05 | L5 stepped growth, L6 element vortex (need downloads) | DATA | - | - | - |
| N06 | VORTEX landscape spiral p 0.095; centre claim withdrawn | LENS | - | P16 | - |
| N07 | VORTEX scale spiral = the volume ladder | DERIVED | - | P1 | SW FX |
| N08 | BEND/BEND2 bending-ratio ladders (not replicated) | LENS | - | P17 | - |
| N09 | COIL Z12 (7,2,3) coil split (p 0.17); TW twisted vs doubling (p 1.0) | LENS | - | P18 | SW |
| N10 | P21 naming layer (1, 2, 3, 4, 5, 7) | LENS | - | P21 | - |

## 5. Older items (UFE_FINAL_REPORT.md 10:39; goalposts G..) - all superseded by rows above
1.1 G31 -> L13-L15; 1.2 G33 -> L16, Q35; 1.3 G21/G32/G48 -> L04-L12, Q20; 1.4 G49 -> Q18/Q19; 1.5 G09/G10 -> L18, Q47; 2.4 G12/G24 -> L01-L02; 3.1 G27 -> Q48, G09;
3.3 G22 -> L27; 3.4 G39/G61 -> L42, Q45; 4.1 G30/G62 -> L30-L36; 4.3 G15/G59 -> L38; 5 (G16, G23, G28, G41, G58) -> L26, L30, L08. Its compass (:126-152) still lists U22, U57, U65 as OUT.

## 6. Summary

### 6.1 Counts (126 rows: L01-L43, G01-G11, Q01-Q62, N01-N10; board = 151 scored lights + 26 na)
| verdict | board lights (151) | all rows (126) |
|---|---|---|
| DERIVED | 84 (G02 8, G04 18, G05 16, G06 18, G08 21, G10 2, L43) | 22 |
| CONDITIONAL | 33 (L10, L11, L17, L25, L30-L32, L37, L39; G01 3, G03 2, G07 2, G09 17) | 30 |
| TUNED | 13 (L01-L03, L13-L15, L22, L23, L28, L29, L33-L35) | 18 |
| KNOB | 12 (L04-L09, L12 x3, L21, L24, L36) | 13 |
| BLOCKED | 2 (L19, L20) | 15 |
| OUT | 2 (L16, L18); + 25 na lights (not this model) | 9 |
| LENS | 0 scored; L42 cores on the na list | 11 |
| DATA | 5 (L26, L27, L38, L40, L41) | 8 |
Of the 24 DERIVED-tier OUT lights: TUNED 9, KNOB 6 (flavour 5 + IGMF), CONDITIONAL 3 (U62, U63 x2: IN on the coupled_de rail), BLOCKED 2, OUT 2, DATA 2 (Li7, S8 DES).

| pattern | rows | members |
|---|---|---|
| P1 ladder rung | 17 | L01 L03 L18 G02 G04 G05 Q02-Q04 Q06 Q08 Q09 Q26-Q28 Q47 N07 |
| P2 unheld volume | 12 | L01-L03 L39 G01 G03 Q07 Q37 Q38 Q40-Q42 |
| P3 selection-rule ring | 20 | L04-L06 L17-L20 Q11 Q12 Q18-Q24 Q43 Q44 Q51 Q53 |
| P4 tuned Kahler coefficient | 17 | L13-L15 L19 L20 L28 L29 L33 L34 Q04 Q33 Q34 Q39 Q41-Q43 Q55 |
| P5 one-number block | 29 | hypercharge L13-L15 L43; flavour L04-L12; baryo L01 L02; DR L19 L20; DE L30-L35; dark pions L22 L23; S8 L27; L21 L26 Q62 |
| P6 separable side | 6 | L22-L25 G09 Q48 |
| P7 flavour step | 13 | L04-L09 L12 Q24-Q27 Q29 Q31 |
| P8 model mismatch | 8 | L07 L08 L10 L11 L39 L42 G11 Q30 |
| P9 dark scale | 10 | L22-L25 L42 G09 Q48-Q51 |
| P10 requirement contested | 5 | L21 L26 L42 Q53 Q58 |
| P11 data tension | 12 | L26 L27 L30 L36 L38 L40 L41 G08 Q54 Q57 Q58 Q61 |
| P12 DESI vs S8 | 7 | L27-L30 L33 L34 Q56 |
| P13 small-cycle closure | 11 | L01 L18 G07 Q02 Q05 Q06 Q17 Q21 Q45 Q47 Q60 |
| P14 node sum rule | 7 | L13-L17 L43 Q35 |
| P15 seesaw | 7 | L03 G01 G03 G04 Q07 Q38 Q39 |
| P16 small-g_s pull | 10 | L03 L13 L16 L18 G06 Q01 Q38 Q45 Q59 N06 |
| P17-P21 lens/naming | 11 | Q29 N01 N08 (P17); L37 Q10 Q15 N09 (P18); L37 Q12 Q60 (P19); L01 Q42 (P20); N10 (P21) |

### 6.2 Minimal set of independent open problems (after merging shared roots)
| # | root problem | covers | dials it would retire |
|---|---|---|---|
| O1 | **Inflation sector / unheld volume** (H_inf is a root, not derived; P2+P15+P16) | L01-L03, L39, G01, G03, Q07, Q37-Q42, U65; baryogenesis follows (outermost layer) | HI root, beta_vol, phi0 |
| O2 | **Gauge kinetic functions at dP3** (node sum rule 1/g_s vs SM; P14) | L13-L17, L43, Q33-Q35, B6 | loop_R, RR root (registry running) |
| O3 | **Small-cycle closure** (lambda_dP3, tau_s, which cycle hosts E3/condensate; P13) | L18 (part), G07, Q02, Q05, Q06, Q17, Q21, Q45, Q47, Q60; U22 applicability | lepto_tau_M |
| O4 | **Flavour from the quiver** (S3 breaking, per-sector r, no lepton fields; P3+P7) | L04-L12, Q19-Q21, Q23-Q31 | FT root (M8 29 params), 14 U42/U55 knobs |
| O5 | **Dark radiation** (z forbidden, 1 Higgs pair; P3) | L19, L20, Q22, Q43, Q44 | p 0.57 |
| O6 | **Dark copy + one dark scale** (P9, P6) | L22-L25, L42, G09, Q48-Q51 | SD root (dD_p_set, vD_ratio, xi_D), knob_etaD, dark_U1_massless/qD_set |
| O7 | **Late-time dark energy** (w = -1 derived; no LVS quintessence; P12) | L28-L36, Q54-Q56 | DE root (dd_beta, dd_slope, thread_amp, coupled_de), knob_OmegaL |
| O8 | **Twisted-sector data of the LG orbifold** | Q11, Q12, Q13, Q15, L37 (O3 resolution), Q14 (partly) | - |
| O9 | **Magnetogenesis** (requirement itself contested) | L21, Q53, Q52 | knob_B |
| - | Data-side only (not model problems) | L26, L27, L38, L40, L41, Q57, Q58, Q61, N05 | knob_Li7, knob_S8 |
SIMPLIFY (RESULTS:290-294) merges O1 + O2 + U84 into one "smaller g_s / larger volume" move. Caution: that direction is contested (see S20) and the P15 seesaw says any volume move
trades inflation lights against SUSY/Higgs lights (G04, 18 IN lights on the ladder) - not scored by SIMPLIFY. KD (kappa_decay) belongs to O1.

### 6.3 Stale or disagreeing statements (file:line; RESULTS = cubemind_jobs/wheels/UFE_DERIVE_ALL_RESULTS.md, paths relative to cubemind_jobs/wheels unless shown)
| # | stale statement | superseded by |
|---|---|---|
| S1 | WIRING_MAP_C429.md:12-15, 25 - loop_R (1), VOLSTAB beta_vol, sfermion p 0.57, dd_beta/dd_slope in NATURAL | ufe_tiers.py:6-8, 12-14 (RAILS loop_R 0.0127; NATURAL = thread_amp only; rest TUNED -> CONDITIONAL) |
| S2 | WIRING_MAP_C429.md:16 - dD_p_set 3460 in "all tiers" | ufe_tiers.py:5 (DARK has no dD_p_set; TUNED at :8) |
| S3 | WIRING_MAP_C429.md:18, 26 - CONDITIONAL uses fermion_model 7 | ufe_tiers.py:9 fermion_model = 8 (M8) |
| S4 | RESULTS:161-162 - matter_asymmetry and asymmetry_tuning IN, 15 OUT | RESULTS:249, 275; goldens: OUT in D/R/N |
| S5 | RESULTS:175, 211-213 - "derived record 14 OUT", tiers 14/15/10/7, "6 OUT all flavour" | RESULTS:220-223 correction; now 24/20/20/4 (RESULTS:286) |
| S6 | RESULTS:187-188 - LOOPTAU R = 1 puts sin2w, alpha_MZ, hypercharge_D7 IN | RESULTS:246-247 (running bug (3/5)b1; R 0.185 TUNED); goldens OUT/EDGE to N |
| S7 | RESULTS:203-205 (and WIRING_MAP:13) - VOLSTAB barrier IN, 10 OUT natural | RESULTS:231, 248; goldens U39 OUT until C |
| S8 | RESULTS:142-143, 148-149 - sfermion + p 0.57 "clears" extra radiation + moduli DR | RESULTS:243 (EDGE), 260 (BLOCKED for any justified z); goldens EDGE in C |
| S9 | RESULTS:24 and ../../UFE_FINAL_REPORT.md:54, 115 - C4 with 3 Higgs pairs, z >= 1.26 | RESULTS:260 (<= 1 pair; GM forbidden) |
| S10 | RESULTS:232 - U83 cores OUT | RESULTS:261 cores LENS; wheel_config quiver_onehost na includes U83:cores |
| S11 | RESULTS:266 - "U86: IN" | RESULTS:275 (EDGE when worst case fails); goldens EDGE all tiers |
| S12 | RESULTS:19, 68 and UFE_FINAL_REPORT B7 - proton FAIL by lock | RESULTS:266 U86 (perturbatively forbidden by U(1)_5) - B7 row never re-scored |
| S13 | RESULTS:265 - "eta_B PASS only in DERIVED" | RESULTS:275 (FAIL except CONDITIONAL) |
| S14 | RESULTS:281 - "the lead sits in a basin (a centre)" | RESULTS:285; PATTERN_CHART_C430.md:102; UFE_THEORY_S7_C430.md:16 |
| S15 | RESULTS:174-175 E3SMALL (small cycle = E3, so U22 n/a; lead na still lists U22) | RESULTS:280, 286 TAUS and UFE_THEORY_S7_C430.md:29 (small cycle = SU(3) condensate, N ~3): U22's premise may apply again - not re-examined |
| S16 | PATTERN_CHART_C430.md:14, 16 and UFE_THEORY_S7_C430.md:8 - E3 Majorana M1 1.4e10 / M_R 2.7e10 on rung 3 | RESULTS:280, 286 (M1 collapses at tau_s ~5.5) |
| S17 | RESULTS:280 - M1 falls to "~1e2 GeV" | PATTERN_CHART_C430.md:143 "~1 GeV"; check: 1.5e15 x e^(-2 pi x 5.5) = 1.5 GeV - the 1e2 figure is not reproduced |
| S18 | PATTERN_CHART_C430.md:129-130, 135 - 41 points, 5 centres -> 2 | cloud_runs/C429/VORTEX_MAP.json (10 roots); UFE_THEORY_S7_C430.md:14 (47 points; put-in centres) |
| S19 | PATTERN_CHART_C430.md:133 "shape and flux feed 11 of 14" OK, but :134-135 "no narrow throat ... 5 -> 2" | VORTEX_MAP.json 'throat' lists 9 nodes incl. registry and quiver |
| S20 | PATTERN_CHART_C430.md:25, 91, 98 - U39 fixed by a smaller-volume vacuum (fibre Vol ~700) | RESULTS:291-292 and PATTERN_CHART_C430.md:148 SIMPLIFY - "one move: smaller g_s, larger volume". Opposite directions; P15 says both trade lights |
| S21 | PATTERN_CHART_C430.md:105 - B8 hidden EFT (Vol ~1e10) counted as a wall in the pull | RESULTS:175 (U22/B8 n/a for the lead) - or reinstate per S15 |
| S22 | WORK_QUEUE_C430.md:5-15 "Running now" (all landed); :9 targets U40:nu_osc_scale | RESULTS:239-261; U84 replaced U40 (na) |
| S23 | live_board.py:763 u83r(..., 3e15) and RESULTS:232 "M_s 3e15" | lead M_s 1.5e15 (PATTERN_CHART_C430.md:11, RESULTS:67) - check U83 receives the vacuum M_s |
| S24 | ufe_tiers.py:64 EXTRAS 'CT EDGE +18 %' | RESULTS:268 threshold-correct would be FAIL (+21-33 %); locked verdict kept |
| S25 | ufe_tiers.py:60, 62 EXTRAS IGMF_helical 4e-13-1e-12 G | RESULTS:241 (equipartition ceiling, not production; BLOCKED). IGMF verdict also varies: RESULTS:183 BLOCKED, :210 CONDITIONAL, :241 KNOB, :254 CONDITIONAL, PREREG_C430_SIMPLIFY LENS |
| S26 | goldens U62 desi IN at RAILS | RESULTS:251 (CMB-anchored OUT 3.7 sigma), :269 |
| S27 | goldens U45 LVS_closure IN | RESULTS:271 (lambda = 1 closure flagged), :280 |
| S28 | ../../UFE_FINAL_REPORT.md (whole file, 10:39: N 100, IN 107 / OUT 27; C3 OPEN, D3 plasma OUT, compass lists U22/U57/U65) | current goldens |
| S29 | ufe_tiers.py:14 LABEL CONDITIONAL lists "loop R 0.185 (fit to sin2w)" in TUNED, while WIRING_MAP_C429.md:12 calls loop_R an O(1) dial | ufe_tiers.py |

### 6.4 The five simplifications that remove the most items / dials at once
| rank | simplification | items it collapses | dials / roots removed |
|---|---|---|---|
| 1 | **Decide the inflation-volume root once (O1):** either derive H_inf from a cycle of this geometry or run the third lead (g_s ~0.01-0.03) as one board test that also scores the G04 SUSY/Higgs lights | ~16 rows (L01-L03, L39, G01, G03, Q07, Q37-Q42) + 3 lights of O2/U84 if SIMPLIFY's merge holds | HI root, KD, beta_vol, phi0 (4) |
| 2 | **Score flavour as one fitted block (O4, P5+P7):** one KNOB block (M8) with one pull; drop the PS-texture lights (b_tau, nu_CP, nu_split, PMNS) from the lead (P8) | 12 lights + 11 Q rows -> 1 block | M8 29 params + 14 U42/U55 knobs counted once |
| 3 | **One dark copy, one dark scale (O6, P9):** dark scale from running (kappa 11.33), steered tie dropped | ~22 lights (L22-L25, L42, G09 17) + Q48-Q51 | SD root (3 dials), knob_etaD, dark_U1_massless/qD_set (6) |
| 4 | **Late time = w = -1 plus a DATA block (O7, P11/P12):** retire the rolling/coupled DE rails and dials; score DESI/S8 as one data tension | 9 lights (L28-L36) + Q54-Q56 | DE root: dd_beta, dd_slope, thread_amp, coupled_de, knob_OmegaL (5) |
| 5 | **Ladder function + one small-cycle closure (P1+P13, plan step 1):** one rung(n, k) with tau_s from lambda_dP3 in field.py, not only the lepto rail | fixes S15-S17, S27; collapses Q02-Q06, Q17, Q21, Q45, Q47, G07 (~10) | lepto_tau_M (1); exposes U22 status |
Runner-ups: generate the na list from unit model declarations (P8, 26 na lights + S12/S22 stale rows); one selection-rule table (P3, 22 rows); one Kahler-coefficient block with
tuning pulls (P4: loop_R, p, beta_vol, phi0, x, dd_beta - already in ufe_simplify.py BANDS).
