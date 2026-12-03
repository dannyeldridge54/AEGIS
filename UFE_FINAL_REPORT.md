# UFE engine - final report (2026-12-03 10:39)

Finalized after 1 autonomous iterations; engine teeth all PASS.

Vacuum chosen by the board: N = 100.0, g_s = 0.10649071257958663, W0 = 3.7894692544082362, board {'IN': 107, 'EDGE': 14, 'OUT': 27}

## Status of every plan item

| item | status | note |
|---|---|---|
| E1 | PASS | twisted Riemann bilinear relation = residue pairing on 9 blocks (Fermat const -2 pi i, chain -(2 pi)^2); IBP closes; old phase rule rejected |
| 0.1 | PASS | chain period constants from E1 (bilinear teeth on the lead blocks) |
| E2 | PASS | symmetric sector (rank 10, 4 invariant moduli): Griffiths transversality, Hodge star, positive Hodge norm, Fincke-Pohst vs brute force, C394 |
| 0.2 | PASS | W0 != 0 SUSY flux vacuum (D_tau W = D_t W = 0, symmetric sector => all invariant-breaking F-terms vanish by symmetry) inside g_s 0.10-0.15,  |
| 0.2b | EDGE | 36 = 4 invariant + 32 non-invariant polynomial moduli; cubic forbidden by the selection rules; the quartic is non-zero (/Q/max/scale 2.1, st |
| E3 | PASS | lead quiver_onehost spun with the solved vacuum |
| 0.3 | PASS | W_I = hex - 3 quartic + 2 cubic, unique, equals hep-th/0205144 sec 4.1; all multiplicities 1 -> no replicated families in this phase (wall u |
| 0.4 | PASS | pairing of each flux with all 88 invariant functionals integral (Dirac quantisation on the LG lattice); the 6^4 glue to the full H3 still as |
| 0.5 | PASS | LVS mass pattern with the solved W0, g_s (Vol from the board) |
| 0.6 | ESTIMATE | Ashok-Douglas (2 pi L)^b3 / b3! with L = room 136, b3 = 100 (h21 49); geometric factor O(1) assumed; throat uplift C376 |
| G13/G26 | IN | G13:IN; G26:IN |
| 1.6 | IN | G07:IN; G08:IN; G44:IN |
| 1.1 | OUT | G31:OUT |
| 1.2 | OUT | G33:OUT |
| 1.3 | OUT | G21:OUT; G32:OUT; G48:OUT |
| 1.4 | OUT | G49:OUT |
| 1.5 | OUT | G09:OUT; G10:OUT |
| 2.1 | IN | G42:IN; G06:IN |
| 2.2 | IN | G43:IN |
| 2.3 | IN | G20:IN |
| 2.4 | OUT | G12:OUT; G24:OUT |
| 3.1 | OUT | G27:OUT |
| 3.2 | IN | G11:IN |
| 3.3 | OUT | G22:OUT |
| 3.4 | OUT | G38:IN; G39:OUT; G61:OUT |
| 4.1 | OUT | G30:EDGE; G62:OUT |
| 4.2 | PASS | gravity lenses on the solved moduli masses |
| 4.3 | EDGE | G15:EDGE; G59:EDGE |
| 0.7 | IN | FW from board lights; K-theory probe parity on the explicit O7/D7 configuration: no tool (needs the D7 class list on a723 and an Sp(1) probe |
| 0.8 | PASS | Higgs candidates from the dP3 quiver: 3 arrows into the SM node (a03, a13, a23) -> odd -> parity 1 derived, board uses 1.0; B∩C theta parity |
| 5 | OUT | G06:IN; G16:OUT; G17:IN; G18:IN; G19:DATA; G23:OUT; G28:OUT; G40:IN; G41:OUT; G57:EDGE; G58:OUT |
| B1 | FAIL | 576 tilings x draws: m1 = 0 always (max m1/m3 6.6e-12), m2/m3 >= 0.17 (median 0.81) vs targets 3.6e-3 / 1.9e-2; no holomorphic term of any o |
| B2 | ESTIMATE | E3 lift of the massless family: exp(-2 pi tau_s) = 9.1e-06 vs m_u/m_t 1.3e-5 (within x10); Kahler route: wavefunction ratio per node eps = 0 |
| C1 | FAIL | blow-up inflation at the solved Vol 6.74e+04: A_s/A_s,obs 326-517, n_s 0.9604-0.9648 (-2.7 sigma vs 0.9728), r ~ 7.3e-11; COBE would need Vo |
| C1s | PASS | SERAPIS at Vol 6.74e+04: n_s 0.9726 (-0.1 sigma), r 4.60e-04, running -0.0010 (+0.5 sigma); n_s within 2 sigma for Vol 4.5e+04-1.3e+05 |
| C2 | PASS | lightest modulus 1.2e+10 GeV decays at T ~ 1.3e+05 GeV (> 5 MeV: no cosmological moduli problem); m_3/2 8.9e+12 GeV (> 30 TeV: no gravitino  |
| A7 | EDGE | 1/Vol^(2/3) 6.0e-04, g_s 0.106, exp(-2 pi tau_s) 9.1e-06 all small; tau_s = 1.85 < 3: alpha' and loop corrections on the small cycle are not |
| DE | DATA | lightest solved modulus 1.2e+10 GeV >> H0: no thawing modulus -> w = -1 (cosmological constant; an axion quintessence would need an extra 4- |
| L1 | LENS | search funnel [1259, 611, 1195, 220, 1]: survival ratios 0.485, 1.96, 0.184, 0.00455; CV 1.26, p = 0.96 vs random cascades -> not a constant |
| L3 | LENS | +/- residue engines with the CRT gatherer: 2000/2000 products exact; layer fusion (10^2k - 1) = (10^k - 1)(10^k + 1) for k = 1..16: True (kn |
| L4 | LENS | E(rho, s) = (sqrt3/2)^s 6 zeta(s) L(s, chi_-3): rel. error 0e+00, 2e-41, 2e-41 at s = 3/2, 2, 5/2 (E(rho, 3/2) = 8.89274510040); 11 zeros of |
| B6 | EDGE | at M_s = 1.5e+15 GeV (soft scale 8.9e+12): 1/alpha_(1,2,3) = 37.1, 41.5, 39.1; 1/alpha_2 - 1/alpha_3 = 2.41 (alpha_2 = alpha_3 at 6.7e+16 Ge |
| B7 | FAIL | dimension-6 at M_X = 1.5e+15 GeV: tau_p ~ 2.3e+32 yr vs Super-K 2.4e34 yr; dimension-5 suppressed by m_soft ~ m_3/2 (reported, not scored).  |
| C4 | EDGE | volume-modulus decay: axions : Higgses = 1 : 6 -> Delta N_eff = 0.48 (bound ~0.3); needs Giudice-Masiero z >= 1.26 with 3 Higgs pairs |
| A1 | ESTIMATE | odd orders forbidden by the characters; at the quartic triple-root direction u the gradients of Q4 and Q6 vanish (4e-12, 1e-10 at order 18;  |
| A6 | PASS | LVS AdS minimum (Vol 9.12e+04, tau_s 1.90) uplifted by an anti-D3 term: Minkowski at 1.16 x the AdS depth with Vol 1.2e+05, Hessian eigenval |
| A2 | EDGE | h21 = 49: 43 polynomial moduli (36 sigma-even, all in the period series) + 6 non-polynomial (twisted-sector) moduli; their O7 parity and mas |
| A3 | EDGE | flux pairings integral on the 88 untwisted cycles; gcd 1 / 1 (not divisible by 6): integrality on the full rank-100 H3 depends on the glue v |
| A5 | EDGE | D3 tadpole budget EDGE, Freed-Witten IN/None, D7 tadpole IN; K-theory: no Sp(1) D7 probes exist (no spin invariant divisor), the D3-probe te |
| L5 | OPEN | LENS stepped growth (H-D2590): needs a structure-count-per-epoch table (data download - waits for Danny) |
| L6 | OPEN | LENS element vortex (H-D2591): needs an r-process abundance table (data download - waits for Danny) |
| B3 | FAIL | D3 fields alone: net chirality 0:+3, 1:+3, 2:+3, 3:-6, 4:-6, 5:+3; SU(3) anomaly needs 3 coloured 3-7 states; Witten SU(2): 9 quark + 3 Higg |
| LI7 | PASS | standard BBN with Delta N_eff 0.48: Li7/H = 5.29e-10 vs Spite plateau 1.6e-10 (+5.3 sigma) and diffusion-corrected 3.47e-10 (+1.6 sigma); no |
| B4 | ESTIMATE | E3 Majorana mass on the small cycle M_R = M_s e^(-2 pi tau_s) = 1.4e+10 GeV; m_nu3 = 0.05 eV needs y_nu3 = 0.005 (natural); m_nu1 <= 7.3e-7  |
| C3 | OPEN | Affleck-Dine along L H_u needs y_nu1 > 0.26 with m_nu1 <= 7.3e-7 eV; the E3 seesaw allows y_nu1 <= 1.8e-05 -> INCOMPATIBLE (the AD route via |
| B8 | FAIL | hidden condensate 2.3e+15 GeV, glueball 1.5e+16 GeV vs M_s 1.5e+15 GeV -> above the string scale; valid for Vol >= 6.0e+10 (g_s ~ 0.050 at t |
| B5 | ESTIMATE | QCD axion candidates: bulk f_a 4.1e+14 GeV, PQ quality ok, relic needs theta ~ 2.8e-02; local f_a 4.3e+14 GeV, PQ quality SPOILED, relic nee |
| D1 | OPEN | r = v_D/v: both dP3 points share the soft scale, so r is set by the dark-side electroweak tuning (as unsolved as v itself); board dark light |
| D2 | FAIL | Planck LCDM vs DESY6 2.43 sigma, KiDSLegacy 0.77 sigma; DES Y6 needs a 5.2 % suppression of S8; the dark-wall model (toy S8 formula, U48) re |
| D3 | FAIL | small scales (dark atoms: cores, clusters, plasma): cores OUT, cluster IN, plasma OUT; controlled by the dark-atom dials, none derived yet |
| D4 | FAIL | hidden condensate 2.3e+15 GeV vs M_s 1.5e+15 GeV (B8): above the string scale |
| D5 | DATA | with the derived w = -1 (static thread) the rolling-field lights (U58:drift OUT, U59:coupled OUT, U62:desi_dark_energy OUT, U63:scalar_axion |
| A4 | ESTIMATE | the 0.2 search is local (series radius around the symmetric point): its counts cannot calibrate the Ashok-Douglas density over the whole mod |
| A5b | EDGE | fixed points of y3 -> -y3 off the O7: 1 isolated candidate(s) ['y3'] at a Z_12 (ambient orbifold point); whether it is an O3 plane after the |
| H1 | PASS | 12 Gaussian-pull lights at the solved vacuum: chi^2 = 13.8 for 12 dof (p = 0.31); largest /z/: u4:line190 +2.3, u19:line717 +1.6, u4:line188 |
| V1 | EDGE | probe at W0 3.79: COBE (A_s within x3) needs g_s ~ 0.086 (Vol ~ 1.2e+06); board IN there 101 vs 107 at the solved vacuum; flips: U39:r_predi |
| A5c | EDGE | Z12 point resolved (C^3/Z12 weights (7, 2, 3), 7 junior points, 1 fine triangulation(s) found): the involution leaves [7] isolated fixed poi |
| C3b | PASS | SERAPIS reheating T_rh 6.4e+08 GeV vs M1 = 1.4e+10 GeV: thermal leptogenesis closed (T_rh < M1); inflaton (5.0e+12 GeV) -> N N open: eta_B < |
| B8b | ESTIMATE | a hidden SU(N) condensate on its own rigid 4-cycle has its glueball below M_s once tau_h >= 8.8 (N=2), 13.3 (N=3), 17.7 (N=4), 22.1 (N=5) -  |
| D2b | ESTIMATE | a non-clustering (dark-acoustic) dark-matter fraction f lowers S8 by ~4 f: DESY6 needs f ~ 1.3 %, KiDSLegacy needs f ~ 0.5 % - a few-percent |
| D1b | FAIL | dark wall from r = v_D/v (mirror at the second dP3 point), r 1-1000 x xi_D 0.05-0.4: no point fixes ['U48:extra_radiation', 'U57:cluster', ' |
| B3b | EDGE | RR tadpoles fix the 3-7 spectrum: 6 doublets, 3 coloured, 15 singlets; total SU(2) doublets 18 (even: Witten anomaly cancels); renormalisabl |
| A2b | EDGE | Vafa count (control passed: h21 49, h11 13, chi -72, 43 untwisted / 36 sigma-even reproduced): 6 twisted moduli from sectors [10, 15, 20], 6 |
| H1b | PASS | 29 pulls (gl lights + unit outputs): chi^2 = 30.8 for 29 dof (p = 0.38); largest /z/: U43:pull_neutron_lifetime_beam -2.6, gl:u4:line190 +2. |
| T1 | PASS | 220 window vacua: 43 fit the D3 tadpole (N <= 112 = 136 - 48 D7-wall budget), 16 fit SERAPIS n_s, 4 fit both |
| T1b | PASS | one D7 wall (room 112, 113.75 with the 7 O3s): 4 window vacua fit both the tadpole and SERAPIS n_s; best: N 100, W0 3.79, g_s 0.1065, n_s pu |
| D6 | PASS | partial dark copies (a confining node + a dark U(1), ranks 0-3) down the ladder: cheapest D7 charge dP0 6 (ranks [1, 1, 2]), dP1 0 (ranks [1 |
| A2c | EDGE | twisted x twisted -> untwisted products (Krawitz eq. 2.7 / Intriligator-Vafa): all degree 2, gamma checks passed; control reproduces the eng |
| B2c | FAIL | controls PASS (C^3/Z3 dimer; Ibanez-Uranga 4.1 det -> cubic, 6 monomials, charge L+3 R-3; Z3 orientifold involutions 3; harness lift slope 1 |
| CM | OPEN | CubeMind task file not found (UFE_DEEP_RESEARCH_TASK.md) |
| Q | PASS | 148 lights over 20 vacua: 93 solid IN, 25 solid OUT (no vacuum fixes them), 30 depend on the vacuum; chosen IN 107 vs ensemble 102.9 +- 4.8  |

## Next path (needs new physics, a new tool, or new data)

- 0.2b: no top-ranked vacuum with all 36 moduli massive at quadratic order - next tool: higher-order (cubic/quartic) stabilisation test (Krull codimension, 2406.03435)
- 0.6 [ESTIMATE] Lambda (vacuum count): Ashok-Douglas (2 pi L)^b3 / b3! with L = room 136, b3 = 100 (h21 49); geometric factor O(1) assumed; throat uplift C376
- 1.1 [OUT] goalposts G31: G31:OUT
- 1.2 [OUT] goalposts G33: G33:OUT
- 1.3 [OUT] goalposts G21,G32,G48: G21:OUT; G32:OUT; G48:OUT
- 1.4 [OUT] goalposts G49: G49:OUT
- 1.5 [OUT] goalposts G09,G10: G09:OUT; G10:OUT
- 2.4 [OUT] goalposts G12,G24: G12:OUT; G24:OUT
- 3.1 [OUT] goalposts G27: G27:OUT
- 3.3 [OUT] goalposts G22: G22:OUT
- 3.4 [OUT] goalposts G38,G39,G61: G38:IN; G39:OUT; G61:OUT
- 4.1 [OUT] goalposts G30,G62: G30:EDGE; G62:OUT
- 4.3 [EDGE] birefringence: G15:EDGE; G59:EDGE
- 5 [OUT] data monitors: G06:IN; G16:OUT; G17:IN; G18:IN; G19:DATA; G23:OUT; G28:OUT; G40:IN; G41:OUT; G57:EDGE; G58:OUT
- B1 [FAIL] flavour: perturbative route at dP3 (G48): 576 tilings x draws: m1 = 0 always (max m1/m3 6.6e-12), m2/m3 >= 0.17 (median 0.81) vs targets 3.6e-3 / 1.9e-2; no holomorphic term of any order adds a quark ma
- B2 [ESTIMATE] flavour: E3 / Kahler routes (ESTIMATE): E3 lift of the massless family: exp(-2 pi tau_s) = 9.1e-06 vs m_u/m_t 1.3e-5 (within x10); Kahler route: wavefunction ratio per node eps = 0.0045 (up) / 0.025 (
- C1 [FAIL] reference model: blow-up inflation (not the lead inflaton): blow-up inflation at the solved Vol 6.74e+04: A_s/A_s,obs 326-517, n_s 0.9604-0.9648 (-2.7 sigma vs 0.9728), r ~ 7.3e-11; COBE would need Vol ~ 1.9e+06 -> this 
- A7 [EDGE] control of the expansion: 1/Vol^(2/3) 6.0e-04, g_s 0.106, exp(-2 pi tau_s) 9.1e-06 all small; tau_s = 1.85 < 3: alpha' and loop corrections on the small cycle are not parametrically smal
- B6 [EDGE] gauge couplings at M_s (unification): at M_s = 1.5e+15 GeV (soft scale 8.9e+12): 1/alpha_(1,2,3) = 37.1, 41.5, 39.1; 1/alpha_2 - 1/alpha_3 = 2.41 (alpha_2 = alpha_3 at 6.7e+16 GeV); hypercharge norm
- B7 [FAIL] proton decay: dimension-6 at M_X = 1.5e+15 GeV: tau_p ~ 2.3e+32 yr vs Super-K 2.4e34 yr; dimension-5 suppressed by m_soft ~ m_3/2 (reported, not scored). Caveat (not scored):
- C4 [EDGE] dark radiation (moduli axions): volume-modulus decay: axions : Higgses = 1 : 6 -> Delta N_eff = 0.48 (bound ~0.3); needs Giudice-Masiero z >= 1.26 with 3 Higgs pairs
- A1 [ESTIMATE] 0.2b flat direction to sixth order: odd orders forbidden by the characters; at the quartic triple-root direction u the gradients of Q4 and Q6 vanish (4e-12, 1e-10 at order 18; 8e-11 at 24): u is F
- A2 [EDGE] twisted (non-polynomial) moduli: h21 = 49: 43 polynomial moduli (36 sigma-even, all in the period series) + 6 non-polynomial (twisted-sector) moduli; their O7 parity and masses need the twisted
- A3 [EDGE] flux integrality on the full H3 (glue): flux pairings integral on the 88 untwisted cycles; gcd 1 / 1 (not divisible by 6): integrality on the full rank-100 H3 depends on the glue vectors, which need t
- A5 [EDGE] tadpoles, Freed-Witten, K-theory: D3 tadpole budget EDGE, Freed-Witten IN/None, D7 tadpole IN; K-theory: no Sp(1) D7 probes exist (no spin invariant divisor), the D3-probe test needs the O3-plan
- L5 [OPEN] LENS stepped growth (data): LENS stepped growth (H-D2590): needs a structure-count-per-epoch table (data download - waits for Danny)
- L6 [OPEN] LENS element vortex (data): LENS element vortex (H-D2591): needs an r-process abundance table (data download - waits for Danny)
- B3 [FAIL] leptons from D7 states: D3 fields alone: net chirality 0:+3, 1:+3, 2:+3, 3:-6, 4:-6, 5:+3; SU(3) anomaly needs 3 coloured 3-7 states; Witten SU(2): 9 quark + 3 Higgs doublets = 12 -> l
- B4 [ESTIMATE] neutrino masses (E3 seesaw): E3 Majorana mass on the small cycle M_R = M_s e^(-2 pi tau_s) = 1.4e+10 GeV; m_nu3 = 0.05 eV needs y_nu3 = 0.005 (natural); m_nu1 <= 7.3e-7 eV caps y_nu1 at 1.8
- C3 [OPEN] matter asymmetry (Affleck-Dine): Affleck-Dine along L H_u needs y_nu1 > 0.26 with m_nu1 <= 7.3e-7 eV; the E3 seesaw allows y_nu1 <= 1.8e-05 -> INCOMPATIBLE (the AD route via L H_u fails with th
- B8 [FAIL] hidden-sector EFT validity: hidden condensate 2.3e+15 GeV, glueball 1.5e+16 GeV vs M_s 1.5e+15 GeV -> above the string scale; valid for Vol >= 6.0e+10 (g_s ~ 0.050 at the same W0). The blo
- B5 [ESTIMATE] strong CP (QCD axion): QCD axion candidates: bulk f_a 4.1e+14 GeV, PQ quality ok, relic needs theta ~ 2.8e-02; local f_a 4.3e+14 GeV, PQ quality SPOILED, relic needs theta ~ 2.8e-02 (
- D1 [OPEN] dark wall r = v_D/v: r = v_D/v: both dP3 points share the soft scale, so r is set by the dark-side electroweak tuning (as unsolved as v itself); board dark lights: 10 IN / 0 EDGE / 
- D2 [FAIL] S8 (lensing): Planck LCDM vs DESY6 2.43 sigma, KiDSLegacy 0.77 sigma; DES Y6 needs a 5.2 % suppression of S8; the dark-wall model (toy S8 formula, U48) reads OUT - a dark-aco
- D3 [FAIL] small scales (dark atoms): small scales (dark atoms: cores, clusters, plasma): cores OUT, cluster IN, plasma OUT; controlled by the dark-atom dials, none derived yet
- D4 [FAIL] hidden condensate scale: hidden condensate 2.3e+15 GeV vs M_s 1.5e+15 GeV (B8): above the string scale
- A4 [ESTIMATE] Lambda (vacuum count): the 0.2 search is local (series radius around the symmetric point): its counts cannot calibrate the Ashok-Douglas density over the whole moduli space; Lambda st
- A5b [EDGE] O3-plane candidates: fixed points of y3 -> -y3 off the O7: 1 isolated candidate(s) ['y3'] at a Z_12 (ambient orbifold point); whether it is an O3 plane after the resolution (h11 lar
- V1 [EDGE] volume tension probe (g_s 0.07-0.11): probe at W0 3.79: COBE (A_s within x3) needs g_s ~ 0.086 (Vol ~ 1.2e+06); board IN there 101 vs 107 at the solved vacuum; flips: U39:r_prediction IN->EDGE, U65:
- A5c [EDGE] O3 planes after resolving the Z12 point: Z12 point resolved (C^3/Z12 weights (7, 2, 3), 7 junior points, 1 fine triangulation(s) found): the involution leaves [7] isolated fixed points -> [7] O3-planes
- B8b [ESTIMATE] hidden condensate on its own cycle: a hidden SU(N) condensate on its own rigid 4-cycle has its glueball below M_s once tau_h >= 8.8 (N=2), 13.3 (N=3), 17.7 (N=4), 22.1 (N=5) - the B8 FAIL holds on
- D2b [ESTIMATE] interacting DM fraction for S8: a non-clustering (dark-acoustic) dark-matter fraction f lowers S8 by ~4 f: DESY6 needs f ~ 1.3 %, KiDSLegacy needs f ~ 0.5 % - a few-percent atomic dark-matter 
- D1b [FAIL] dark wall from r = v_D/v: dark wall from r = v_D/v (mirror at the second dP3 point), r 1-1000 x xi_D 0.05-0.4: no point fixes ['U48:extra_radiation', 'U57:cluster', 'U57:cores'] (structu
- B3b [EDGE] 3-7 spectrum from RR tadpoles: RR tadpoles fix the 3-7 spectrum: 6 doublets, 3 coloured, 15 singlets; total SU(2) doublets 18 (even: Witten anomaly cancels); renormalisable couplings with D7 
- A2b [EDGE] Vafa count of all moduli + O7 parity: Vafa count (control passed: h21 49, h11 13, chi -72, 43 untwisted / 36 sigma-even reproduced): 6 twisted moduli from sectors [10, 15, 20], 6 of them sigma-even 
- A2c [EDGE] twisted-sector moduli masses: twisted x twisted -> untwisted products (Krawitz eq. 2.7 / Intriligator-Vafa): all degree 2, gamma checks passed; control reproduces the engine D_aD_bW (rel 0.0
- B2c [FAIL] E3 instanton zero modes at the dP3 point: controls PASS (C^3/Z3 dimer; Ibanez-Uranga 4.1 det -> cubic, 6 monomials, charge L+3 R-3; Z3 orientifold involutions 3; harness lift slope 1.00). Orientifold: n
- CM [OPEN] CubeMind research inbox: CubeMind task file not found (UFE_DEEP_RESEARCH_TASK.md)
- CubeMind researching: D2, B3, A2, A5b, B8, H1, B2 (UFE_DEEP_RESEARCH_TASK.md; proposals land in node1_data/workbench)

## Compass: which master dial would flip each OUT light (derivation targets, NOT refits)

- U22:hidden_EFT: no single dial flips it (structural gap)
- U36:asymmetry_tuning: no single dial flips it (structural gap)
- U36:matter_asymmetry: no single dial flips it (structural gap)
- U39:lvs_barrier: no single dial flips it (structural gap)
- U40:nu_osc_scale: no single dial flips it (structural gap)
- U42:PMNS: fermion_model x1.25 -> EDGE
- U42:down_masses: fermion_model x1.25 -> EDGE
- U42:lepton_masses: fermion_model x1.25 -> EDGE
- U42:nu_split: fermion_model x0.8 -> IN, fermion_model x1.25 -> EDGE
- U42:up_masses: fermion_model x1.25 -> EDGE
- U44:BBN_elements_Li7H: no single dial flips it (structural gap)
- U48:extra_radiation: no single dial flips it (structural gap)
- U48:lensing_S8_DES: no single dial flips it (structural gap)
- U53:hypercharge_D7: no single dial flips it (structural gap)
- U53:sin2w: no single dial flips it (structural gap)
- U56:alpha_MZ: no single dial flips it (structural gap)
- U57:cores: p x1.25 -> EDGE
- U57:plasma: no single dial flips it (structural gap)
- U58:drift: no single dial flips it (structural gap)
- U59:coupled: no single dial flips it (structural gap)
- U60:moduli_axionDR: no single dial flips it (structural gap)
- U60:moduli_split: no single dial flips it (structural gap)
- U61:IGMF: no single dial flips it (structural gap)
- U62:desi_dark_energy: no single dial flips it (structural gap)
- U63:scalar_axion: no single dial flips it (structural gap)
- U63:scalar_dark_energy: no single dial flips it (structural gap)
- U65:blowup_cobe: no single dial flips it (structural gap)

## Iterations

- 1 (10:39:56): {'PASS': 21, 'EDGE': 14, 'ESTIMATE': 8, 'IN': 7, 'OUT': 11, 'FAIL': 10, 'DATA': 2, 'LENS': 3, 'OPEN': 5}; actions []
