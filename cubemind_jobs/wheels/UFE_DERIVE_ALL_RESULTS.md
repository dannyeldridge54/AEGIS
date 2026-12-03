> **CURRENT STATUS (3 Dec 2026, 14:10; supersedes earlier lines where they disagree - catalogue UFE_CATALOGUE_C430.md S1-S29).**
> Lead: LVS IIB, WP4[7,2,12,6,3] (h11 13, h21 49, chi -72), N 100, W0 3.79, g_s 0.1065, Vol 6.74e4; SM on D3s at dP3; partial dark copy.
> Board (151 lights): DERIVED 24 / RAILS 20 / NATURAL 20 / CONDITIONAL 4 OUT -> 12 blocks -> 9 required failures (volume hold, baryogenesis, gauge abs, hypercharge, neutrino scale, dark radiation, dark pions, flavour, dark energy) in DERIVED-NATURAL; 3 in CONDITIONAL. chi2 30.8/29.
> Superseded statements: baryogenesis IN (now OUT except CONDITIONAL with a tuned Majorana cycle); LOOPTAU hypercharge IN (was a running-coefficient bug); VOLSTAB barrier IN (tuned only); dark radiation 'cleared' (EDGE at best, BLOCKED for justified z); U86 proton IN (EDGE: worst case fails); eta_B PASS in DERIVED (FAIL once diluted); 3 Higgs pairs (at most 1); B7 proton FAIL by lock (superseded by U86); M1 on rung 3 (with the dP3 small cycle M1 ~1.5 GeV); 'basin' centre (a slope); P22 gauge-neutrino meeting (wrong convention; withdrawn); third lead g_s 0.047 (worse: 16-29 failures).
> Small cycle: SU(3)-condensate reading (TAUS) is current; the E3-small-cycle statement (E3SMALL) is superseded for the Majorana mass; U22 hidden-EFT n/a status to be re-checked.

# UFE derive-all results (C427, 2-3 Dec 2026)

Every row of UFE_DERIVE_ALL_PLAN is now an engine stage (ufe_derive.py, 33 stages, between the plan items and Q). The solved vacuum is
N = 85, g_s 0.1126, W0 2.107, Vol 1.94e4, M_s 2.9e15 GeV and m_3/2 1.8e13 GeV.

Integrity:
- Each pass test was locked in field_tests/rules/PREREG_C427_*.md before the run; deviations are written as *_DEVIATIONS.md.
- One correction (M_s convention) changed three verdicts.
- Teeth pass 15/15 after every batch.

| id | stage | verdict | result |
|---|---|---|---|
| B1 | flavour, quiver route | FAIL | 576 tilings: m1 = 0 exactly, m2/m3 >= 0.17. The quiver is tripartite, so no holomorphic term of any order adds a quark mass. |
| B2 | flavour, other routes | ESTIMATE | The E3 lift e^(-2 pi tau_s) = 1.7e-5 is close to m_u/m_t. The Kahler route needs node ratios 0.0045 (up) and 0.025 (down). |
| B3 | leptons | FAIL | Three coloured 3-7 states are needed. Witten's SU(2) anomaly with 12 D3 doublets requires an even number of lepton doublets, so a 4th doublet is needed. The Yukawa loop closes. |
| B4 | neutrinos | ESTIMATE | E3 Majorana mass M_R ~ 5e10 GeV; m_nu3 needs y ~ 0.009 (natural). |
| B5 | strong CP | ESTIMATE | Bulk axion: f_a 9.5e14, quality ok, needs theta ~ 0.02. Local axion: quality spoiled. |
| B6 | couplings at M_s | EDGE | 1/alpha2 - 1/alpha3 = 2.0. Hypercharge needs k_Y = 1.46, not 5/3. |
| B7 | proton decay | FAIL (by lock) | Generic M_s^-2 estimate gives 3e33 yr < 2.4e34. Caveat: there are no X bosons and U(1)_B is perturbative. |
| B8 / D4 | hidden sector | FAIL | Condensate is above M_s; it needs Vol ~ 1.7e10. |
| C1 | inflaton (blow-up) | FAIL | A_s comes out 1.2e3-1.8e3 x observed and n_s 0.961-0.965. It needs Vol ~ 1.1e6. |
| C2 | reheating / moduli | PASS | Lightest modulus decays at ~1e6 GeV; no gravitino problem. |
| C3 | asymmetry | OPEN | Affleck-Dine along L H_u needs y_nu1 > 0.26; the E3 seesaw allows <= 3e-5. No inflaton yet, so no T_rh. |
| C4 | dark radiation | EDGE | Delta N_eff = 0.48 with 3 Higgs pairs and z = 1; it needs z >= 1.26. |
| A1 | 0.2b flat direction | ESTIMATE | F-flat in W through order 6 (odd orders forbidden). Its mass ~ m_3/2 comes from SUSY breaking. |
| A2 | twisted moduli | EDGE | 6 non-polynomial complex-structure moduli (43 polynomial vs h21 = 49). |
| A3 | full-lattice flux integrality | EDGE | Pairings have gcd 1, so the glue vectors are needed. |
| A4 | Lambda | ESTIMATE | The local search cannot calibrate the Ashok-Douglas count. |
| A5 / A5b | tadpoles, FW, K-theory | EDGE | Board tadpole and FW are IN. There is one O3 candidate at the Z12 point; it must be resolved. |
| A6 | uplift | PASS | Minkowski with a positive Hessian; dS up to 0.19 x the AdS depth (two-field truncation). |
| A7 | control | EDGE | tau_s = 1.75 < 3. |
| D1 | dark wall r | OPEN | Set by the dark electroweak tuning. |
| D2 | S8 | FAIL | Board toy formula. Planck vs DES Y6 is 2.4 sigma; DES Y6 needs a 5.2 % suppression. |
| D3 | small scales | FAIL | Cores and plasma are OUT; the dark-atom dials are not derived. |
| D5 | rolling-field lights | DATA | Same DESI tension as E1. |
| E1 | dark energy | DATA | w = -1 (no light modulus). DESI DR2 is 2.95-4.31 sigma away. An axion quintessence would need a cycle with tau ~ 42. |
| E2 | lithium-7 | PASS | 1.6 sigma vs the diffusion-corrected value (5.3 sigma vs the Spite plateau). |
| H1 | pulls | FAIL | 12 pulls, chi^2 = 144. n_s is +11.4 sigma; without it chi^2 = 13.4 / 11 (p 0.27). |
| L1 | vortex funnel | LENS | Not a constant-ratio funnel (p 0.08 vs random cascades). |
| L3 | dual residue engines | LENS | 2000/2000 exact. |
| L4 | E(rho, s) | LENS | Identity to 1e-41; 11 zeros on the line for t < 30. Known mathematics. |
| L5, L6 | stepped growth, element vortex | OPEN | Need data downloads (Danny's yes). |

## The pattern across sectors
Inflation (C1, Vol ~ 1e6) and the hidden EFT (B8, Vol ~ 1e10) both need a much larger volume than the board's volume-law band
(1.6e4-1e5). At the same W0, Vol ~ 1e6 means g_s ~ 0.086, just below the search window (0.098-0.152). The lights that set the band
(n_s on the board's own inflation, +11 sigma at this vacuum) pull the other way.

This conflict is the main structural tension.

## Deep items still open (research, not one-stage work)
- twisted-sector periods (A2, A3);
- the resolution at the O3 candidate (A5b);
- the D7 embedding, which sets the lepton masses (B3);
- a dark-acoustic transfer function for S8 (D2);
- an inflaton sector off the blow-up mode (C1);
- the hierarchy routes (E3 zero modes, matter Kahler metric) (B2);
- board units reporting pulls (H1 coverage).

## Update 3 Dec 04:00Z: walker rule v2 and the SERAPIS inflaton
- **Inflaton.** The lead's inflaton is SERAPIS, with tilt C = chi/(4 (2 pi)^3 Vol). Its n_s fits for Vol 4.5e4-1.3e5. Blow-up inflation (C1) is relabelled a reference model.
- **Walker rule v2** (locked PREREG_C427_W2). At the IN 108 / OUT 27 tie, rule v1 picked 2.11|0.1126, whose n_s pull is +11.4 sigma. Rule v2 breaks ties by the Gaussian-pull chi^2 and picks W0 5.78, g_s 0.1104, Vol 6.7e4.

Derive stages re-run on the v2 vacuum (cloud; A1, A3, L1 and V1 need the full v2 flux and run on the PC):
- **C1s SERAPIS: PASS.** n_s 0.9727 (-0.0 sigma), r 4.6e-4, running -0.0010 (+0.5 sigma).
- **H1 pulls: PASS.** chi^2 13.3 for 12 dof (p 0.35); it was 144 at the v1 vacuum.
- **B6: EDGE.** Gap 2.42 at M_s 1.5e15; k_Y 1.49 needed.
- **B7: FAIL by lock.** tau_p ~ 2.5e32 yr from the generic estimate (no X bosons; U(1)_B perturbative).
- **C1 reference: FAIL.** COBE would need Vol 2.4e6.
- **B8 / D4: FAIL.** The hidden glueball is still above M_s.
- **Unchanged:** C2, A6, E2 PASS; C4, A7, A2, A5b EDGE; B1, B3, D2, D3 FAIL; E1, D5 DATA; B2, B4, B5, A4 ESTIMATE; C3, D1, L5, L6 OPEN.
- **A5:** the cloud board reads the D3 tadpole budget as OUT because its vacuum_reach state is not the PC's. The PC run decides.

Volume tension after v2: SERAPIS n_s, BBN, N_eff and hypercharge all sit at Vol 4.5e4-1.3e5. Only the reference blow-up inflaton and the hidden EFT want more.
The main structural conflict is therefore gone. The hidden EFT (B8) remains.

## Update 3 Dec 15:55Z: gaps batch (C428)
- **A5c O3 planes: EDGE.** Resolving the Z12 point (C^3/Z12, weights 7, 2, 3) leaves 7 isolated fixed points: 7 O3-planes and a D3-charge shift of 1.75. The board's tadpole room assumes none.
- **C3b leptogenesis: PASS by lock.** The SERAPIS inflaton (5.0e12 GeV) decays to right-handed neutrinos (M1 2.1e10). Thermal leptogenesis is closed (T_rh 6.4e8 < M1). The non-thermal route gives eta_B <= 9.9e-10, but only with maximal CP violation and a branching ratio >= 0.62.
- **B8b hidden sector: ESTIMATE.** On its own rigid cycle the hidden glueball sits below M_s once tau_h >= 8.8 (N = 2) to 22 (N = 5). The B8 FAIL holds only for the LVS small cycle.
- **D2b S8: ESTIMATE.** A non-clustering DM fraction of ~1.3 % (DES Y6) or ~0.5 % (KiDS) gives the needed suppression (neutrino analogue).
- **Fixes:** derive stages E1/E2 renamed DE and LI7 (they clashed with the engine's ids); CubeMind node parallel set to 1; STOP_OTHER_LLAMAS.bat added on the Desktop.
- **Still with CubeMind (research):** B3 (D7 embedding), A2/A3 (twisted periods), B2 (E3 / Kahler numbers), H1 coverage (board pulls), D1/D3 (dark-atom parameters).

## Update 3 Dec 16:45Z: research batch done by Claude (C428)
- **D1b dark wall from r = v_D/v alone: FAIL.** The mirror model (r 1-1000, xi_D 0.05-0.4) never fixes U48 extra radiation, U57 cores or U57 cluster. These are structural for the mirror dark sector. Best point: r = 1, xi_D 0.1, with 4 dark lights OUT; the hand-set (non-derived) dials also leave 4 OUT.
- **B3b 3-7 spectrum from RR tadpoles: EDGE.**
  - Tadpole cancellation fixes the D7 states: 6 doublets, 3 coloured states and 15 singlets.
  - That gives 18 doublets in total, so the Witten anomaly cancels and the "4th doublet" question is answered.
  - But every renormalisable coupling with D7 states carries colour. There is no renormalisable lepton Yukawa, so lepton masses need higher-order or instanton terms.
- **A2b Vafa count: EDGE.** The count reproduces h21 = 49, h11 = 13 (chi = -72) and the engine's 43 / 36 untwisted moduli. The 6 extra moduli come from twisted sectors 10, 15 and 20, and all 6 are sigma-even: the orientifold keeps them, and they are not in the period series. Deviation D1 corrected the control constant (4 + 2 h11 + 2 h21).
- **Not closable without new machinery (stays as recorded):**
  - B2: the actual E3 zero modes and the matter Kahler metric.
  - A3: glue vectors, which need the twisted-cycle periods.
  - H1 coverage: the board's threshold lights do not carry sigmas.

## Update 3 Dec 16:30Z: full cloud run + machinery batch (C429)
- **Full engine run** in the cloud on the PC's caches: 72 stages, teeth ALL_PASS, FINALIZED. Vacuum N = 125, g_s 0.1104, W0 5.78, board IN 107 / EDGE 13 / OUT 28.
- **Q:** 89 solid IN, 25 solid OUT; chosen vacuum z = 0.82 vs the ensemble.
- **H1b: PASS.** All 29 board pulls give chi^2 30.0 / 29 (p 0.41). With the Spite lithium value: 87.
- **T1 (D3 tadpole vs SERAPIS n_s): FAIL.**
  - Of 170 distinct window vacua, 3 fit the tadpole (N <= room_left 88 = 136 - 48 D7-wall budget) and 13 fit n_s. None fits both.
  - The smallest N with a good n_s is 100, so 12 units of D3 charge are missing (a lighter D7-wall budget or a larger tadpole).
  - The tadpole-fitting vacua: N 85 has n_s +11.5 sigma; the two N 80 vacua are outside the SERAPIS range.
  - Correction: an earlier note said the v2 D3 budget "would sit at the edge". That was wrong: the wall budget is 48, not ~10, and U82 is correctly OUT for N = 125.
- **A2c twisted moduli: EDGE** (parallel agent; lock hashed before its run).
  - Twisted x twisted products (Krawitz 0906.0796 eq. 2.7) are degree 2, but none is G_SL-invariant. So D_aD_bW = 0 for all 6 sigma-even twisted moduli.
  - They are massless at quadratic order by symmetry, whatever the OPE normalisation.
  - 6 quartic terms are allowed; their coefficients need 4-point twisted correlators.
  - Control: reproduces an untwisted D_aD_bW exactly.
- **B2c E3 instantons: FAIL** (parallel agent; lock hashed before its run).
  - The 18-field dP3 quiver has no arrow-reversing involution (0 even ignoring ranks), so the dP3 point cannot sit on the O7 in this phase.
  - No E3 among 312 candidates (fractional, divisor, perfect-matching) lifts the massless quark: U(1)_5 charge rule plus zero modes.
  - B2's E3 route is forbidden at the dP3 point. The Majorana N N term (B4) is undecided: it needs the O7 action on the divisors.
  - Controls: the C^3/Z3 case of 0711.1316 (Ibanez-Uranga) is reproduced.
- **T1b tadpole with one D7 wall: PASS.**
  - With no mirror dark copy of the visible quiver (D1b showed the mirror fails anyway), room is 112 (113.75 with the 7 O3s).
  - 3 window vacua fit both the tadpole and SERAPIS n_s. Best: N 100, W0 3.79, g_s 0.1065, n_s pull -0.1, board IN 107.
  - The v2 vacuum (N 125) does not fit even then. A single-pass run's walker picks that N 100 vacuum.
  - Adopting one wall is a model choice for Danny.

## C429 dark-side reach, grab and press (3 Dec 2026)
- **DGP** (PREREG_C429_DGP + DEVIATIONS D1-D3): reached 18 752 dark rank assignments, grabbed all 8 248 that fit the D7 room (41 distinct dark forces, all confining), 1 559 board spins.
  FAIL: no copy lights every dark light IN. Best: SU(3) with 4 flavours at r = v_D/v = 1000, xi_D 0.1: 18 IN / 1 EDGE / 4 OUT (hand-set dark point: 5 OUT).
  Danny's inverse hypothesis (dark scales below ours, r < 1): NOT SUPPORTED - best r < 1 has 8 OUT, best r >= 1 has 4 OUT; r 1e-3..0.1 sits at 9 OUT.
- **DGP2** (PREREG_C429_DGP2): the two lights no copy fixes, over all 48 rail sets x 41 contents (1 468 of 1 968 spins returned; all 48 rail sets checked directly for both inputs).
  - extra_radiation STRUCTURAL: it is the volume-modulus axion (dN_axion 0.47-1.43; limit <= 0.09). Needs a Giudice-Masiero z >= 4.1 with one Higgs pair - not derived.
  - alpha_MZ STRUCTURAL and VISIBLE, not dark: alpha_EM^-1(M_Z) 83.6-87.7 vs 127.95 from the hypercharge running (k_Y 1.123). A D7 U(1) fix needs tau_Y ~ 83; the vacuum has tau_s 1.8, tau_b 1269 - no cycle of that size.
  - Best full board: 26 OUT (lead master 27) with the master rails and the SU(3) n_f 4, r 1000 dark copy. Master unchanged (Danny decides).
- **CURVE** (PREREG_C429_CURVE + D1-D2; fixed board PREREG_C429_U4WALL): 51 vacua in g_s 0.100-0.150 with N <= 112 (6 new; steered seeds aimed at g_s 0.100-0.115,
  N <= 112 before solving, volume aim). 2 601 spins. EDGE: all 8 pressed pass 4/4 hard checks (n_s, chi^2, uplift, eta_B) at 26 board OUT (the floor), chi^2 30.6-31.5/29.
  Top: N 105, W0 3.89, g_s 0.1081 + dark SU(3) n_f 4, r 300 (m_pD/m_p 2.5e3, xi_D 0.076 from the reheating split). No cliff on the fixed board (no vacuum >= 30 vacuum-side OUT).
- **TARGET** (PREREG_C429_TARGET): all 26 OUT steered at once from the STEER best point; 93 single rail/dial moves + ascent + pairs + knob needs.
  Rails alone: 26 (every rail that clears a light breaks another: fermion_model 2/4 fixes nu_split but breaks CKM; hid_balance fixes hidden_EFT, breaks hidden_cosmo;
  blow-up inflation fixes the LVS barrier, breaks n_s and COBE). Rails + dials: 24 (DIAL thread_amp 1e-4 -> 1e-2 clears both U63 scalar dark-energy lights; an assumption).
  Knob needs (not derived): z_GM 5 clears extra radiation + moduli axion DR (matches the derived need z >= 4.1), zD -0.1 the moduli split, knob_hid, knob_mgD, knob_Li7.
  No move in the engine touches the other 18: flavour 6, hypercharge 3, DESI-type dark energy 3, baryogenesis 2, LVS barrier, S8 (DES), IGMF, COBE (blow-up lens) - these need new derivations.
- **STEER** (PREREG_C429_STEER + D1): 3 batches, 2 583 spins, stopped by its rule (no gain in two batches); its 3 vacuum searches found 0 new vacua. EDGE: 7 of 8 pressed pass 4/4
  at 26 OUT (chi^2 30.6-31.5/29). Top: N 105, W0 3.89, g_s 0.1081 + dark SU(3) n_f 4, r 3000 (m_pD/m_p 5.8e3, xi_D 0.076): n_s +0.6 sigma, chi^2 30.6/29 (p 0.38).
  The 8th (N 85, g_s 0.1126, volume 1.9e4) has 26 board OUT but n_s +11.5 sigma and chi^2 162 (2/4): equal OUT counts can hide very different fits - the press is needed.
- **TARGET2** (PREREG_C429_TARGET2 + D1): touch-based steering (conditional on rails). 26 -> 22 OUT with three moves, no new OUT:
  DIAL thread_amp 1e-4 -> 1e-2 (clears U63 scalar axion + scalar dark energy) and RAIL sfermion_channel = 1 + DIAL p = 0.57 (m_0/m_Phi ~ 1/sqrt5; dN_axion 0.13;
  clears extra radiation + moduli axion DR - the published sequestered-LVS result 1511.05447). Pressed: n_s -0.1 sigma, chi^2 29.6/29 (p 0.43), eta_B PASS, uplift PASS (4/4).
  Both dial values are assumptions (labelled), not derivations; master unchanged (Danny decides).
  Still OUT (22), by bridge root: R1 flavour 6, R3 hypercharge 3, R4 dark energy 3 + moduli split 1, R5 hidden EFT 1 + dark plasma 1, R7 Li7 1 + S8 1,
  baryogenesis 2, LVS barrier 1, IGMF 1, COBE (blow-up lens) 1.
- **TARGET3** (PREREG_C429_TARGET3): every mechanism field.py implements, spun together (261 moves, 3 261 conditional touches, 418 clearing pairs). 26 -> 19 OUT, no new OUT:
  RAIL coupled_de = 1 (dark energy as the coupled field, C364) + DIAL dd_beta -0.2 + DIAL dd_slope 1.5 clear the whole R4 dark-energy group (DESI fit, drift, coupled,
  scalar axion, scalar dark energy); RAIL sfermion_channel + DIAL p 0.57 clear extra radiation + moduli axion DR. Pressed: n_s PASS, chi^2 29.6/29 (p 0.43), eta_B PASS, uplift PASS.
  Dials are assumptions (labelled); master unchanged. Not moved by any mechanism the engine has (19): R1 flavour 6 (knob_kappa with flavour_vev does not clear them),
  R3 hypercharge 3, baryogenesis 2 (knob_cpAD, AD_cut_winding do not), moduli split, hidden EFT, dark plasma, Li7, S8 (DES), LVS barrier, IGMF, COBE (blow-up lens).
- **DHIGGS** (PREREG_C429_DHIGGS): the modulus's dark Higgs channel now follows the chosen dark copy (partial copy: no dark Higgs; mirror: unchanged, control PASS).
  U60:moduli_split goes IN -> **18 OUT** at the TARGET3 point (coupled-field dark energy, sfermion channel + p 0.57, partial dark SU(3) n_f 4 r 3000). This one is a
  derivation (consistency with D6), not a dial.
  Remaining 18 and the next derivation each needs: R1 flavour 6 (Kahler-side hierarchy from the dP3 blow-up - the quiver has no quartic loops, C148);
  R3 hypercharge 3 (k_Y 1.123 is the minimum over the 12 dP3 hypercharge embeddings; needs blow-up/D7 U(1) mixing with real divisor volumes of a723);
  baryogenesis 2 (wire the C3b leptogenesis route onto the board as a rail: CP-phase fraction from eta_max); hidden EFT, dark plasma (partial-copy dark-atom model);
  Li7, S8 (data tensions, R7); LVS barrier, IGMF, COBE (blow-up lens).
- **BARYO + U65** (PREREG_C429_BARYO_U65): U65 (blow-up reference lens, "not counted") taken off the lead's scored lights (-1). New RAIL baryo_mech = 'lepto' puts the
  C3b route on the board: M1 = M_s e^(-2 pi tau_s), non-thermal leptogenesis from the inflaton (T_rh 6.4e8 GeV < 1e9, m_inflaton 5.0e12 > 2 M1). eta_max ~ 6.5e-10, just
  above 6.1e-10: matter_asymmetry IN, asymmetry_tuning IN with 23 % of CP phases working (marginal: it needs a near-maximal phase). Control: rail off -> identical lights.
  Lead at the steered point + DHIGGS + lepto: **15 OUT**: flavour 6 (U40, U42 x5), hypercharge 3 (U53 x2, U56), hidden EFT, dark plasma, Li7, S8 (DES), LVS barrier, IGMF.
- **DFLAT** (PREREG_C429_DFLAT): Kahler cone of a723:x2 enforced (6 600 points at Vol 6.74e4). 14 divisors stay positive; 11 of them reach tau_Y ~ 84 (c = 1/2), and
  556 (divisor, small D7 flux) pairs have a D-flat locus crossing that window. Verdict NON-UNIQUE: the D-term can hold the hypercharge cycle there but does not pick it;
  10 Kahler moduli stay free after Vol, tau_s and one D-term. Closing R3 needs the loop potential of the spare moduli (open research), not a search.
- **COND** (PREREG_C429_COND): labelled CONDITIONAL build on top of the 15-OUT derived record. Greedy fewest-knob steering + fine tuning of two choices:
  CHOICE knob_tauY 85 (inside DFLAT's 556 allowed D-flat choices; clears sin2w, hypercharge D7, alpha_MZ), knob_Li7 3 (lithium nuisance), knob_S8 0.01, knob_hid 0.01,
  knob_mgD 0.01, knob_B 1e-15 G (IGMF) -> **7 OUT**, chi^2 29.6/29 (p 0.43). Left: flavour 6 (only a full Yukawa-texture fit would hold them: zero predictive power)
  and the LVS barrier (no knob; structural - inflation scale above the volume barrier). Never reported as derived; the record stays 15 OUT.
- **VFUNNEL** (LENS, PREREG_C429_VFUNNEL + D1): vortex-funnel constant-contraction test on 5 of today's cascades, Dirichlet null, Bonferroni x5.
  Dark copies p 0.73, vacua p 0.042, steered search p 0.48, steering ladder p 0.072, joint grid p 0.98 -> family NULL (best 0.042 x 5 = 0.21). Doubling-circle
  (ratio ~1/2) lens: 1 of 17 ratios, vs a null share of about 0.03-0.09 per cascade -> NULL. The cascades are set by physics cuts (tadpole, volume band, convergence),
  not a fixed ratio. Kept as a regression lens; the RNS dual engine (D2593, MAPS-EXACTLY) stays the vortex tool with real use (exact integer speed).
- **E3SMALL** (PREREG_C429_E3SMALL): every LVS formula in the engine uses a = 2 pi on the small cycle = an E3 instanton, not a gaugino condensate (a = 2 pi/N);
  U22's hidden-condensate lights test a sector the lead does not contain -> not applicable. Derived record: **14 OUT**.
- **Dark photon mass (finding, not adopted):** for the dark SU(3) n_f 4 copies, 537 of 715 assignments have every dark U(1) anomalous -> Green-Schwarz / Stueckelberg
  mass ~ M_s (generic). That clears U57 plasma but turns U57 cores OUT (no light mediator, no self-interaction): net 0. A light dark photon (~keV) would clear plasma and
  keep cores (13 OUT), but nothing derives a keV mass: needs one of the 178 anomaly-free assignments plus a small Higgs/Stueckelberg mass - CONDITIONAL.
- **RADFLAV** (ESTIMATE, PREREG_C429_RADFLAV): the light family at a dP singularity gets its mass from loops once the bulk breaks the local flavour U(1)
  (1102.1973 sec. 6). Gravitino-dominated F-term (k = 1): m_rad ~ v/V = 174 GeV / 6.74e4 = **2.6 MeV**, vs m_d(M_Z) 2.9 MeV and m_u 1.27 MeV (chance P = 0.043):
  SUGGESTIVE. k = 1/2 (670 MeV) and k = 3/2 (10 keV) miss. O(1) loop factors unknown; one number, not the 6 flavour lights. Next: the full loop computation
  (gaugino + A-term + flavour-violating soft-mass diagrams of 1102.1973 sec. 6.3) on the lead's soft terms, for all three light masses.
- **IGMF**: the blazar lower bound is robust (beam-plasma instabilities measured too slow, 2509.09040), so U61 needs a magnetogenesis mechanism; none in the model (BLOCKED).
- **Dark copy U(1)**: the record's example copy (dP1 ranks [2,3,1,3]) has an anomalous dark U(1) (mixed anomalies -2, -2, 4) -> Stueckelberg mass ~ M_s:
  then plasma IN, cores OUT (count unchanged at 14). Choosing among the 178 anomaly-free assignments keeps the massless-photon reading. Recorded, not changed.
- **LOOPTAU** (NATURAL-O(1) tier, PREREG_C429_LOOPTAU; agent report): only divisor (4,-1) of a723:x2 is fibre-like; the published loop potential puts a fibre at
  tau = (g_s^2 V R)^(2/3) = 83.6 R^(2/3) (g_s^2 V = 764.5). A D7 U(1) there with c = 1/2 and **R = 1** gives sin^2 theta_W(M_Z) = 0.2308 (data 0.2312) and
  alpha_EM^-1(M_Z) = 128.2 (data 127.95): sin2w, alpha_MZ and hypercharge_D7 IN -> **11 OUT** in this tier; chi^2 29.6/29, n_s, eta_B, uplift PASS.
  Open (why not DERIVED): R = (C^KK)^2/(alpha C^W) is O(1) but not computed (alpha from a two-modulus reduction), the fibration (c2.D > 0, nef) unchecked, c = 1/2 chosen.
- **Radiative light masses** (agent, CONDITIONAL): BFPT gluino/bino loops (hep-ph/9902443 eq 3; 1002.0227 eq 13) with a first-family A-term A_11/m0 = Vol^-1/2
  give m_d 3.0 MeV (data 2.9), m_u 3.9 (1.27), m_e 0.21 (0.487) with O(1) bands; needs the F-term of a modulus at zero vev (the dP3 blow-up) and isospin/lepton
  O(1) factors ~1/3, ~2.5; with Vol^-1 it is 250x too small. Heavy hierarchy (m_c/m_t, m_s/m_b) blocked (needs the Kahler blow-up split, r ~ 0.004-0.02;
  1/sqrt(Vol) = 0.0039 sits at its edge - hypothesis). The 6 flavour lights stay OUT.
- Engine speed (plan S2): in-process vocabulary and equation-token caches in wheel_memory: recorded spins 0.236 -> 0.115 s (2x); lights unchanged (golden PASS).
- **Fibration check (LOOPTAU's open point, done):** divisor (4,-1) of a723:x2 has c2.D = 24, D^3 = 0, D^2.D_j = 0 for every toric divisor, and D.C >= 0 on all 60
  Mori rows (nef): it is a **K3 fibre** - the host is K3-fibred, so the fibre-modulus loop stabilisation of 0805.1029 genuinely applies. LOOPTAU's only open input is R.
- **Fibre inflation on the K3 fibre (checked, not an option here):** the engine's 'fibre' branch is a placeholder (r from n_s only). Analytic scale: fibre inflation
  runs on the loop potential, V_inf ~ W0^2/V^(10/3) M_P^4 = 1.2e-15 (before g_s^2 C^2 ~ 1e-2), while A_s with r ~ 0.005 needs ~1.8e-10: short by ~1e5; it would need
  Vol ~ 1e3, not 6.7e4. So the K3 fibre fixes the hypercharge cycle (LOOPTAU) but cannot also be the inflaton at this volume; SERAPIS stays, and the LVS barrier stays OUT.
- **TARGET3b** (TARGET3 rerun with the new rails tauY_loop, baryo_mech, loop_R): from 23 OUT (rails off, U22/U65 n/a, DHIGGS in): **rails alone -> 15**
  (tauY_loop, coupled_de, baryo_mech lepto - no dials); rails + dials -> **11** (+ thread_amp, sfermion channel + p 0.57, dd_beta -0.2, dd_slope 1.5).
  Left (11): LVS barrier, flavour 6, Li7, S8 (DES), dark plasma, IGMF.
- **VOLSTAB** (NATURAL-O(1), PREREG_C429_VOLSTAB; agent report): pure LVS cannot hold the volume under SERAPIS (exact uplifted barrier H_b 2.6-3.8e9 GeV - u39's
  1.7e10 is 5-7x lenient; r_max 2-4e-10). With the inflaton sector holding the volume (K ⊃ -beta (T+Tbar)|X|^2, 1003.4265 / 1112.4488; beta = 1 natural) the barrier
  light reads IN -> **10 OUT** in the natural tier. Open: beta, SERAPIS as an F-term sector with a stabiliser, overshoot |ln Vol_inf/Vol| <= 0.8.
- **Light dark photon** (agent): Stueckelberg mass at a singularity (1103.3705 eq 2.15) is 0 or >= 6e12 GeV - cannot reach the keV-MeV window
  (4e-14 eV < m < ~13 MeV for bound dark hydrogen). Only a separate light dark Higgs would do it (not derived): BLOCKED / CONDITIONAL.
- **IGMF** (agent): axion-hypercharge at the end of inflation, a dark-QCD transition (N_f = 4 likely not first order) and closed-string axions all fall short
  (B ~1e-17 G at 1e-9 Mpc vs 3e-13 G needed). Only a helical field made at reheating reaches it (4e-13 - 1e-12 G), needing a phi F Ftilde coupling to U(1)_Y,
  efficient gauge preheating (clashes with the perturbative T_rh 6.4e8 GeV) and a favourable baryon-isocurvature outcome: CONDITIONAL, not wired.
- Tiers now: DERIVED 14 | rails only 15 (no dials) | NATURAL-O(1) (rails + natural O(1) coefficients + labelled dials) **10** | CONDITIONAL (knobs) 7.
  Remaining in the natural tier: flavour 6, Li7, S8 (DES), dark plasma, IGMF.
- **Conditional tier updated:** natural tier (10) + 4 labelled knobs (Li7 3, S8 0.01, dark-photon mass 0.01, B 1e-15 G) -> **6 OUT, all flavour**; chi^2 29.6/29 (p 0.43),
  n_s, eta_B, uplift PASS. The hypercharge knob is no longer needed (LOOPTAU). Flavour: the board's best texture (M5, 11 parameters, Y_e = Y_d, dP1 blow-up)
  has chi^2 181 for 4 dof - the texture itself fails; a new texture (radiative light family + blow-up r = Vol^-1/2) is the next model-building step.
- **M6** (PREREG_C429_M6): FAIL. Radiative light family + r = Vol^-1/2 = 0.0039: chi^2 160 for 2 dof (a_u 6.3, a_d 0.69, a_e -0.45); with r free (M6r) 167 for 1 dof.
  Diagnosis: the lights that stay OUT (c/t, mu/tau, Delta m^2 ratio, PMNS s^2 theta12, s^2 theta23) come from the texture's Pati-Salam relations, Y_e = Y_d and
  m_nu ~ Y_u Y_u^T (fermion.py "PS"). The lead is the SM at a dP3 point, not Pati-Salam - the flavour lights test a texture from the earlier PS branch.
  Next model-building step: an SM-at-dP3 texture (independent lepton couplings, G49; neutrinos from the inverse seesaw with the 77-sector singlets, G09) - then refit.
- **CORRECTION (tier labels, 3 Dec):** the "derived record 14 OUT" above included assumption dials (p 0.57, dd_beta, dd_slope, thread_amp) and mechanism rails.
  With one definition for every tier (ufe_tiers.py, WIRING_MAP_C429.md): **DERIVED 23** (derivations and board fixes only) | **RAILS 15** (+ leptogenesis,
  coupled-field dark energy, hypercharge on the K3 fibre at R = 1) | **NATURAL 10** (+ inflaton-held volume, sfermion channel + p, dark-energy dials) |
  **CONDITIONAL 5** (+ knobs and the fitted SM-at-dP3 texture M7). The TIERS stage now computes these every run.
- **M7** (FITTED, PREREG_C429_M7_TIERS): SM-at-dP3 texture without the Pati-Salam relations (own lepton and neutrino vectors, 27 parameters): first Nelder-Mead fit
  chi^2 178 (stuck - 27 dimensions); down masses move IN; a trust-region refit is running.

## C429 agents round (3 Dec 2026, lock PREREG_C429_AGENTS)
- **M8 (one blow-up per sector):** chi^2 0 with 29 params on 15 anchors - fitted, not predictive. Locked ordering test r_u < r_d < r_e **FAILS** (r_u 0.0098, r_d 0.0068, r_e 0.31). Enters CONDITIONAL as fermion_model 8: CONDITIONAL tier now 1 OUT (was 5).
- **Flavour geometry (agent G2):** the dP texture's 2nd/3rd mass ratio is set by r AND the Higgs-VEV direction; the fits carry the hierarchy in the Higgs alignment. dP_higgsing_flavour rail predicts 0/15. Literature has no one-curve-per-sector rule; LVS D-terms set r = 0 by default (0810.5660). One conditional prediction: r_u = Vol^-1/2 with Y_H = 0 gives c/t 0.00385 vs 0.00368 (M_Z value; running not done) - lockable next.
- **Loop ratio (agent R):** base coefficient alpha = 1/2 DERIVED (k = D_b^2 D_f = 2). tau_f = (g_s^2 V R)^(2/3), R not fixed by literature: tau_f 2-133 (CONDITIONAL).
- **VOLSTAB (agent R):** sequestering alone BLOCKED (runaway); beta coupling works at beta*tau_b = 1/3 (m_V/H = 6), window 0.15-0.74 - tuned, CONDITIONAL.
- **Partial dark copy, U83 (agent K), new on the board:** DM = asymmetric 3.2 TeV dark baryons (thermal freeze-out fails, symmetric part 3e-5); needs knob n_BD/n_b = 1.5e-3 (relic EDGE). Cores OUT (sigma/m 3e-5 cm^2/g at the unitarity ceiling). Plasma IN for neutral DM. Dark pi0 lifetime 5e27 s at M_s 3e15 -> **pi0_BBN OUT** unless M_s <~ 3e8 GeV or another portal (new open problem). Flag: board dD_p 3460 vs darkmirror running kappa ~11 - inconsistent, left as is.
- **Registry refresh (agent D):** switched dm21 -> JUNO 207 d 7.388(78)e-5, sin2w_MZ -> PDG 2026 0.23122(6). Added *_alt (not switched): omega_b CMB-SPA, s2th13/s2th23 NuFIT 6.1, dm3l JUNO, delta_CP NuFIT 6.1, IGMF conservative 2e-17 G. Details cloud_runs/C429/REFRESH_agentD.md.
- **LANDSCAPE stage:** 480 points (48 vacua x 2 dark contents x 5 r): separability residual 0.47 OUT (sides nearly independent); lights by side vacuum 13, dark 3, both 4, fixed 8; co-flip blocks: {flavour 6 + Li7 + IGMF} (move together), {n_s, sin2w, extra radiation, moduli DR}, {asymmetry pair}; one volume cliff Vol 2.9e4 -> 4.0e4 (17 -> 13 OUT); best 10 OUT at the lead (dark r = 1000).
- Goldens re-snapped under this lock (U83 lights added; tier_CONDITIONAL uses M8).
- **CT (lock PREREG_C429_CT):** r_u = Vol^-1/2, Y_H = 0 -> c/t 3.85e-3 vs SM y_c/y_t at 1e16 GeV 3.26e-3 (2510.01312 Table 2): +18% -> **EDGE** (MSSM bracket +37%). The 4% "match" at M_Z was the wrong scale.

## C430 SUPERSEDE (lock PREREG_C430_SUPERSEDE)
- **U84 (agent N), SM at dP3 neutrino scale:** LVS Weinberg operator (Conlon-Cremades hep-ph/0611144) gives m3 = 5.1e-4 eV vs 0.050 -> **OUT** (needs Vol 6.6e10). Instanton seesaw needs S ~11 with y_D ~7e-3 (CONDITIONAL); Dirac needs y ~3e-13 (BLOCKED perturbatively). The PS U40 neutrino lights and the mirror U57 lights are n/a for the lead, replaced by U84 and U83.
- Tiers now: DERIVED 24, RAILS 16, NATURAL 11, CONDITIONAL 3 OUT (cores, dark pion, neutrino scale).
- **IGMF (agent B):** inflaton -> hypercharge phi F Ftilde is BLOCKED for D3s at dP (f_a = S + q_a T_loc, 1206.5237; inflaton axion pinned). Forced xi 3-8 gives 3e-20-1e-18 G (OUT). The earlier 4e-13-1e-12 G was the equipartition ceiling, not a production estimate, and maximal helicity at that level overproduces baryons (Fujita-Kamada 1602.02109; Kamada-Long 1610.03074). EXTRAS corrected. IGMF stays a KNOB (knob_B) in NATURAL/CONDITIONAL; derived route open: non-inflaton sources. u61hel.py saved (not wired: returns OUT = same as now).
- **Higgs direction (agent H):** dP3 hexagon symmetry allows only m^2*1, so the quartic sign lambda2 picks the branch: democratic (no hierarchy, chi2 ~1e4) or single-axis / Y=0 (m2/m3 = r exactly). On the good branch the direction freedom collapses into r. One r = Vol^-1/2 matches c/t only; s/b (-4.9 sigma) and mu/tau (-7.9) need other r's. CKM and first generation BLOCKED by direction alone (need delta terms). Locked CT verdict stays EDGE (+18%, PREREG_C429_CT 10/20% rule). Pattern r_i = Vol^-1/2, -1/3, -1/4 fits all three to <0.5 sigma but was chosen after seeing targets: numerology, not a result (not locked as a prediction). Next: compute lambda2 from dpsuper.py F/D terms.
- **Moduli dark radiation (agent M), CORRECTION:** the sfermion rail does not "solve" dark radiation; at the NATURAL point U60:moduli_axionDR is EDGE (dN_eff 0.134, 2.7 sigma vs limit dN <= 0.086 from 3.044 vs 2.99+-0.07), not IN. The channel needs p tuned to 0.57 +- 0.01 (max at c = 1/sqrt5) - a dial, not derived; at derived p 0.75 it is open but negligible (c^4). IN needs Giudice-Masiero z >= 1.5 (nH 3 + best sfermions) to 4.1 (nH 1). quiver_higgs = 3 may count lepton doublets (same arrow type) - flagged.

## C430 round 2 (locks TIERFIX, REFFIX, RTWO + deviation; referee report in cloud_runs/C429/agents)
- **Referee BLOCKER fixed:** hypercharge running used (3/5)b1 for the unnormalised alpha_Y^-1; corrected to (5/3)b1 (41/6, 11). This had been turning the hypercharge lights IN.
- **Hypercharge loop:** with correct running sin2w needs loop_R = 0.185 (tau_Y 27) - above the literature band (<= 0.071; agent R2: R = 0.0127 central, C^W > 0 not justified), inside the CCQ -pi^2-widened band. TUNED. The 'alpha_EM predicted to 0.02' check is circular (registry a2 built from the same data): voided.
- **VOLSTAB (agent V):** no derived hold. LVS bound H <~ m32^(3/2) (0806.0809) violated x312; Kahler-moduli inflation with r 4.6e-4 needs Vol <~ 620 (m32 ~1e15). STRUCTURAL CONFLICT between the inflation sector and the vacuum. Light rule now the agent-R window.
- **Leptogenesis (agent LG):** M1 = M_s e^{-2 pi tau_s} form justified (BCW), prefactor x and the B-L charge tension open; rail fixed to SUSY-consistent factors and x volume-modulus dilution (phi0 = M_P generic): **OUT** in RAILS/NATURAL. Needs displacement < 0.014-0.056 M_P (TUNED). Pattern: the same unheld volume breaks U39 and U36 together.
- **S8 (agent S):** board S8 had no coupling term; new U85. Old NATURAL beta -0.2 violates CMB |beta| < 0.073 and raises S8; no DESI-consistent coupling gives 0.79; best ~0.81 at |beta| <~ 0.02.
- **Dark energy (agent DE):** no LVS field at this vacuum is the quintessence (volume/fibre too heavy; axions need hilltop tuning <1e-18); slope 1.5 matches no geometric slope (nearest 2/sqrt3 fibre loop); rail IN depends on anchoring rho_c today (CMB-anchored OUT 3.7 sigma).
- **Li7 (agent L):** no late decayer works (D/H floor 1404.3090; 57k-point scan, 0 joint-IN); U44 stays OUT - open tension (stellar depletion) or a sub-GeV relic not in our sector.
- **Dark pions (agent P):** massive U(1): pions overclose x1e7; massless dark U(1) with neutral-dark-proton charges: pi0_D -> gamma_D gamma_D in 1.5e-20 s, Omega_pi 1.4e-3, plasma IN; cores still OUT (separate). Rail dark_U1_massless + qD_set 2 in RAILS.
- **Dark transition (agent T):** crossover for both kappa (no GW, no IGMF; best visible B 6e-18 G). IGMF requirement may be astrophysical (2505.14774) - CONDITIONAL.
- **Flavour r (agent F):** tachyonic bifundamental with sequestered soft masses gives r = m32/(sqrt2 M_s) ~ 0.004 - CONDITIONAL mechanism behind the Vol^-1/2 numerology.
- **Higgs quartic (agent Q):** DERIVED negative: lambda2 >= 0 (F-terms 0, D-terms sum of squares, top loop convex) -> democratic branch, m2/m3 ~0.58-0.82: the dP3 quiver with S3-symmetric Higgses cannot make the hierarchy; also charge-breaking vacua and a D6 vs up/down clash. Hierarchy needs S3 breaking (e.g. anomalous-U(1) D-term soft masses).
- **Saturated fits:** U42 lights from M8 (k 29 >= 15) now EDGE, not IN.
- **Tiers now:** DERIVED 25, RAILS 19, NATURAL 19, CONDITIONAL 4 OUT (cores, neutrino scale, S8 coupled, beta CMB); press chi2 30.8/29 p 0.38 (DERIVED-NATURAL), 29.6/29 p 0.43 (CONDITIONAL); n_s, eta_B, uplift PASS.
- **MINOR (m4, m9):** alpha2_inv_MZ rebuilt from sin2w 0.23122 (29.585); M7 k = 27. U53:hypercharge_D7 flips OUT at the margin: tiers DERIVED 26, RAILS 20, NATURAL 20, CONDITIONAL 5 OUT.
- **Higgs pairs / z (agent Z):** the dP3 quiver has at most 1 true H_u H_d pair (quiver_higgs counted 3 doublet arrows; now min(1, .)); the Giudice-Masiero term is forbidden perturbatively (U(1)_U2 charge -2), z ~ 7e-5 from fractional instantons. Dark radiation BLOCKED for any justified z (floor dN_eff 0.145, 2.84 sigma, via the sfermion channel at p 0.5725). Possible escape: volume modulus -> flavour-D7 gauge bosons (needs N_f >= 27) - next lane.
- **Cores (agent C):** the board's sigma/m was the unitarity ceiling (bug); natural dark-baryon scattering gives 3.5e-12 cm^2/g (kappa 3460) / 4e-5 (kappa 11); only a 1e-7-tuned dark deuteron resonance reaches cores. Cores relabelled LENS (requirement contested) - not in the OUT count; cluster bound tightened to 0.13 cm^2/g (IN).

## C430 round 3 (locks REF2, CORES, PROTON)
- **Referee round 2 fixed:** N1 k_Y bracket (hypercharge_D7 no longer stuck OUT), N2 U85 continuous + one beta default + no double count, N3 press eta_B now matches the board (FAIL in RAILS/NATURAL), N4 unsolved freeze-out never reads IN, N5 dark photon choice -> TUNED, N6 board T_d in the dilution, N7 saturated-fit rule k >= n incl. nu_CP, N10 path, R6 one dark scale (running in DERIVED-NATURAL; the steered 3460 tie is TUNED).
- **Tiers:** DERIVED 23, RAILS 19, NATURAL 19, CONDITIONAL 3 OUT (neutrino scale, S8 coupled, beta CMB); 150 lights; chi2 30.8/29 p 0.38 (29.6/29 CONDITIONAL); n_s, uplift PASS; eta_B PASS only in DERIVED (no rail) and CONDITIONAL (tuned phi0).
- **Proton (agent PD), new U86: IN.** Perturbatively forbidden: U(1)_5 = 3B is an anomalous U(1) -> exact global symmetry; dim-6 instanton tau ~4e57 yr. CONDITIONAL non-perturbatively: fails only if zero modes are lifted AND D3-D7 fields absorb charge AND alpha_U1^-1 < ~2.1 (default 1.56 - the node-coupling sum rule vs SM couplings is a flagged inconsistency).
- **Vacuum A1/A2 (agent A):** A2 DERIVED: 43 polynomial + 6 twisted = h21 49. A1 CONDITIONAL: the flat direction is protected by charge (X carries 1, Y 3 mod 10) through order 6 and lifted at order 8 (X^7 Y); coefficient not converged (20%), massive fields not yet integrated out.
- **Two-loop flavour targets (agent Y):** at M_s with our thresholds, y_c/y_t = 2.89-3.19e-3 (tan beta 1-10), y_s/y_b 1.94-2.03e-2, y_mu/y_tau 5.88e-2; validated vs 2510.01312 (0.8%). Against these the CT prediction 3.85e-3 is +21-33% (the locked CT used the SM 1e16 value; verdict EDGE stands as locked, but the threshold-correct comparison would be FAIL - noted, not re-scored).
- **Coupled DE anchored at recombination (agent CA):** 1025-point scan: no point with DESI IN, |beta| < 0.073 and S8 IN/EDGE together; DESI-IN region (beta -0.07 to -0.03, lambda 1.1-1.3) gives S8 0.836-0.846 (3.9-4.7 sigma). The DESI/S8 pair cannot both be met by this coupled field.
- **D7 gauge-boson escape (agent G7):** BLOCKED/INCONSISTENT for every tadpole-consistent D7 setup; only stacked flavour D7s (>= 8xU(3)) fully Higgsed below 1.7e10 GeV without breaking SU(2)xU(1)_Y would work - no mechanism in the quiver.
- **Kahler-moduli inflation at our vacuum (agent I): STRUCTURAL WALL.** Blow-up: volume not held (CQ index 52.8; plateau 6.7x the barrier); even held, n_s 0.957 (-5.6 sigma). Fibre: COBE needs Vol ~635-716, then n_s 0.9728 only with a tuned loop ratio, r ~0.008, m32 ~8e14 GeV. No Kahler-moduli option keeps Vol 6.74e4, m32 8.9e12 and W0 together. Also: the vacuum's tau_s 1.85 needs lambda = 1, while dP3 geometry gives 0.192 (then tau_s 4.8, A_s 3.4e7) - the LVS small-cycle closure itself is flagged.
- **S3 breaking (agent S3):** a resolved exceptional curve (VEV on a_{k4}) + anomalous-U(1) D-term soft masses breaks S3 -> S2 on one Higgs copy (DERIVED size ~m_soft^2). With the 1312.0014 sign it pushes the wrong copy down (BLOCKED); with the opposite sign (CONDITIONAL) the vacuum is single-axis and charge-preserving, but one blow-up gives one r for every sector: c/t fits (+0.5 sigma), s/b (-4.9) and mu/tau (-7.9) fail. A hierarchy per sector needs three resolved curves (M8-like) - not predicted. Hypercharge must break S3 (c_i != c_j) for up and down masses.

## C430 round 4 (lock REF3)
- **Referee round 3 fixed:** N6b - T_d is now computed in field.py (same inputs as U60); the press eta_B now FAILS in DERIVED, RAILS and NATURAL (diluted 3.7e-12) and passes only in CONDITIONAL (tuned phi0). The earlier 'eta_B PASS only in DERIVED' line was wrong. R6b - U83/cores read kappa from LamD_ratio. P1/P2 - U86 uses the board alpha_G_inv; the light is EDGE when the worst case fails.
- **Tiers:** DERIVED 23, RAILS 19, NATURAL 19, CONDITIONAL 3 OUT (150 lights); chi2 30.8/29 (p 0.38), 29.6/29 CONDITIONAL; n_s, uplift PASS; eta_B FAIL except CONDITIONAL.
- **Second lead, fibre inflation at Vol ~700 (agent F2):** real flux vacua at g_s 0.16-0.17, W0 2.4-3.5, N 90-110, Vol 683-951. With the fibre n_s/r fed to U4 (r 0.0076, LiteBIRD-visible): DERIVED 23 / RAILS 20-22 OUT vs lead 23 / 19. Gains: baryogenesis IN, barrier EDGE, n_s IN with COBE. Losses: Higgs stability, soft scale, tan beta, last-reheating (m32 ~1e15). Volume only marginally held (V0/depth 1.1-3.1); loop ratio C2/C1 re-tuned to 0.22-0.24; cosmic strings G mu ~4.5e-5 would fail if scored. MIXED - adoption is Danny's call. Repo gap: field.py fibre branch does not set infl_ns/infl_As/infl_Nstar (agent F2 suggestion; not yet done).
- **Three blow-up sizes (agent B3), prediction written first (19:32:45Z):** BLOCKED. The three curves are S3-equivalent and diagonal (E_i.E_j = -delta_ij), so r_fi gives the same r for each up to O(1); at most 2 curves can resolve without breaking hypercharge, both in one quark sector; the quiver has no lepton fields. Pulls d/u -5.5, e/u -8.6. The post-hoc Vol^-1/2,-1/3,-1/4 ladder cannot come from this mechanism (allowed steps are Vol^(+-1/2) = 2.4 dex). Flag: dpsuper.solutions() caps at 2000 of 33,120 superpotentials (agent Q's 'all 2000' = a sample).
- **Absolute gauge coupling (agent NC), new U87: OUT (WALL).** D3 node sum rule: sum Re f_a = 1/g_s = 9.4 over 6 nodes (1.56 each at the symmetric point); the SM needs alpha_2^-1, alpha_3^-1 ~29-45 at M_s. Gap x3 (literal f = S) to x18 (sum rule); blow-up shifts and B-field periods only redistribute. Needs g_s ~0.004-0.035, or SU(3)xSU(2) on D7s (f = T). The board had only checked ratios (C148).
- **Small cycle with the dP3 geometry (agent LV):** lambda_dP3 = 1/(3 sqrt3), so lambda^(-2/3) = 3: the repo's lambda = 1, a = 2 pi vacuum is IDENTICAL at leading order to an SU(3) gaugino condensate (a = 2 pi/3, A_s ~1) on the dP3 cycle, with the true tau_s ~5.5. Then the E3 Majorana mass M1 = M_s e^{-2 pi tau_s} falls from 1.4e10 to ~1e2 GeV: leptogenesis (E3 seesaw) FAIL, y_nu3 unnatural, B2 E3 flavour factor 8e-14. The Majorana mass needs a separate cycle with tau <= 1.86 (open dial). Keeping an E3 with A_s ~1 instead moves Vol to ~1e12 (whole board shifts). Also: the exact (not leading-order) lambda = 1 minimum gives Vol 9.1e4-1.2e5. Not yet wired (field.py tau_s formula unchanged) - next lock.
- **VORTEX lens (lock PREREG_C430_VORTEX, LENS track):** (a) landscape around the lead (47 vacua): OUT rises outward from the lead (OUT = 23.8 + 0.72 r) - the lead sits in a basin (a centre); a log-spiral term adds a gain at k = 3 but the shuffle null gives p = 0.095 -> LENS-NULL (a weak hint, like L1's p 0.08; not combined - not pre-registered). (b) the scale ladder is an exact logarithmic spiral: ln(scale) steps -5.559 per rung = ln sqrt(Vol) - STRUCTURAL (it is the LVS power law, not new physics).
- **BEND lens (locks PREREG_C430_BEND, BEND2; LENS track):** do the derived flavour ratios step out from the centre in powers of a bending ratio? 9 quark/lepton/CKM ratios at M_s: sqrt(Vol) p 0.027, golden phi^2 p 0.044 (LENS-HINT), silver, Markov m5/m13, 3, 10 null; none survives x7 trials. Pre-registered replication on 5 independent neutrino numbers: sqrt(Vol) p 0.47, phi^2 p 0.56 - NOT REPLICATED. Verdict: no bending-ratio ladder in the particle ratios beyond chance.
- **COIL lens (lock PREREG_C430_COIL; LENS track):** the lead's singular point C^3/Z12 has weights (7, 2, 3): coordinate 1 walks the full 12-point star (7 = the coil's 5-step run backwards), coordinate 2 a 6-cycle (doubling-circuit length), coordinate 3 exactly {0,3,6,9} (the 3-6-9 axis) - the coil's three parts, one per direction. But 4 of the 24 possible Calabi-Yau Z12 points have the same split (p = 0.17) -> LENS-NULL: it is what a Z12 Calabi-Yau point must look like, not a special match. WP4 weights split {7,2} / {12,6,3} by digit root: chance 0.21.
- **FIBRE branch (lock PREREG_C430_FIBRE):** inflation='fibre' now reaches U4 (n_s, N*, A_s from agent I's kmi). At the lead A_s/A_obs = 1.6e-7 (COBE fails); at the Vol-683 vacuum kmi with default loop coefficients has no solution (wall) - agent F2 re-tuned C1, C2/C1 per vacuum (0.93, 0.217) to pass. Goldens unchanged (no tier uses fibre).
- **Referee round 4:** code clean; MAJOR doc fix - the 'centre basin' claim is withdrawn (the lead ranks 8th of 48 vacua; OUT slopes down toward larger Vol / smaller g_s). Map edges corrected. U87 target fixed to the locked 42.9 (deviation D1; OUT unchanged).
- **TAUS (lock PREREG_C430_TAUS):** lepto rail uses tau_s = 3 x 1.847 (dP3 lambda, SU(3) condensate reading); M1 collapses; U36 recovers only in CONDITIONAL with lepto_tau_M = 1.847 (TUNED). Tiers: DERIVED 24, RAILS 20, NATURAL 20, CONDITIONAL 4 OUT.
- **Z7 cycles (agent Z7, prediction first):** 4 compact + 3 curve cycles; one dP2 (D^3 = 7) in one of two triangulations; non-diagonal; real lambda ~0.18 means an E3 vacuum would sit at Vol ~2e15 - holding Vol 6.74e4 needs a condensate N ~3.1-3.3 (tau ~5.7-6.0). No LVS-fixed cycle reaches the rungs the board needs (M1, flavour r, seesaw): those stay put-in.
- **Twisted moduli vs the doubling cycle (agent TW, prereg 19:48Z):** LENS-NULL (best corrected p = 1.0; vs 200 random invertible LG models). The 6 twisted states are 3 pairs; no doubling steps (S = 0). All 43 polynomial moduli and every R-charge sit on the 3-6-9 gap (degree 30 = 3 mod 9) - a property of the degree, not a coil pattern.

## C430 SIMPLIFY (lock PREREG_C430_SIMPLIFY) - the simplified readout
- **Blocks:** DERIVED 24 OUT -> 12 independent blocks -> 9 REQUIRED failures (+ 1 LENS: IGMF; 2 DATA-TENSION: S8, Li7). RAILS and NATURAL: 20 OUT but the SAME 12 blocks / 9 required - the rails and natural dials remove copies, not independent failures. CONDITIONAL: 4 OUT -> 3 required (neutrino scale, beta CMB, gauge abs) + S8 data.
- **The 9 required failures:** volume hold (U39), baryogenesis, gauge coupling (U87), hypercharge, neutrino scale (U84), dark radiation, dark pions, flavour, dark energy.
- **Root merge:** 4 of the 9 point at the same move - smaller g_s / larger volume: gauge coupling (needs g_s ~0.004-0.035), neutrino scale (LVS Weinberg needs Vol ~6.6e10), volume hold (blow-up hold needs g_s <~ 0.015), hypercharge (absolute couplings). Baryogenesis follows the volume hold (dilution). Dark radiation (z = 0 in the quiver), dark pions (no portal), flavour (no geometric texture) and dark energy (no LVS quintessence) are separate.
- **Ladder:** M_s, m32, m_Phi, T_d, H_inf and the H ceiling sit on integer rungs (c 0.12-0.25); m_soft (p = 0.75) sits on a half rung (Vol^-3.5/2) and T_rh just off (c 1.2) - the ladder steps in half-rungs where sequestering powers enter.
- **Tuning pulls (dex outside the literature/derived band):** steered dark scale dD_p_set 2.06 (largest), modulus displacement phi0 0.85, dark-energy beta 0.44, Majorana cycle 0.43, loop R 0.42, sfermion p 0.04; volume hold beta has no derived band.
- **GN (lock PREREG_C430_GN): the gauge coupling fixes g_s, then predicts the neutrino scale.** Convention k = 2 (alpha^-1 = 2/g_s): g_s* = 0.0466 -> SU(3)-condensate LVS vacuum Vol 1.5e11-1.5e13 (W0 1-100), M_s 8e10-8e11 GeV, m32 7e5 GeV -> LVS Weinberg m3 = 0.066-0.31 eV; overlaps the target window [0.025, 0.10] at W0 1-3 -> **PASS** (k = 2 branch). Convention k = 1 (alpha^-1 = 1/g_s): g_s* 0.0233 -> m3 518-2405 eV -> FAIL. Caveats: 2 trials; the k = 2 branch was suggested by an exploratory table before the lock (look-elsewhere); Sum m_nu ~0.075-0.10 eV sits at/above the DESI bound (~0.064); the convention question is being settled (agent K2); the region creates new problems (inflation ceiling ~0.4 GeV, light volume modulus) - full board spin running (agent T3b).
- **Convention settled (agent K2): k = 1.** D3 DBI with Tr = (1/2)delta gives g_YM^2 = 4 pi g_s, alpha^-1 = 1/g_s (MAGOO eq 3.8: tau = 4 pi i/g^2 + theta/2pi = i/g_s + C0); node split tau_i = n_i tau/|Gamma| (Lawrence-Nekrasov-Vafa) -> each dP3 node alpha_a^-1 = 1/(6 g_s) at the symmetric point. k = 2 only arises from Tr = delta (Polchinski's g^2 = 2 pi g_s), which is not the alpha compared with the SM. **So the GN PASS was on the wrong branch: on the correct branch the gauge-fixed g_s (0.023 literal; 0.0039 per node) gives m3 ~500-2400 eV - FAIL. The gauge and neutrino constraints do NOT meet at one g_s.** P22 withdrawn as a positive result.
- **Third-lead board spin at g_s 0.0466 (agent T3b): WORSE.** 9 required failures -> 29 as-is (p 0.75 puts soft masses at ~MeV), 16-18 at best (p = 0, other inflation modules). Only the neutrino scale flips IN. New fatal problems: volume modulus ~2 GeV decays at ~1e14 s (moduli problem; dN_total ~1e14), CKLQ ceiling 0.4 GeV leaves no working inflation (fibre A_s 7e-39, blow-up has no LVS minimum), flux needs N 228 > room, proton relies wholly on U(1)_5 = 3B. Kept: the neutrino scale wants a large volume; a QCD axion window f_a ~M_s. The board prefers the current lead.
- **THERMAL fix (lock PREREG_C430_THERMAL):** a tiny E3 Majorana mass no longer counts as thermal leptogenesis; dilution applies to both branches; goldens unchanged.
- **Layer above: SM on D7-branes (agent D7):** best divisor (6,-1) (rigid, no intersection with the dP3s, supports a massless U(1)_Y); explicit U(3) x U(2) fluxes with chirality 3, FI terms vanish at tau_SM 43-46. Absolute gauge coupling IN (alpha3^-1 ~38-39 with tau_SM ~17-30 after the flux term); hypercharge possible (EDGE); dark radiation 370x smaller (Delta N_eff ~0.5-2.4) but still OUT; soft masses unsequestered (~1e12-1e13 GeV) -> new Higgs-stability failure; baryogenesis 20x more diluted; flavour c/t fit lost; D3 tadpole EDGE (room 110-122 vs N 100). Net 9 -> ~8-10 required failures: no net gain unless a mechanism keeps soft masses below ~1e10 GeV.
- **RESCORE (lock PREREG_C430_RESCORE):** B7 proton now uses the U(1)_5 = 3B result: EDGE (default 5e58 yr; worst case 5e25 yr; unprotected dim-6 3e33 yr). C4 dark radiation with 1 Higgs pair: FAIL (Delta N_eff 1.43; z >= 2.18 needed).

## C436-C437 (3 Dec 2026): node dials + fold loop (engine modes `nodedials`, `foldloop`)
Method: for each failing light, its own unit's inputs scanned x10^+-3 (pairs if none), IN windows to 1%, simple-form lens with a look-elsewhere guard, fit over 13 vacua, +-5%/+-10% perturbation, full-board confirmation; failures fold back (next candidate, upstream unit, joint constraint).
Result: 24 STRUCTURAL / 7 MECHANISM-SWITCH / 5 CONFLICT / 1 UPSTREAM / 1 CANDIDATE-FIX (hypercharge: D7 deviation <= 0.20). The g_s ladder is confirmed as a full-board conflict. No requirement has an identifiable simple form (lens weak everywhere). Locks: PREREG_C436_NODEDIALS (+DEV D1-D2), PREREG_C437_FOLDLOOP (+DEV D1-D5).

## C438 (3 Dec 2026): conflict fold (`wheel.py foldconflict`)
Every C437 conflict compiled as {target + broken lights} and folded at 3 fix points with lens/fit/perturb/full-board checks; data inputs refused, geometry inputs flagged as construction changes.
Result: PARTIAL 3 (volume hold; proton + gauge g_s branch), PROVEN-CONFLICT 2 (dark-energy scalars vs U51 growth). The g_s ladder closes only with a geometry change (smaller |chi|, U45) plus more tadpole room (U82). Locks: PREREG_C438_CONFLICTFOLD (+DEV D1-D2).

## C439-C442 (3 Dec 2026): requirement state, pair press, EFT scales, simplifold (`wheel.py foldall full`)
C439 single-move presses to null: 38 -> 32 (5 moves). C440 pair presses alternated with single presses: 38 -> 29 (9 moves, 6 sectors), irreducible residue 29 lights in 20 units.
C441 EFT stage with process scales for U82-U87: all NOT-EFT. C442 simplification: 29 residue lights -> 13 ingredients + 9 hubs (about 10 with the dark-energy family).
All moves are requirements (what the theory must deliver), never derivations; the lead board is unchanged. Four literature agents are deriving the leading terms for flavour, dark sector, dark-energy field and the g_s ladder.
