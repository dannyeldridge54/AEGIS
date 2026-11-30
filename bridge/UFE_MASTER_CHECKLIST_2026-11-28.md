# UFE master checklist — everything the equation has to be measured against (28 Nov 2026)

**Before any work on this list: read `bridge/EFFECTIVENESS_CHECKLIST.md` (10 lines).**

**Why this exists (Danny, 11:06):** one single list, nothing left out, whether or not we have dealt with it yet, so we stop coming back with "oops".

**How it was built.** Merged from: the observation ledger (70 rows), the test battery (about 100 tests), the gap table rows 1-100 (D2289, D2291, D2293, D2295, D2296, D2299), UFE v4 inputs I1-I8, the twin-ladder filters and bridges, the 12 forward locks (D2268, D2268b), the engine checks (K1-K10, G1-G6), Danny's layered-scalar package (13 gap-register items + 7 + 12 audit items), and a final pass adding standard tests that were in none of those lists (marked NEW).

**Honest limits.** Values tagged *file* come from our notes or locked data. Values tagged *mem* are standard numbers written from memory and MUST be re-checked against PDG / the experiment before any scoring. 74 of the 85 project documents have not been re-read line by line; anything they hold that is not in the sources above is still missing. Section Z is the standing reminder of that.

**Status codes.** HAVE = we give a number and it agrees · LIMIT-OK = one-sided bound, not violated (not evidence) · FIT = agrees because a dial was set to it · INPUT = put in by hand · MISS = disagrees · NONE = no account · COND = works only if a named thing holds · UNTESTED = we could compute it and have not · X = parked outside the bridge (named, not computed) · SM = same as the Standard Model / standard cosmology, nothing new claimed.

---

## A. Mathematical foundation (must be exact)

| ID | Item | Target | Standing |
|---|---|---|---|
| A1 | rho and i are the only fixed points of the modular group; E_{3/2} critical at both | theorem; gradient < 1e-6 | HAVE (G1: 1e-9) |
| A2 | Shape at the points: rho round bowl 0.375/0.375, i saddle -0.2196/+0.9696 | *file* D2261 | HAVE (G2) |
| A3 | Laplace identity y²ΔE = ¾E | exact | HAVE (G3: 1e-8) |
| A4 | Modular invariance E(τ) = E(-1/τ) = E(τ+1) | exact | HAVE (K7) |
| A5 | Instanton tower converges (ratio per step) | < 0.1 | HAVE (0.002-0.007) |
| A6 | Potential zero at rho and i; plateau coefficient 16ζ(2)/(3ζ(3)) = 7.2983 | exact | HAVE (G4) |
| A7 | Curvature at the vacua: isotropic at rho; ratio 19.5 at i | *file* D2271 | HAVE (G5) |
| A8 | One convention for masses (three in the notes: ×1, ×2, ×4.5) | one sheet | DONE (D2391): lattice ruler ×1 (0.125 at ρ), physical canonical ×2 (0.25 = D1641's exact 1/4), bare slope-squared ×4.5; use the physical one |
| A9 | Number-field fact: integer maps cannot send i to rho | theorem | HAVE (K3) |
| A10 | Theta-lattice / Epstein energies, ring removal N = 2, 3, 4 | *file* D2287-88 | HAVE |
| A11 | u-circle lobes (3 at rho, 2 at i) | *file* D2263 | HAVE |
| A12 | Functional equation s ↔ 1-s pairing (helix rungs) | *file* D1559 | HAVE |
| A13 | Basin map: where paths fork, boundary structure, fractions (69% → i) | computed map | COMPUTED (D1605/D1606, 19 Nov): 68.95% of 2,000 starts end at i, 31.05% at ρ; boundary x = 0.356 on y = 3 (D2376) |
| A14 | Other s values / other automorphic functions as alternatives | survey | partly (lens ladder D1554) |

## B. The one assumed step and the action

| ID | Item | Target | Standing |
|---|---|---|---|
| B1 | Why V = V∞·|∇ ln Λ|² (species-gradient principle) | derivation | NONE (assumed; row 76) |
| B2 | Plateau prefactor flat along the inflaton (|q| ≲ 0.03) | *file* D1541 | NONE |
| B3 | One complete 4D action (K, W, gauge kinetic functions) from one fold | written and checked | NONE (v4 form is assembled, not derived) |
| B4 | Which field is τ (axio-dilaton vs torus shape vs Kähler) | settled | COND (two branches, D2306) |
| B5 | Plateau height V∞ (sets A_s) | derived | INPUT (I1) |
| B6 | Tilt C: needs χ > 0 and volume 1e4-3e5; fitted to which data set | derived; one setting | FIT (two settings in use: 8.0e-7, 1.25e-6) |
| B7 | Dimension D at horizon exit (10 vs 6) | read from r | COND |
| B8 | One-loop signs (D = 8 proven; 6/5/4 conditional) | Narain computation | partly |
| B9 | Rows 62 + 76 as one requirement: W large and flat on the plateau, zero at rho | a function that does it | NONE (D2306a) |

## C. String/geometry consistency of the fold

| ID | Item | Target | Standing |
|---|---|---|---|
| C1 | Explicit compactification with exactly the SM spectrum | built | CONDITIONAL (D2453): a published four-stack MSSM on our own orbifold, Z6′ = Z6-II (arXiv:0705.0646), tadpoles cancelled; v4 must be one of that class |
| C2 | RR tadpoles (D3, D7), NSNS tadpoles | cancel | MISS → COND (cost 46 vs budget 4-6; B2 route); NSNS part = the visible D-term (hep-th/0107138 eq. 3.7, D2485): zero at rho if the SU(2) sits on a varrho = 3/4 cycle of the tilted T3 (our roll line x = 1/2 is the tilt, D2483); during the roll a fixed fraction 2Ak²/14.6 of the plateau slope — safe for k = 1/√3 (D2487 SAFE) and 2/√3 at v4's scale (D2489); on the U-inflaton branch (D2490): ratio-form E₂ plateau (HELIX, 1/y²) — same safety as above; gradient-form E₂ (1/y³) — the D-term makes a far-off hilltop and needs M_s < 6.55e15 GeV (D2493, marginal at v4's 6.6–7.0e15) |
| C3 | K-theory constraints; Freed-Witten anomalies | satisfied | (v6, D2526: K-theory parity PASS for the magnetised-D7 brane set)  CONDITIONAL (D2453): trivially satisfied in the Z6′ SM-like class (arXiv:0806.3039); v4 must be one of it |
| C4 | Anomalies: cubic, mixed, gravitational, Witten; Green-Schwarz | cancel | CONDITIONAL (D2453): RR tadpoles + generalised Green-Schwarz with no FI term in the Z6′ class (arXiv:0806.3039) |
| C5 | Massless hypercharge U(1)_Y | yes | COND — exists in a published weak-coupling Standard-Model geometry (arXiv:1708.09452, D2349); not shown for ours |
| C6 | Hypercharge normalisation k_Y (5/3?) and the fractional step | fixed | CONDITIONAL (D2387): in the published weak-coupling geometry Q_Y = (3Q_V + Q_W)/6, so the unified normalisation needs the V cycle to be 3× the colour cycle (derivation ours, by hand) |
| C7 | Three families: mechanism and why three | derived | INPUT-like (flux 9 / M = 4) |
| C8 | Vector-like exotics removed; fractional-charge relics absent | none light | MISS (B3 scan: 0 hits) |
| C9 | All moduli stabilised (S, every T, every U, blow-ups, open-string moduli) | all massive | partly |
| C10 | Volume held during inflation (H/m₃/₂ = 2.2e7) | m_stab ≥ H | CONDITIONAL (D2443, D2448, D2454): copy during the roll + racetrack switched on by the rolling shape; passes both locked rules for aκ = π…4 (π PASS+SAFE, π/2 fails n_s); a fractional hidden SO/Sp(6) on Z6′ gives aκ = π|X1|/4, so needs |X1| ≥ 3; U normalisation open (D2456–D2460a); TENSION on Z6′ (D2467): with the visible SU(3) also on the rolling shape, the hidden/visible coupling ratio must be ~1/25 |
| C11 | W₀ origin | derived | STALE row (5.6e-9 was the low-scale era); v6 needs |W₀| ≈ 0.1–37 across the window, order one — D2627 |
| C12 | Uplift to non-negative vacuum energy | controlled | REQUIREMENT with a number (D2390): 3 m₃/₂² = (1.05e12 GeV)⁴, 2e-15 of the inflation energy; source unspecified; must leave the visible cycle's F-term untouched or the gaugino masses move |
| C13 | Control: g_s = 1.155 > 1 at rho; α′ expansion; backreaction | controlled description | MISS (K6); branch note (D2490): g_s = 1.155 is the S-rolling branch; on the U-inflaton branch g_s is set by the flux-fixed S (not computed); F-theory route (D2497): O(1) coupling generic and geometric (arXiv:1603.01639), host candidate D2327 — CONDITIONAL route on the S branch |
| C14 | S-fold / F-theory description at rho | exists for our fold | NONE; candidate host: non-Higgsable SU(3)(τ=ρ)×SU(2)(τ=i) F-theory geometry (arXiv:1409.8295, D2327, D2497) — no inflation sector |
| C15 | Supersymmetry breaking: source, scale, mediation (pure anomaly vs mirage) | derived | COND (KL racetrack B/A = 0.057); vacuum candidate (D2483): SUSY wall, densest packing (D2474) and our F vacuum coincide at rho for varrho = 3/4 SU(2) cycles — needs the ABb Standard Model scan |
| C16 | Soft terms flavour- and CP-safe | bounds met | CONDITIONAL: squark mixing × phase ≲ 0.15–0.25 needed (D2384, D2388) |
| C17 | μ-term and Bμ | derived | COND (instanton-natural) |
| C18 | Gauge thresholds (one number: B̃ = -3.54 ⇔ Δ₃ = +0.044) | derived | NONE |
| C19 | Dark sector consistency (SU(12) confines; needs separate U(1)) | consistent | FAIL as written (D2453): hidden rank ≤ 3 on Z6-II with a three-generation visible sector — v4's dark SU(12) cannot exist there; dark sector to be re-homed |
| C20 | Dark-glueball safety of every hidden factor | safe | HAVE (listed stacks) |
| C21 | Tachyon-free spectrum; no runaway directions | none | racetrack version: **FAIL during inflation** (D2370); same-function version (postulate, D2394): no runaway at any strength — PASS under lock; end state OK |
| C22 | Perturbation theory / EFT power counting; cutoff below species scale | stated | partly (D2297) |
| C23 | Uniqueness / typicality among allowed discrete choices | fraction computed | NONE |
| C24 | Radiative stability of every fitted number; running to M_Z | done | partly |

## D. Swampland and quantum-gravity checks

| ID | Item | Standing |
|---|---|---|
| D1 | Distance conjecture (field range ~ 4 units in ln y) | flag reported |
| D2 | de Sitter slope / refined dS | flag (violated ×42 in gradient form, like every plateau) |
| D3 | Trans-Planckian censorship (bound on r) | flag (P-TCC: we assume TCC is not a law) |
| D4 | Weak gravity (axions f ≲ M_P; U(1)s) | FLAG: photon-axion f = 0.022 M_P is 5.4× above M_P/S (computed 21 Nov, line 17630; D2386) |
| D5 | No global symmetries; completeness of spectrum; cobordism | UNTESTED |
| D6 | Species bound Λ_sp ≥ √V/M_P | HAVE (×7.7e4) |
| D7 | EFT positivity / dispersive bounds on higher-derivative terms | LIMIT-OK by construction (D2445): the R⁴ coefficient is E(S,3/2), a positive lattice sum everywhere; conditional on the causality sign being positive (from memory) |
| D8 | Emergent-string / tower type consistent with our tower | CONSISTENT: at the source only the fundamental string's tower is light (D2378, D2388) |
| D9 | Festina lente / charged-particle bounds in dS | today LIMIT-OK (needs ≥ 1.6e-12 GeV); during inflation FLAG — would need ≥ 3e15 GeV or no unbroken U(1) with light charges (conjecture; D2385) |
| D10 | Black-hole entropy, information, unitarity | X |

## E. Gauge sector and precision electroweak

| ID | Item | Target | Standing |
|---|---|---|---|
| E1 | Gauge group SU(3)×SU(2)×U(1) | — | INPUT (hosted) |
| E2 | α_s(M_Z) | 0.1180 ± 0.0009 *file* | MISS (0.1142, -4.2σ) |
| E3 | α(0), α(M_Z) | 1/137.036, 1/127.9 *file* | INPUT to running |
| E4 | sin²θ_W(M_Z) | 0.23122 *file* | INPUT to running |
| E5 | Unification scale and coupling | 1.07e16 GeV, α⁻¹ = 28.0 *file* | HAVE (derived chain) |
| E6 | W, Z masses; ρ parameter; oblique S, T, U | PDG | LIMIT-OK, estimate: exotics' T ≈ 3e-6 (D2347) |
| E7 | Z-pole observables, number of light neutrinos = 3 | PDG | SM NEW |
| E8 | Higgs mass | 125.2 GeV *file* | COND (split SUSY, tan β 1-4) |
| E9 | Higgs vev 246 GeV / hierarchy M_P/v | — | INPUT (I5, tuned) |
| E10 | Higgs couplings, self-coupling, width | LHC | LIMIT-OK by decoupling, deviations ~4e-7 (estimate, D2388) |
| E11 | Top mass; vacuum stability | PDG | LIMIT-OK by structure: quartic set positive at the 1.3–2.6e5 GeV boundary (D2088, D2383) |
| E12 | Charge quantisation; neutrality of atoms | exact | INPUT-like |
| E13 | Muon g-2 | now ~SM | SM |
| E14 | Electron g-2 and α determinations | — | SM |
| E15 | W-mass discrepancy (CDF vs others) | — | SM |
| E16 | Atomic parity violation (Cs), Møller, running of sin²θ_W | — | SM |
| E17 | Lepton universality (τ, W, Z, R_K, R_D) | — | SM NEW |
| E18 | Landau poles / perturbativity up to the unification scale | none | PASS one-loop with crossing-set exotics at 2.6e5–1e14 GeV (D2346) |

## F. Fermion masses and mixing

| ID | Item | Target | Standing |
|---|---|---|---|
| F1 | Charged-lepton masses e, μ, τ | PDG | FIT (rungs 0/1/2 + two trust inputs) |
| F2 | Koide Q = 2/3 | exact to 1e-5 | COND (P-F1 equipartition) |
| F3 | Koide phase δ = 2/9 | empirical | INPUT (I2) |
| F4 | Koide for pole vs running masses | — | COMPUTED (D2449): pole Q−2/3 = −2.2e-6; running at M_Z +1.26e-3 (masses from memory) — a pole-mass relation; tension for a high-scale origin (F2) |
| F5 | Six quark masses | PDG / FLAG | FIT (one spurion |u| ≈ 0.0266) |
| F6 | CKM three angles | PDG | FIT |
| F7 | CKM phase / Jarlskog J = 3.1e-5 | *file* | geometric charges: MISS under lock (D1827); spurion: FIT (D2376) |
| F8 | First-row CKM unitarity | ~2-3σ deficit | SM |
| F9 | Geometric home of the quark spurion | found | NONE |
| F10 | Strong CP θ̄ < 1e-10; neutron EDM | < 1.8e-26 e·cm *mem* | COND (θ̄ = 0 from weights) |
| F11 | Electron EDM | < 4.1e-30 e·cm *file* | LIMIT-OK (5e-34 - 4e-33 est.) |
| F12 | Flavour-changing neutral currents: ε_K, ΔM_d,s, B_s→μμ, b→sℓℓ, K→πνν̄ | data | CONDITIONAL (D2384): kaon mixing reaches ~1 PeV for generic flavour violation (arXiv:1308.3653 abstract); at our 0.26 PeV the squark mixing × phase must be ≲ 0.15–0.25 |
| F13 | Charged-lepton flavour violation: μ→eγ, μ→3e, μ-e conversion, τ decays | bounds | LIMIT-OK, estimate: BR(μ→eγ) ≤ 2e-15 vs 1.5e-13 (D2347); other channels not computed |
| F14 | Proton mass, m_n - m_p, proton spin, proton radius | QCD | SM |
| F15 | m_p/m_e = 1836.15 | — | NONE as a derivation |

## G. Neutrinos

| ID | Item | Target | Standing |
|---|---|---|---|
| G1 | sin²θ₁₂ | 0.3092 ± 0.0087 (JUNO) *file* | HAVE at +1.03σ (0.318) |
| G2 | sin²θ₁₃ | ~0.022 *mem* | COND (TM1 input/curve) |
| G3 | sin²θ₂₃ and octant | ~0.45-0.57 *mem* | COND |
| G4 | δ_CP | -85° (T2K+NOvA) *file* | HAVE (-86°; branch chosen post-data) |
| G5 | Δm²₂₁, |Δm²₃₁| | PDG / NuFIT | INPUT |
| G6 | Mass ordering | — | forward lock (normal) |
| G7 | Σm_ν | < 0.064 eV *file* | LIMIT-OK (0.0588; near edge) |
| G8 | m_ββ (0νββ) | < 28-122 meV *file* | LIMIT-OK (1.6-3.8 meV) |
| G9 | m_β (KATRIN) | < 0.45 eV *file* | LIMIT-OK (8.8 meV) |
| G10 | Dirac vs Majorana; Majorana phases | — | COND (seesaw ⇒ Majorana) |
| G11 | Heavy neutrino mass M_N = 1.84e11 GeV; fluxes (4,4,8), θ-step 3 | — | FIT (I4) |
| G12 | Modular S4 for TM1 | derived | NONE (assumed; magnetised case gives level 8) |
| G13 | Small offset of τ_ν from i | sized | NONE |
| G14 | Sterile neutrinos (reactor, gallium, short baseline) | none seen conclusively | SM (predict none) |
| G15 | Non-standard interactions, CEvNS, solar/atmospheric/supernova spectra | data | LIMIT-OK by decoupling, ~2e-13 of the weak force (estimate, D2388) |
| G16 | N_eff and neutrino free-streaming in the CMB | 2.99 ± 0.17 *file* | HAVE (near-null) |

## H. Proton decay, relics, defects

| ID | Item | Target | Standing |
|---|---|---|---|
| H1 | p → e⁺π⁰ | > 2.4e34 yr *file* | LIMIT-OK (1.6e35 yr) |
| H2 | p → K⁺ν̄ (dimension-5) | bound | LIMIT-OK from literature formula: 1.3e35–2.7e36 yr for tan β 4–1 (D2358; M_HC = 1e16 GeV assumed) |
| H3 | Monopoles | none | LIMIT-OK (diluted) |
| H4 | Cosmic strings Gμ | ≲ 1e-7 (CMB); PTA ~1e-10–1e-7 | REQUIREMENT (D2439): no U(1) broken at the end of inflation near V^1/4 = 4.8e15 GeV (would give Gμ ≈ 9e-7, excluded); copy route makes none |
| H5 | Domain walls from the Z3 at rho | none / safe | COND |
| H6 | Gravitino problem; late decays vs BBN | τ < 0.1 s | HAVE (1.4e-3 s) |
| H7 | Moduli problem | m ≥ 30 TeV | HAVE |
| H8 | Stable charged/coloured relics; fractional charges | none | LIMIT-OK for v4, conditional on the extra pair being heavier than the reheating temperature (D2388); fails in the PS model |

## I. Inflation and the primordial universe

| ID | Item | Target | Standing |
|---|---|---|---|
| I1 | n_s | 0.9684 ± 0.0030 (CMB) / 0.9728 ± 0.0027 (+DESI) *file* | FIT (0.9706 or 0.9745) |
| I2 | r | < 0.036 *file* | LIMIT-OK; forward lock 4.8-5.4e-4 |
| I3 | Running | -0.0045 ± 0.0067 *file* | near-null agree (-1.0e-3) |
| I4 | Running of running | — | LIMIT-OK (D2315: beta_s = −2.6e-5) |
| I5 | A_s = 2.1e-9 | *file* | FIT (V∞) |
| I6 | Non-Gaussianity f_NL (local, equilateral, orthogonal) | ≈ 0 ± 5 | expected ≈ 0, not computed |
| I7 | Isocurvature | bounds | HAVE for the axion offset (D2315: ≤ 6e-8 of the power); the copy (second light field during inflation) wanders ~2e-6 of the size and is damped after the hand-over (D2423, D2438) |
| I8 | Tensor tilt consistency n_t = -r/8 | future | forward |
| I9 | Flatness |Ω_k| < 2e-3 | *file* | SM |
| I10 | Large-angle CMB anomalies | low significance | X |
| I11 | Number of e-folds N* = 50.3 vs reheating | consistent | COND |
| I12 | Reheating temperature T_R (3.7e8-8.9e8 GeV), boxed ≤ 3e9 | consistent | COND (two values in use) |
| I13 | Kination epoch and its GW signal | — | not applicable to v4 (D2315) |
| I14 | Initial conditions / measure / eternal inflation | — | X |
| I15 | Trans-Planckian modes | — | X |
| I16 | Full perturbation spectrum by exact mode integration (not slow-roll) | done for D = 10, 6 | HAVE |
| I17 | Two-field effects (axion direction Re τ during inflation) | computed | HAVE — tested and locked (D1605: x = 1/2 is a ridge only for 0.95 < y < 1.9, in the last e-fold; D2315) |
| I18 | Preheating / end of inflation at rho | computed | CONSTRAINT recorded (D2315): inflaton decay must be weaker than gravitational strength (v4's D7 channel satisfies it) |

## J. Thermal history

| ID | Item | Target | Standing |
|---|---|---|---|
| J1 | Baryon asymmetry η = 6.1e-10 | *file* | COND (non-thermal leptogenesis not derived) |
| J2 | BBN helium Y_p | ~0.245 | SM (0.2445, 0.0025 short) |
| J3 | BBN deuterium D/H | ~2.5e-5 | SM |
| J4 | Helium-3 | — | SM NEW |
| J5 | Lithium-7 | ×3 low | NONE (not ours to fix) |
| J6 | Scalar trajectory through BBN | energy fraction bound | HAVE (D2315: 23 MeV; field negligible) |
| J7 | Recombination, T_CMB = 2.7255 K, sound horizon | data | SM |
| J8 | CMB spectral distortions μ, y | FIRAS bounds | SM |
| J9 | Reionisation optical depth τ | ~0.054 | SM |
| J10 | Age of the universe 13.8 Gyr | — | SM |

## K. Dark matter

| ID | Item | Target | Standing |
|---|---|---|---|
| K1 | Ω_c h² = 0.120; ratio to baryons 5.36 | *file* | COND (12.8 GeV asymmetric + wino share) |
| K2 | One dark-matter mass (0.94 / 5.0 / 12.8 GeV in the notes) | one | unresolved |
| K3 | Wino mass window and share (0.687 TeV, 10-40%) | collider + γ-lines | LIMIT-OK, on the edge |
| K4 | Direct detection at 12.8 GeV (LZ, XENONnT, PandaX) | bounds | not scorable until ε is fixed |
| K5 | Dark photon: mass 0.3-12.8 GeV, mixing ε ≲ 3e-9 to 8e-7 | beam-dump, collider, supernova, stellar bounds | LIMIT-OK against 34 published searches (DarkCast tables to 2022; D1664, D1685 — locked 19 Nov); allowed 3e-11–8.8e-8 at 0.3 GeV, 4.6e-12–1.2e-3 at 12.8 GeV (D2375) |
| K6 | Self-interaction σ/m | < ~1 cm²/g | LIMIT-OK (≤ 2e-3) |
| K7 | Indirect: γ-lines, dwarf continuum, antiprotons, positrons | bounds | LIMIT-OK partly |
| K8 | CMB energy injection | bounds | LIMIT-OK, estimate: 3.9e-29 vs 3.2e-28 worst case (D2347) |
| K9 | Small-scale structure: cores, satellites, Lyman-α | cold | SM-like |
| K10 | Galaxy rotation curves, radial-acceleration relation, Tully-Fisher | data | NONE specific NEW |
| K11 | Bullet cluster and cluster lensing | collisionless | SM-like |
| K12 | Galactic-centre excess, 3.5 keV line | — | X (predict astrophysical) |
| K13 | Dark-sector temperature / ΔN_eff | ≤ 0.086 | COND (brane split) |
| K14 | Portal and asymmetry transfer (X²LH/M) | derived | COND |
| K15 | Neutron lifetime beam/bottle; mirror neutrons | — | X (predict none) |

## L. Dark energy and the late universe

| ID | Item | Target | Standing |
|---|---|---|---|
| L1 | Size of Λ (1e-122) | — | INPUT (X as a problem) |
| L2 | w₀, w_a | -0.84 ± 0.06, -0.59 (+0.21/-0.24) DR2+SN *file* | ~1σ (estimate), two dials |
| L3 | Preference for w < -1 at high z | < 3σ | we never cross -1 |
| L4 | Thread source (non-Kähler only), slope ≈ 0.95 | derived | NONE |
| L5 | Thread start value (0.3% coincidence) | explained | NONE |
| L6 | Coupling of the field to dark matter (b_A) | 0 within errors | not detected |
| L7 | BAO distances (DESI DR2; DR3 when out) | data | watch task running; forward lock |
| L8 | Supernovae (Pantheon+, DES-Y5, Union3) | data | partly scored |
| L9 | H₀ tension | 67 vs 73 | NONE (not solved) |
| L10 | S₈ / growth rate fσ₈ / CMB lensing A_L | tensions 2-3σ | NONE |
| L11 | Cosmic birefringence β | 0.277 ± 0.057° *file* | FIT (post-data); ratio 0.997-0.999 forward |
| L12 | Integrated Sachs-Wolfe, kSZ, cluster counts | eROSITA S8 0.86 ± 0.01 | cluster counts: estimate ~1.7σ low (D2444; our S8 ≈ CMB value, taken from memory, to be computed); ISW, kSZ untested |
| L13 | Strong-lensing time delays | TDCOSMO 2025: 71.6 +3.9/−3.3 | scored (D2441): ours ~67.4–68.0, −1.1 to −1.3σ; inherits L9 |
| L14 | "Why now" coincidence | — | X |
| L15 | Cosmic dipole anomaly; 21-cm; JWST early galaxies | — | X / SM |
| L16 | Spatial variation of constants; isotropy tests | bounds | LIMIT-OK by structure (D2442): only light field is the sequestered thread (ζ = 3.8e-10); size wander damped after the hand-over; no preferred direction |

## M. Gravity tests

| ID | Item | Target | Standing |
|---|---|---|---|
| M1 | Equivalence principle (MICROSCOPE) | |η| < 1e-15 *file* | COND (thread sequestered) |
| M2 | Composition-dependent WEP per model | — | passes trivially IF the dark-energy thread couples to the dark baryon only (D2367, as Q17); open otherwise |
| M3 | PPN γ (Cassini), β; perihelion; Shapiro delay | |γ-1| < 2.3e-5 *file* | COND |
| M4 | Lunar laser ranging, Nordtvedt effect, Ġ/G | bounds | SM expected |
| M5 | Short-range inverse-square law (~50 μm) | bounds | LIMIT-OK (heavy moduli) |
| M6 | α drift | |ζ| ≲ 1.7e-6 *file* | LIMIT-OK (3.8e-10) |
| M7 | Variation of m_p/m_e, Oklo, quasar spectra | bounds | LIMIT-OK conditional on a sequestered thread (ζ = 3.8e-10 vs 3.6e-6; drift ~2e-11 over the Oklo look-back; D2386) |
| M8 | Gravitational-wave speed | |c_g/c - 1| < 1e-15 *file* | SM |
| M9 | GW polarisations, ringdown, inspiral tests | GR | SM |
| M10 | Binary pulsars (orbital decay, dipole radiation) | GR | LIMIT-OK by structure — no light scalar coupled to ordinary matter; conditional on a dark-only thread carrier (D2383) |
| M11 | Black-hole shadows (EHT) | GR | SM NEW |
| M12 | Lorentz invariance; CPT | exact | SM |
| M13 | Black-hole superradiance (ultralight axions) | spin bounds | LIMIT-OK |
| M14 | Fifth forces, atom interferometry, Casimir | bounds | LIMIT-OK by structure (D2440): every scalar touching matter is heavy; conditional on a dark-only thread carrier and no CP-even coupling of the photon-axion |
| M15 | Stochastic GW background (PTA nHz; LISA band; inflation; kination; walls) | data / future | NONE computed |
| M16 | Primordial black holes | bounds | X |

## N. Astrophysical bounds on light particles (NEW as a group)

| ID | Item | Standing |
|---|---|---|
| N1 | Stellar cooling (Sun, red giants, horizontal branch, white dwarfs) vs axion-photon and dark-photon couplings | LIMIT-OK — dark-photon part (D2383) and axion part by seven orders or more (D2386) |
| N2 | SN1987A energy loss | LIMIT-OK (D2451): published SN1987A dark-photon bound reaches ~100 MeV; ours is 0.3-12.8 GeV |
| N3 | CAST / helioscope and haloscope limits for the photon-axion | LIMIT-OK expected (m ~ 1e-33 eV) |
| N4 | Axion isocurvature and quality of every axion in the model | LIMIT-OK by structure (D2450): no dark-matter axion in the main branch; Re τ leak ≤ 6e-8; conditional on F10 (θ̄ = 0) and the photon-axion's D4 flag; branch B would reopen |
| N5 | Ultra-high-energy cosmic rays, 220 PeV neutrino | X |
| N6 | Primordial magnetic fields | NONE (too weak) |

## O. Quantum foundations and laboratory

| ID | Item | Standing |
|---|---|---|
| O1 | Born rule (three-slit bound ~1e-3) | SM; branching layer predicts no departure |
| O2 | Bell tests / no-signalling | SM |
| O3 | Measurement problem, decoherence map (complete positivity if ever claimed) | X |
| O4 | CPT (antihydrogen, kaons), spin-statistics | SM |
| O5 | Quantum-gravity phenomenology (foam, dispersion) | none expected |
| O6 | Arrow of time, low-entropy start, why 3+1 | X |
| O7 | Other universes, timelines, negative space readings | X (typicality test defined) |

## P. Atoms, nuclei, chemistry (derived consequences)

| ID | Item | Standing |
|---|---|---|
| P1 | Rydberg, Lamb shift, hyperfine, bond lengths | SM (follow from α, m_e, m_p) |
| P2 | Nuclear binding, deuteron, Hoyle state window | SM (anthropic window checkable) |
| P3 | Stellar, s- and r-process element ladder | not built |

## Q. Danny's layered-scalar model (its own gap register + audits)

| ID | Item | Standing |
|---|---|---|
| Q1 | G1 dimensional reduction, Planck normalisation | conditional |
| Q2 | G2 orbifold action, fixed loci, twisted sectors | assumed in the package; our side supplies a candidate (the six-fold twist and the lattice with its two knots, D2359) — not checked against the package's equations |
| Q3 | G3 variational completeness, stability of the action | inconsistent (package's own label) |
| Q4 | G4 radion kinetic basis, stabilisation, mass | conditional |
| Q5 | G5 layer discretisation, tower, continuum limit | tested twice: q is a ruler (K9; and D2368 — run backwards, coarser layers land further from the exact value) |
| Q6 | G6 dark gauge sector and localised matter | inconsistent |
| Q7 | G7 discrete scale invariance / log-periodic signal | assumed; the well's critical strength equals the lattice's spectral edge 1/4 (D2354, identity); two candidate laws for the ratio: field patterns 1.93/1.68/1.58 (D2354) and the string lattice's self-similarity √2 at i, √3 at ρ (D2381); neither tested on the sky |
| Q8 | G8 matter coupling, fifth force, slip, screening | conditional; resolved against our record by coupling the tower to the dark baryon only: Σ = 1 stays, B → f²B with f = 0.5–0.76 (D2367, reasoning) |
| Q9 | G9 Weyl response closures | inconsistent |
| Q10 | G10 background, growth, power spectrum, shear | conditional |
| Q11 | G11 decoherence rate bridge | data-dependent |
| Q12 | G12 eight consistency claims | assumed |
| Q13 | G13 meaning of the KiDS summary fit (χ² 113.97 → 106.77, ε at bound) | exploratory only; on KiDS-Legacy the same ratio gives 5.6 (rule 6.0): NOT persistent, part of a broad hump (D2380) |
| Q14 | 4th pass: primordial modes of active scalars | estimate: one ripple per 43–62 e-folds along our path — nothing visible in the CMB window (D2355) |
| Q15 | 4th pass: dispersive positivity | open |
| Q16 | 4th pass: full-sky convergence→shear factor | open |
| Q17 | 4th pass: composition-dependent WEP | passes trivially IF the coupling is dark-baryon only (D2367); open for the package's universal coupling |
| Q18 | 4th pass: complete positivity of decoherence map | open |
| Q19 | 4th pass: scalar/radion effects on BBN | passes IF the coupling is dark-baryon only (D2367); open otherwise |
| Q20 | 4th pass: local-density-conditioned shear | open |
| Q21-Q32 | 3rd pass (12): brane counterterms; EFT power counting; joint terms; brane dimension vs 4D matter; UV matching of the tower response; initial data; energy exchange; hyperbolicity/well-posedness; unscreened radion local-gravity test; reduced shear; source-lens clustering; global boundedness/metastability | open |
| Q33 | 2nd pass: equation closure, dimensional consistency | open |
| Q34 | Physical fit with the official KiDS likelihood, windows, nuisances | official likelihood not run; two public-data looks on KiDS-Legacy: band powers — no support (D2380); high COSEBI modes — no excess, 311.5/294 (D2382) |
| Q35 | Gap + supercritical well: all masses real? what stops condensation? | as particles in an extra dimension: tachyonic (K10, stands); as standing patterns on the coupling's own lattice: all levels positive (D2355) — which one the package means is the open point |
| Q36 | Does the fold supply the ratio (231 / 535) or the well strength? | well strength: YES — it is the lattice's edge 1/4 (D2354, locked identity); ratio: two candidates on record (D2354, D2381), none equal to the package's placeholder, none tested |
| Q37 | TorsionΛ F(a) expansion-history correction vs the same BAO/SN/CMB data | ARCHIVAL (D2414): already tested under lock (D715, D1025) — its correction is equivalent to rescaling the matter density at background level and cannot reach H0 ≈ 73 against the CMB acoustic scale: MISS; retired as a target by Danny on 17 Nov (record line 10260). Not part of the UFE |

## R. Method, evidence and fairness

| ID | Item | Standing |
|---|---|---|
| R1 | Fair score: discriminating two-sided matches ÷ dials | ~0.2 today (2 matches, ≥ 9 dials) |
| R2 | Full dial list (I1-I8 + C, T_R, s_m32 + edge numbers) | written, not yet one file |
| R3 | Forward predictions scored on new data (P1-P11 + δ_CP lock) | 0 scored |
| R4 | Collider predictions (gluino 2.8-3.4 or 4.93 TeV; wino) under lock | gluino not locked; two values |
| R5 | Look-elsewhere p for every coincidence | partly |
| R6 | Each data value triangulated from three sources | partly |
| R7 | Independent replication of code and numbers | NONE |
| R8 | Independent expert review | NONE |
| R9 | Non-fits stay listed (X17, GC excess, 3.5 keV, lithium, H₀, S₈) | done here |
| R10 | Stale numbers retired (α_s 0.1147/0.1158; n_s setting; T_R setting; DM mass) | partly |
| R11 | Every engine row has a test (16 of 100 today) | open |
| R12 | Corrections logged, never silent (today: D2294a, D2298a, D2306a) | done |
| R13 | Branch dependence of every prediction (A: dilaton rolls; B: shape rolls) | not tabulated |

## Z. Known unknowns about this list itself

1. 74 of 85 project documents not re-read line by line for this list (the Weave maps, CubeMind docs, paper notes, older Twist/TorsionΛ files).
2. About 23,000 lines of D-notes; this list draws on the summary documents, not a full re-read.
3. Values tagged *mem* need checking; several targets have no number written here at all.
4. Anything nobody has thought of (old row 60) stays open by definition.

---

## Work sections for the research-and-fit loops (added 11:12, 28 Nov)

Grouped by what depends on what, not by subject. Ten sections in three lanes. A section is "done for now" when every row in it is HAVE, LIMIT-OK,
COND-with-a-named-test, or MISS-with-a-stated-requirement.

| # | Section | Checklist rows | Depends on | Loop type | Exit test |
|---|---|---|---|---|---|
| 1 | Foundation | A1-A14 | nothing | quick (maintenance only) | one mass convention; basin map done |
| 2 | Keystone: origin of the potential + holding the volume | B1, B2, B5, B6, B9, C10, C11, C15 | 1 | SLOW (derivation) | a superpotential that is flat on the plateau and zero at rho, or a second-cycle stabiliser with numbers |
| 3 | Field and fold | B3, B4, B7, B8, C1-C9, C12-C14, C16-C17, C21-C24, D1-D10 | 2 | SLOW | branch A or B chosen; tadpole, anomalies, exotics each yes/no |
| 4 | Forces | E1-E18, C18, C6, H1, H2 | 3 | quick fits, then SLOW for the threshold | threshold number derived or bounded; one alpha_s value |
| 5 | Flavour | F1-F15, G1-G16 | 3 for homes; neutrino rows can be scored now | quick (scoring) + SLOW (homes, S4) | lepton masses, CKM and neutrino rows scored with dial costs |
| 6 | Early universe and thermal history | I1-I18, J1-J10, H3-H8 | 2 for meaning; numbers can be scored now | quick | every row scored or marked SM; two-field and preheating checks run |
| 7 | Dark sector | K1-K15, N1-N6, C19, C20 | 3 lightly | quick | one dark-matter mass; dark-photon window checked against the exclusion map |
| 8 | Late universe and gravity | L1-L16, M1-M16 | thread source (L4) | quick | w0-wa, birefringence, EP/PPN rows scored; thread source named or MISS |
| 9 | Bottom-up pier (Danny's layers, TorsionLambda) | Q1-Q37 | 1 only | quick tests, then SLOW model build | gap + well stability; q or well strength tied to the fold or not |
| 10 | Scorekeeping | R1-R13, Z, P, O | all | quick, runs after every other section | fair score recomputed; engine registry regenerated from this list |

**Lanes.**
- Lane 1, the blocking chain (slow, locked): 2 -> 3 -> 4. Nothing above it is settled until section 2 is.
- Lane 2, data-facing (quick loops, safe to run now because they only score numbers we already have): 5 (scoring part), 6, 7, 8.
- Lane 3, independent: 9, and 1's leftovers. Section 10 closes every round.

**Why ten and not thirteen.** Thirteen subject boxes (as in the layered-scalar audit) treat every topic as equal. Here the holding-the-volume problem and the
assumed step are one keystone, and four other subjects (forces, flavour homes, the fold, the dark sector's stacks) cannot be finished before it. Grouping by
dependency keeps the quick loops away from questions they cannot settle.

---

## GOALPOSTS (fixed 28 Nov 2026, 11:46 — do not move without Danny saying so)

**Done means all four:**
1. **No row FAILS.** The six failing rows (alpha_s without the fitted threshold; tadpole; exotics; holding the volume during inflation; control at coupling 1.155; the dark-sector force carrier) are each either fixed, or closed as "open requirement" in one written sentence Danny accepts.
2. **No row is UNTESTED that we can compute.** The 43 untested rows are run, in batches, each batch under one lock.
3. **One fit card** (UFE_BEST_FIT) regenerated once after 1 and 2.
4. **Forward predictions locked** for anything the fit card adds.
Rows marked INPUT, SM, X or NONE-with-no-known-theory stay as labelled; they are not part of "done".

**Working rules (efficiency):**
- No self-rescheduling loops. Work is done in batches; one batch = one request, one lock, one run, one report.
- Before any batch: read our own notes and scripts for that batch first; cite existing locks instead of recomputing.
- One report per batch, results first, no intermediate messages.
- If a batch would need more than one lock or a download, stop and say so before spending on it.
- The list of rows is this file; no new tables.

**Batches, in order:**
- Batch A — the cheap untested computations, one lock, one run (running of the running; e-fold shift from the axion offset; kination; end of inflation at rho; scalar through BBN; dark-matter mass with the split spectrum; and the rest of the 43 that need no new data).
- Batch B — the threshold number: derive or bound it.
- Batch C — the keystone: the potential's origin together with holding the volume.
- Batch D — tadpole, exotics, control, dark-sector carrier: one yes/no each.
- Then regenerate the fit card once.

## Status updates after Batch A (D2315, 28 Nov)
- I4 running of the running: LIMIT-OK (beta_s = -2.6e-5). I7 isocurvature leak from the axion offset: HAVE (<= 6e-8 of the power). I13 kination: not applicable to v4.
- J6 scalars through BBN: HAVE (23 MeV; field negligible). E6, E7, E10, E16, E17, F12, F13: SM (heavy scalars decouple at 1e-7).
- I12/I18 reheating: constraint recorded — inflaton decay must be weaker than gravitational strength (v4's D7 channel satisfies it).
- K2 dark-matter mass: now MISS — 12.8 GeV used the non-supersymmetric count, but with v4's own heavy-neutrino scale the superpartners are present; recount needed (expected 5-11 GeV).
- Totals: fails 7 (was 6); untested 30 (was 43).

## Status updates after Batch B (D2316, 28 Nov)
- C18 force threshold: COND (discrete) — reachable with 1 extra vector-like doublet pair (if the torus-area term is in the formula) or 3 (if not); 14-19% of scanned contents pass, so this is a spectrum question, not evidence.
- E2 alpha_s: COND on that count (0.1177 or 0.1185, both within 1 sigma). C8 exotics: still MISS, now linked to C18 (same states).
- Totals: fails 6; untested 30.

## Status updates after Batch C (D2317, 28 Nov)
- B9 (and B1): NO-GO proven for any holomorphic modular W(S) doing both jobs; the plateau must come from a D-term / non-supersymmetric / loop source. Still NONE, route narrowed.
- C10 holding the volume: MISS with a numeric requirement — a condensing gauge pair of rank >= 9 on a size-20 cycle (rank >= 18 at size 40); v4 has ranks 6-7 and 12. 74% of natural racetracks are heavy enough in general, so the obstacle is v4's rank budget, not the mechanism.
- Totals unchanged: fails 6; untested 30.

## Status updates after Batch D (D2318, 28 Nov)
- K2 dark-matter mass: HAVE — 12.811 GeV in both the ordinary and the supersymmetric count (Batch A's MISS withdrawn, D2315a).
- C2 tadpole: COND, plus the new rank requirement. C8 exotics: re-targeted ("one or three vector-like doublet pairs, nothing else light") — needs a new spectrum computation. C13 control at rho: NO in perturbation theory; requirement = F-theory/S-fold description. C19 dark force: NO as built; requirement = separate dark U(1).
- Totals: failing with a written requirement 4 (volume, exotics, control, dark force); conditional 2 (alpha_s, tadpole); untested 30 (need data tables, the branch decision, or a spectrum computation).
- One object would answer four rows at once: a hidden gauge pair of rank >= 9-12 on a medium-size cycle + one vector-like doublet pair + a dark U(1).

## Status updates after Batch E (D2319, 28 Nov)
- C10 holding the volume: COND — the Z6 constant-coupling fold at rho (literature: E8 x E6 x SO(8)) gives an E6 + E8 stabiliser of 5e15 GeV at v4's cycle size with a mildly non-natural prefactor ratio (225). C13 control: COND (same geometric description). C2 tadpole: COND, rank tension removed there.
- Cost: this is Branch B (coupling frozen at rho), so the inflaton must be another field and the assumed step (B1) gets harder; the visible sector would have to be rebuilt (E6-type), redoing alpha_s and flavour.
- Totals: failing with a written requirement 2 (exotics target, dark force); conditional 5 (alpha_s, tadpole, volume, control, + branch choice); NONE on the assumed step B1 (unchanged); untested 30.

## Status updates after barrage run 1 (D2323, 28 Nov)
- L2/L3 dark energy: measured with the full likelihoods from the PC — ahead of LambdaCDM by 5-7 in chi2 on SPT/ACT sets; only 0-3 on PR4 CamSpec, where CPL is ahead of the thread by 9-11. The earlier "~1 sigma" estimate is withdrawn (D2314a).
- K4 direct detection: LIMIT-OK, verified against LZ 2024, XENONnT 2025, PandaX 2024. K5 ceiling side verified; exclusion-curve side still needs a table.
- F1/F2 tau mass: +0.42 sigma against PDG 2026. E2 alpha_s: -0.34 sigma with the whole-number threshold option.
- Data already on the PC (no download ever needed again): all CMB, BAO and supernova likelihood data, KiDS Legacy, and 26 finished fits.

## Status after the derivation loop, D2334–D2346 (28 Nov, 15:00 — step-back review)
- **Data side:** both branches fitted at once (D2339): "A then B" χ² 1.93 with 11 dials vs 1.63 with 12. Second forward lock written (D2343). E18 PASS (D2346). Untested 29.
- **Structure side, where every open row now points:** ONE object — an explicit geometry with (i) a weak-coupling (Sen-type) regime, (ii) a colour brane and a weak brane crossing at an E6 point, (iii) two unmagnetised condensing stacks of rank ≥ 9, (iv) a transition to the exceptional branch at ρ. Finding or building it would settle rows for the branch choice, the α_s threshold content, the exotics, holding the volume, and control together (D2344, D2344a, D2345).
- **Separate and unchanged:** the founding step (why the potential has its form) is ASSUMED; three routes closed this round (D2326, D2341, D2342), all at the dilaton's 1/(2 Im τ).
- **Corrections made this round:** D2341 (brane-field origin withdrawn), D2344a (stabiliser wording), D2340 made conditional.
- **Waiting on Danny:** the dark-energy tracker run on the PC (set up, not launched).
- D2346–D2347: E18 PASS; K8, F13, E6 LIMIT-OK (estimates). Untested 26.
- D2348 (rows checked against each other): two new gaps — stabiliser hand-over at the end of inflation; which dark-matter component couples to the dark-energy field. Term 11 restated: one vector-like quark-doublet pair.
- D2349: the weak-coupling end of the working picture has a published Standard-Model geometry (2 of 4 needed properties). C5 COND. Untested 25.
- D2350/D2350a/D2351: the lens = our own outward framework read inward (field 1 inflaton → ρ, field 2 thread → i, source at infinity). Locked test PASS: (E6,E8) visible + (E7,E8) dark with one shared ratio, the only one of 36 assignments (p = 0.028).
- D2353–D2357: the layered scalar joins the lattice (tower onset = spectral edge 1/4, PASS as an identity); mirror table 12 of 12 — one function, two uses (inflation forward, the Reverse Thread in reverse), two knots, one source. Remaining structural list is five items: why this function; the two heights; the thread's 1-in-100 start; a carrier for the thread; the layers as 4D physics.
- D2358 batch: thread's start NULL (stays tuned); carrier requirement = the i-side shape modulus U3 (varying neutrino masses follow); H2 LIMIT-OK; three distinctive predictions (r, 12.8 GeV, 0.687 TeV wino); dark-photon full map still owed. Untested 24.

## Gap ledger (28 Nov, 16:10 — D2360)
| # | Gap | Class today |
|---|---|---|
| 1 | Why the potential has this function | reduced (D2369): the function is forced by one torus + its two knots + the source power 3/2; the 3/2 is the literature's leading-correction power (cited, D2372); by a lemma (D2373) any scale-free potential with at most two traced derivatives is a function Φ(u) of the one quantity u = y²|∇ ln E|²; still assumed: Φ linear near the knots (a regularity condition); r does NOT depend on it (D2373a); brane-side reading (Danny 06:28, D2500–D2503): E(τ,3/2) = −4π² × the regularised total tension (magnetic-flux energy) of all (m,n) branes — PASS to 1e-4, F to 1e-3 (D2501); identity classical (Epstein functional equation), physics close to Kiritsis–Pioline (p,q)-strings (D2502); bulk term = tadpole-type constant (D2503) |
| 2 | The two heights | inputs by construction |
| 3 | The thread's start (1 in 100) | null — tuned; Danny's reading (D2364, interpretation): not a dial but the observer's position on the line, "you are here" |
| 4 | The thread's carrier | FAIL for every modulus of the fold: sizes (D1906b), the i-side shape (pinned by flux, D2377); requirement: its own torus on the dark side |
| 5 | Layers as 4D physics; the law for q | equations match; sky step missing; coupling tension |
| 6–7 | Weak-coupling Standard-Model geometry, massless hypercharge | in print (arXiv:1708.09452) |
| 8 | Colour/weak branes migrating from infinity-type to knot-type | in print as one deformation family (arXiv:1905.05174) |
| 9 | Hidden stacks of rank ≥ 9; exceptional stacks at the end | not shown |
| 10 | Stabiliser hand-over | open |
| 11 | α_s matter content | eased: the family's own vector-like quark-doublet pair |
| 12 | tan β | eased at weak coupling; unresolved |
| 13 | Dark energy vs full likelihoods | weakest row; PC run defined, not launched |
| 14 | Lattice ratios in lensing | RUN on KiDS-Legacy band powers (D2380): no support; the lattice ratios (≤ 1.93) are below what eight bands resolve (1.97); the KiDS-1000 hint at 2.9 does not persist (5.6 vs rule 6.0; broad hump) |
| 15 | Dark-photon exclusion map | DONE on 19 Nov (D1664/D1685); my "tables owed" was wrong (D2375) |
| 16 | 24 untested rows | need a spectrum, a table or a PC run |
| 17 | Evidence | three distinctive predictions; wait for experiments |
- D2361 (ledger 9–10): PARTIAL — visible cycle held during the roll by the parent stacks (3.1e14 GeV); dark cycle too light (4.4e11 GeV); hand-over jumps 14% / 33%.
- D2362 (ledger 10): FAIL for a sudden hand-over (energy release 370–26,000 × V_inf); requirement: stabiliser coefficients continuous in the rolling field.
- D2366–D2367: history form (one path, two ends); dark-photon mixing = two-ended strings (pair splitting 3e-6–1e-3 required); one universal coefficient function MISSES for the hand-over (factor 4, exponent-free); package's universal coupling → dark-baryon-only resolves the coupling tension (B → f²B, WEP/BBN closure tests drop out).
- D2368–D2369: chain run backwards — one direction only misses (8.0 / 9.05 vs 7.2983); ONE WHOLE TORUS gives 7.298308147311 with no input (PASS, 4e-13); two knots alone 0.13%. Rule: attach each use to one torus.
- D2370 (ledger 9b): barriers vs inflation energy FAIL — visible 0.69 (marginal), dark 6e-7: the dark cycle is not held during inflation; pattern-consistent reading (untested): it is open during the first use, as our ten-dimensional r already assumes.
- D2371: threshold weights E_ρ, E_i from the one-torus backward construction (PASS, 1e-12); new written condition on term 11: the additive constant b (α_s = 0.1175 + 0.0032 b).
- D2372: backward construction general in the source power (3/2, 2, 5/2 all PASS); the power 3/2 is taken from the literature; the one remaining assumed step is the gradient-squared form.
- D2373: lemma — V = Φ(u); the founding assumption is reduced to one exponent (p = 1). The pattern fixes shapes and leaves five absolute levels: V_top, V_Λ, the threshold constant b, p, the thread's position.
- D2370a: correction — an unheld dark cycle is NOT covered by our r (the dimension label is about whose coupling rolls); dark cycle during inflation: FAIL with a requirement. If it truly opened, r would be ~5.8e-4, not 4.4e-4.
- D2374–D2375: one threshold for portal and mixing works with a linear splitting (ε ≈ 1.4e-9, inside the allowed strip at every mass); dark-photon map was already scored on 19 Nov — correction. Untested 23.
- D2376 file sweep: A13 basin map already computed (69% → i, 31% → ρ); F7 is a recorded MISS + FIT, not untested. Untested 21.
- D2377: the thread's proposed carrier U₃ fails the flux check (no nonzero flux leaves it flat); the second use needs its own torus.
- D2373a: correction — r does not read the exponent (plateau coefficient drops out, D1588); r depends only on the source power and one torus. D2378: the function = a sum over single strings (three tie at ρ, two at i); chain from now to the single string written.
- D2380: KiDS-Legacy fixed-ratio test — NO SUPPORT; lattice ratios unresolved by band powers; B-mode control clean.
- D2381: the lattice of strings rescales into itself only at the knots — by √2 at i, by √3 at ρ (rerun PASS after a logged deviation): a second candidate law for the package's ratio q. Not tested on the sky.
- D2382: KiDS-Legacy high COSEBI modes (n = 7–20) against zero: χ² 311.5/294 (p = 0.23), control 304.0/294 — NO EXCESS; ratios 1.65–2.2 show nothing; below 1.65 untested.
- D2383: E11 and M10 closed by structure; N1 half-closed (dark-photon part). Untested 19.
- D2384: F12 is CONDITIONAL, not automatically safe — kaon mixing needs first-two-generation squark mixing ≲ 0.15–0.25 at our scalar mass. Untested 18.
- D2385: D9 — today met trivially; during inflation a conjecture-level FLAG. Untested 17.
- D2386: N1 closed (axion-photon coupling 7 orders below the stellar bound); M7 LIMIT-OK conditional; D4 FLAG. Untested 14.
- D2387: C6 hypercharge normalisation is a condition on two cycle sizes (ratio 3) in the published weak-coupling geometry. Untested 13.
- D2388: C16 conditional, C21 FAIL during inflation / OK end state, D8 consistent, E10, G15, H8 limit-OK. Untested 7 (A8, C3, C4, C12, D5, unmapped package audit rows).
- D2389: the handed package's audit rows mapped against today's results (Q2, Q5, Q7, Q8, Q13, Q14, Q17, Q19, Q34, Q35, Q36). Untested in our own table: 5 (A8, C3, C4, C12, D5); Q37 (TorsionΛ) still not in any table.
- D2390: C12 uplift = a requirement with a number, (1.05e12 GeV)⁴. Untested 4 (A8, C3, C4, D5).
- D2391: A8 mass-convention sheet done. Untested 3 (C3, C4, D5) — all need the actual brane configuration, the same missing object as the geometry.
- D2392: a home for the second use — NULL. Requirement now has four parts (own lattice; untouched by flux; hidden from ordinary matter; stays lighter than today's expansion rate); the fourth has no answer. Logged candidate for the first three: a probe three-brane's position (facts from memory, unchecked).
- D2393–D2394: the coupling's space is a finite-area container (π/3) with one infinite neck; the SAME function on the size's own lattice holds the size for every strength tried (0.01–100), heavy for ≥ 0.1, hand-over continuous — locked PASS; a postulate; size-scale mismatch with v4 (order one vs 20/40) open.
- D2395: container lemma PASS — unconditional confinement only for source power 3/2 (critical strength 0.19 for power 2; none for 5/2); fits: gauge chain refit owed in the 'coupling mostly from 9S' version; wino unchanged, gluino 5.67 TeV.
- D2396: which member holds the size — power 1 (literature's for a torus) is CONDITIONAL (needs strength ≳ 0.1–1, overshoots to 1.385); 3/2 remains the only unconditional container.
- D2397: literature home for the container — in eight dimensions coupling and size share ONE 3/2 function on a rank-three lattice (shape carries power 1); D2396's attribution corrected; next: container test on the rank-three function.
- D2398: rank-three container test CONDITIONAL — size held at both knots by the one function; on the plateau the size rolls faster than the coupling (two-field); new scheme constant c; r = 4.4e-4 conditional on the size being held from outside until the two-field run is done.
- D2399: two-field roll on the rank-three function FAIL — runs away to a second, lower plateau (1/3) instead of ending at rho; control (size frozen) r 4.2e-4, n_s 0.959. Term 12 OPEN; r conditional on the size being held. Conventions checked against Basu eqs. 16-19.
- D2399a/D2400/D2401: all four free-size rolls run away; basin map NARROW (zeros only from y ≤ 2.5, 10 of 45); argument: joint function = our potential + 1/3 in the large-size corner; the four-dimensional volume factor was not included — test owed.
- D2402: frame-factor test CONDITIONAL — joint function = our potential + 1/3 (confirmed 1%); with ν^(1/2) (chosen) zero energy at the knots at finite size (barrier 8%), valley from plateau to knot with our potential along it; c sets the size; barrier 1e-6 at y = 60. Owed: roll with inertia; size mass; origin of the power.
- D2404: the frame factor identified by hand — ν^(−1/2) = torus volume in 10D Einstein units; the factored function is the joint function per unit volume; power 1/2 fixed; c enters as c/volume.
- D2405: size mass along the per-volume valley — heavy at the knots (mass²/H² ≈ 11, c = 0) and for y ≤ 2; light for y ≥ 5; 1.4e-4 at y = 60: a second light field during observable inflation. D2403 (roll) still running.
- D2402a (correction) + D2403: 'our potential along the valley' was asserted, not computed — withdrawn; valley roll from y = 60 FAILS (rolls outward; hump in the plateau from finite-size terms). End state stands (zero energy, finite size, heavy).
- D2403a/D2406: per-volume container — all three rolls go outward; valley potential computed: hump at y = 3.8, 7 e-folds inside: NO ROOM for our inflation. End state (zero energy, finite size, heavy) stands. Size must be held by something else; owed: finite-size change to n_s, r at v4's volumes 20/40.
- D2407: finite-size shift LARGE — with the size held at volume V the joint function lowers r by ~11/V (V=20: 1.8e-4; V=40: 2.9e-4; V=400: −3.6%) and n_s by ~0.1/V; separate-copy container has none → r discriminates. Forward lock unchanged; dictionary v4 sizes ↔ V owed.
- D2408: dictionary v4 sizes ↔ torus volume needs the third cycle; 'all alike' → volumes 3–6, inflation does not fit; total volume 1e4–3e5 (row B6) → two large tori (r −1 to −4%), one far below string length (not yet computed).
- D2409: size frozen small (volume ≤ 1): NO PLATEAU inside y = 300; paired torus must be a large one; if tori add with equal weight the small one moves r by tens of percent — open.
- D2410: tori do not add — one function on the whole space in the maximal case (arXiv:1004.0163; eigenvalue 3/4 at D=10 and the D=8 pole match our record); D2409's equal-weight estimate withdrawn; finite-size shift of r in v4 OPEN (small third torus). Container thread summarised; next: gauge-chain refit.
- D2411: separate-copy container — size during inflation is set by the strength (h ≈ 0.1 → v4's size, heavy), but the end state relaxes to the knot: 1/α(unified) 8.7–13.8 vs 27.94: MISS ×2–3; D2395's '1/28' was a misreading (corrected). Term 12 requirement: one object holding the size at ~20 during AND after the roll.
- D2392a: from-memory facts checked (hep-th/0703088) — flat at leading order CONFIRMED, Kähler form CONFIRMED, but the volume's stabiliser depends on the brane position and confines it: the probe-brane candidate for the second use is struck. Home for the second use: NULL.
- D2413: axion direction of the dark torus as the second use — already FAIL in the record (D1795: oscillates, matter-like); new labelled coincidence: V_top × the function's own ripple at y = 40.3 is 3.4× the dark-energy density (exact at 40.49); look-elsewhere ~5%. NULL.
- D2414: Q37 closed as ARCHIVAL from the record (D715, D1025, line 10260) — no new work. Every row of the checklist now has a standing.
- D2415/D2416: founding step re-read — NULL (one 3/2 identity); layers — published log-periodic searches (A < 0.022–0.039) cover our frequencies (0.10–0.19 in ln k) only formally: at that slowness a layer pattern looks like tilt/running and is limited only to A ≲ 0.3–0.7. No CMB test possible; needs a derived amplitude and a small-scale probe.
- D2417: term 12 candidate — separate copy during the roll + racetrack at the end; sudden hand-over needs h tuned to 0.1%; gradual (racetrack forming over the last e-folds) needs no tuning but needs the coefficient function D2362 asked for. One cheap locked run owed (ramp k = 1, 3, 10 e-folds).
- D2418: PASS by the lock — k = 3 and 10 end within 0.002% of 3.275, leftover 3e-4 and 5e-14 (k = 0 solver unreliable); step size checked (D2421 RESOLVED, 0.03%); the copy is light during inflation (D2394a) but its quantum wander is ~2e-6 of the size (D2423, estimate): not a problem at H ~ 2e-6 M_P. Term 12 owes the racetrack's continuously forming coefficients + the copy's literature home.
- D2422: container as a Hexagon node — no copy strength is both heavy during inflation and resting at the racetrack minimum (heavy from h = 0.63, rests at 2.00); node removed from the default engine (start-up test H3).
- D2419, D2420: two fast evaluators for an engine knob search, both REJECTED by their locks (D2420 gives 5e-5 for k = 1 vs 0.10).
- D2394a: correction — the copy is LIGHT at strength 0.1 (0.22-0.57 x H^2, not 3.0-4.6); heavy only near strength 1, where it rests near 1.8. Caveat on D2417.
- D2421: step-size check of D2418 k = 1 — RESOLVED (leftover 0.10395 vs 0.10398 with 100x smaller steps).
- D2424: racetrack switched on by the rolling coupling (f = T + kappa S): PASS for a kappa 0.5-1.0 (lands exactly, nothing left, CMB window untouched), FAIL for 0.3; with D2428 that is one unit of flux on a group of dual Coxeter number 13-25. New flag: in the last 5 e-folds it pushes on the coupling ~2x inflation's slope - two-field run with feedback owed.
- D2425-D2430: literature hints for the switch-on (flux route f = |m|S + |w|T; D-instanton / eta-type thresholds; chirality condition; large-rank groups common in F-theory but not in our fold).
- D2433: two-field feedback run — RELEVANT: the copy's own energy (8% of the plateau at h = 0.1) adds ~6 e-folds by itself; the coupling-switched racetrack adds +4.5 (a kappa 1) to +29.5 (0.5). UFE's N*, n_s, r must be recomputed with the copy and racetrack in (owed).
- D2437: n_s, r with copy + racetrack (two fields) — copy invisible at fixed N*; the racetrack's extra end e-folds re-map N*: n_s -0.004, r +20% (SHIFTED). Exits: stronger switch-on (a kappa > 1) or absorb in the tilt C; owed: a kappa ~ 2.
- D2436: alpha_s second bearing FLAG 0.1183 +- 0.0007; our options 0.1177 / 0.1185 within 1 sigma of PDG and FLAG.
- D2443: a kappa = 2 passes both locked rules (hand-over: lands, 2e-5 left, no push on the roll; n_s -0.0014, r +7%: SAFE). That is one unit of flux on a group of dual Coxeter number 6-7 (or two on ~12): the sizes v4 already has. Term 12: OPEN -> CONDITIONAL on (i) flux on v4's stacks without chiral zero modes, (ii) the copy's literature home at order 3/2.
- D2444, D2445: L12 cluster counts estimated (~1.7 sigma low vs eROSITA); D7 positivity LIMIT-OK by construction (conditional).
- D2448: a kappa 2-4 all pass both rules; widest n_s margin at a kappa 3 (n_s -0.00107, r +5.4%); window = dual Coxeter 3-6 (one flux unit) or 6-12 (two) - contains v4's group sizes. D2446/D2447: chirality met by a parallel separated stack; v4's brane list still to be written. Untested rows left: C3, C4, D5 (all need that list).
- D2452: tilt refit with copy + racetrack - ABSORBED (C +23%, r +7.6% at fixed n_s, running -7e-5); no new dial; r prediction rises ~8% if term 12 is realised this way (recorded before new data).
- Hints loop (29 Nov 05:28-09:55Z) ended: research ticks stopped after two NULLs; remaining untested rows C3, C4, D5 need v4's explicit brane configuration; term 12 open items: that configuration and the copy's home at order 3/2.

## v6 READINESS (added 29 Nov 2026, 07:35 — Danny: "is it fully derived ... what other steps until the figure is ready to present"; equation: bridge/UFE_EQUATION_v6_2026-11-29.md)
**Honest standing:** v6 is NOT fully derived. It is fully TAGGED: maths/knots DERIVED; the function has two candidate origins (species scale, brane tensions); the hold, threshold and control are
CONDITIONAL; tilt C, plateau height, lepton/neutrino/quark inputs are FITTED/INPUT; Delta N_eff is a REQUIRED number with a computed source band (D2519). Every engine goal is met (D2517).
| # | Step to "ready to present" | Status (29 Nov 07:40) |
| V1 | Every engine goal met with no fitted threshold | DONE (D2517) |
| V2 | Delta N_eff source computed | TENSION (D2547, round 4): with scalars above T_R v6's x = 0.72 fails (0.32) and the gravitino channel over-closes the wino (Omega h^2 2.1) — no modulus mass gives both; earlier OPEN-PASSABLE (D2546): m_T ~ 4.3e9 GeV, MSSM g*: 0.16-0.27, all goals met for x = 0.72-1; fails for x < 0.7 or a light modulus (D2542); D2533 VOID, D2540 used the low-T_R factor (D2541a) |
| V3 | Tadpoles, orientifold images, hypercharge, K-theory for v6's brane stacks (magnetised 7-branes / F-theory) | PARTLY: SUSY rule applied (single-torus flux not SUSY -> D2509 d2 withdrawn; v5 stacks kept, D2520); tadpole budget written (D2521); same-direction D7 stacks: |I_ab| = 3 impossible (D2522), |I_ab| = 4 exists but always >= 16 mirror doublets — EXCLUDED (D2523); visible = published magnetised-D7 MSSM hep-th/0412150 (f_1 = T_1 + 9S, g = 3, 3 generations), tadpoles fillable with unfluxed fillers, D3 budget 112 (D2524); hidden U(4) in direction 1 (flux (1,1)): crossings with U(4)_vis non-chiral, with the SU(2)s vector-like (D2525) — consistent at the level of SUSY + tadpoles + chirality; K-theory parity PASS (D2526); U(4) -> U(3) x U(1) by moving one brane on T1, B-L and hypercharge massless (D2527) — V3 CONDITIONAL-PASS; D2535a (referee): SU(2)s are self-image -> N_f = 2 hidden flavours; ADS exponent 2 pi outside the window, meson = bidoublet (RISK); N = 2 sectors (40 pairs) liftable by T1 separation |
| V4 | Tilt C's size and sign | NOW READ OFF THE GEOMETRY (D2556: chi = 12 at the string-scale volume puts n_s at +0.3/-0.2 sigma, no fit). FUNCTION DERIVED (D2537): the alpha'^3 (BBHL) Kaehler factor with its E(tau,3/2) completion, C = chi/(4(2pi)^3 Vol); size CONSISTENT: Vol ~ 1.0-1.2e4 from the string scale needs chi = 4-14 (small, positive) |
| V5 | Plateau height V_inf (sets A_s) from the construction | natural size: V_inf = A M_s^4, A = 0.19-0.24 at v4's unification scale (D2528, estimate); prefactor not derived |
| V6 | F-theory construction with a rolling fibre tau on the plateau | OPEN, sharpened (D2532): needs local 4-D7-per-O7 cancellation for the fillers (tau a constant modulus), small local tau profiles near the fluxed stacks, and a constant-coupling fibre at rho at the end |
| V7 | Control at rho (F-theory geometric description for OUR fold) | CONDITIONAL (D2497) |
| V8 | Engine fitter at second-order slow roll (r agreement to 5%) | CLOSED (D2533): next order breaks down at the end of inflation (FAIL by breakdown); the main engine already uses the exact background — only D2510's side fitter was affected |
| V9 | Flavour inputs (Koide, quark spurion, neutrino fluxes) from v6's brane geometry | STRUCTURE FOUND (D2534/D2534a): tree Yukawa RANK 1; one bidoublet -> Y_u = Y_d = Y_e, no CKM at tree level; light masses, mixing, Koide, spurion need corrections — stay INPUT |
| V10 | Dark sector re-homed without SU(12) (C19), consistent with v6's hidden SU(4) | CANDIDATE: the O7 tadpole fillers (8, 15, 15 unfluxed branes, f = T only) + a dark U(1) from a pair moved off the plane (D2529); DM mass not derived |
| V11 | One fit card regenerated (GOALPOSTS step 3) and forward predictions locked incl. Delta N_eff (step 4) | DONE: fit card = D2517; forward lock PREREG_D2531_FORWARD_v6 (12 predictions, 2 new) |
| V12 | Independent referee pass on v6 (fresh context) | round 1 NOT BALANCED (2 blockers, 5 majors), round 2 (1 major S1 -> D2540a), round 3 (T1 -> D2541a + D2546), round 4 (U1/U2 -> D2547: V2 TENSION), round 5: NULL — BALANCED (3 minors fixed) — DONE |
| V13 | Modulus mass, T_R, which modulus dominates | TABULATED (D2541); domination fails for the inflation-safe mass |
| V14 | LSP/gravitino yield from modulus decay | light modulus OVERCLOSES (D2542, Omega h^2 1.7-5.1); needs m_T >~ 1e6-1e7 GeV; gravitino channel open |
| V15 | tau -> C_0 axion dark radiation (the inflaton's own decay) | CLOSED kinematically (D2544): the bowl at rho is round, m_axion = m_phi, so phi -> 2a is forbidden; kinetic tau-T mixing not included |
| V16 | T_hid and complex-structure moduli decays | READING (D2545): T_hid -> hidden glueballs (C20 to redo for v6's U(4)); complex structure ~ m_3/2 -> inherits D2542's over-closure unless heavier; third Kaehler modulus unfixed |
| V17 | Which term dominates the hold potential | READING (D2543): the W0·A cross term dominates on the plateau -> a kappa = 2 pi/(N_c - N_f): as-built N_f = 2 gives pi (inside the window); the meson bidoublet vev problem stands; D2428a owed |


## v6 RUN PLAN (29 Nov 2026, 07:57 — Danny: "review all the other steps ... keep running until you get the next set ... full plan ... start the engine and run")
One set = one lock, one run, one D-note. The plan stops on its own only for: a download, a subagent (V12), or a set that returns NULL.
| Set | Items | What is computed | Status |
|---|---|---|---|
| 1 | V2, V8 | Delta N_eff reading + engine check; second-order fitter vs exact tester | DONE (D2533): V2 PASS (0.08-0.09); V8 closed (exact background) |
| 2 | V9 | family tori and Yukawa structure | DONE (D2534): RANK-1 at tree level |
| 3 | V3 rest | hidden-sector flavours | DONE (D2535): RISK — N_f = N_c = 4; hold needs a non-Higgs flavour mass (new set 3b) |
| 3b | C10/V3 | a mass source for the hidden flavours | DONE (D2536): known obstruction (1110.3333); cure = hidden stack on a del Pezzo divisor with no chiral visible intersection -> needs a CY/F-theory fold, not the torus; V6, V7 and the hold now point at ONE missing geometry |
| 4 | V4, V5 | the tilt's size; plateau prefactor | DONE (D2537): tilt = alpha'^3 factor, chi = 4-14 at Vol ~ 1.1e4; prefactor still open |
| 5 | V10 | dark-matter mass | DONE (D2538): home type = stretched/filler state; mass INPUT (free brane distance) |
| 6 | V6, V7 | literature on the one missing fold | DONE (D2538): TENSION — tilt needs chi > 0, published chiral LVS models have chi < 0 (sign from memory: verify vs hep-th/0204254) |
| 7 | V12 | independent referee pass | DONE: 5 rounds, round 5 NULL — BALANCED (D2548) |
| 8 | new (referee) | V13 modulus mass + T_R + which modulus dominates (TABULATED D2541: 14-42 MeV / 2-5e4 GeV / 1e9 GeV for the three record masses; domination fails for the inflation-safe mass); V14 LSP/gravitino yield from modulus decay (D2542: light modulus OVERCLOSES, Omega h^2 1.7-5.1; requirement m_T >~ 1e6-1e7 GeV; gravitino channel not computed); V15 tau -> C_0 dark radiation; V16 T_hid and complex-structure moduli decays | queued |

## GEOMETRY LADDER (29 Nov 2026, 08:31 — Danny: grow the shapes in the engine and check them against each other)
| Layer | Filter | Status |
|---|---|---|
| 1 | chi = +4..+14 (tilt + string scale, D2537) | DONE (D2549): grower built, 363 CYs, 7 survivors (chi 6, 12, 14) |
| 2 | a del Pezzo divisor the visible stacks do not meet (hold, D2536) | DONE as a proxy (D2552): all 14 have compact exceptional surfaces at isolated points; 4 have a P^2 point; standout chi = 6 P(8,5,11,12,9)[45] (no singular curves) |
| 2b | h11, h21, divisor list, rigidity/diagonality of the P^2 | h11/h21 DONE for 74 shapes (D2554); standout chi = 6 has (19, 16): ~15 extra moduli to pin; divisor rigidity next |
| 3 | room for the published MSSM stacks (D7 charges, c2, intersections) | queued |
| 3b | geometry fills the UFE's tilt (C from chi and the string-scale volume, no fit) | GEOMETRY-FIT (D2556): chi = 8, 12, 14 meet every goal; chi = 12 centred; carry forward P(8,20,17,9,6)[60], P(11,5,11,27,6)[60] (chi 12 + P^2) |
| 4 | volume ~1e4 held, modulus mass outside D2547's tension | queued (engine) |
| 5 | F-theory lift with a constant-coupling fibre at rho | queued |

## GEOMETRY SEQUENCING x PRIMES x MERSENNE (29 Nov 2026, 08:53 — Danny)
| # | Item | Status |
|---|---|---|
| G1 | Hodge counter (points from the actual restriction) | DONE (D2554), validated; 74 shapes |
| G2 | Per-shape numbers: d, chi, point orders, (h11, h21); window ranked by h11 | DONE (D2554) |
| U1 | UFE integers fixed before looking: 2 (i), 3 (rho), 3 families, 9 flux, 4 hidden | fixed in lock |
| P1 | S1 d prime / S2 d Mersenne / S3 Mersenne-prime point order / S4 Z3 / S5 Z2 / S6 chi/2 Mersenne | ALL NULL (D2554) |
| P2 | A new family (CICY or toric) or new statistics | only with a new lock written BEFORE looking |

## WHERE WE ARE (29 Nov 2026, 09:00) and NEXT STEPS
**Overall.** v6 is fully tagged and referee-balanced (5 rounds, D2548). Since then the geometry ladder fills the tilt dial: the one fitted inflation knob is now read off a Calabi-Yau
(chi = 12 at the string-scale volume, D2556). Every engine goal is met — with Delta N_eff = 0.12 still dialled.
**Solid:** knots and plateau; the 3/2 function (two candidate origins); the tilt = alpha'^3 factor sized by chi and the volume (D2537, D2556); toroidal tadpoles/K-theory/hypercharge;
families on two tori (rank-1 Yukawa); inflaton cannot decay to its own axion (D2544); 773 shapes grown, indexed and hashed (D2549-D2557).
**Obstructions (3):** (1) volume hold on the torus (hidden N_f = 2 needs a bidoublet vev; cure = a separate P^2/del Pezzo surface — candidates now exist in the library); (2) Delta N_eff vs
the 0.687 TeV wino (D2547 TENSION); (3) tilt needs chi > 0 vs published chiral LVS models chi < 0 (D2538a).
**Inputs still:** plateau prefactor, light-family masses + CKM, Koide, DM mass, neutrino fluxes.
**Hypotheses stored (untested):** H-D2555 (axis = meeting of + and - sequences), H-D2558 (a folded shape shows the primes; CubeMind) — data store geometry/cy_index_v1.json.
### Next steps (in order; each = one lock, one run, one D-note, index updated)
| # | Step | Why |
|---|---|---|
| N1 | Hodge counter for non-isolated points (singular curves) | get (h11, h21) for the two chi = 12 carry-forward shapes |
| N2 | Is the P^2 rigid and away from the visible stacks (toric divisor data) | the hold's cure |
| N3 | Engine: hold the volume ~1e4 + stabilise the P^2 blow-up with the hidden condensate (cross-term form, D2543) | DONE (D2559): NONE for chi = +12 — the tilt's chi > 0 removes the hold; exits listed |
| N4 | Modulus mass -> T_R -> Delta N_eff and wino yield | REVERSED (D2562): radiation fits for almost any modulus mass; dark matter with an AMSB wino does not. Dark-side engine (D2563): interweave works, CMB kills late injection; negative-space engine (D2564): a massless layer beyond the dark photon fixes the CMB and gives Delta N_eff 0.134-0.138 (decoupling above superpartners) — candidate radiation source |
| N5 | Mirror pairing with the dual group; test H-D2555 (meeting patterns vs 2 and 3) | hypothesis + obstruction 3 (chi sign) |
| N6 | A second shape family (CICY or toric) — needs a download (ask first) or another in-engine grower | check that chi = 12 + P^2 is not a quirk of one family |
| N7 | F-theory lift with constant coupling at rho (V6/V7) | control at rho |
| N8 | Referee pass on D2549-D2557 | before anything is called a result |

## FULL FIELD (29 Nov 2026, 09:22 — D2565): one sequence, no fitting; registry geometry/field_registry_v1.json
- Every engine goal met (n_s +0.02 with chi = 12). Scenario S3 (gravitino ~2e6 GeV, wino 0.687 TeV decaying into the 12.8 GeV dark LSP, negative-space radiation 0.134): 21/22 — only the
  volume hold fails. S1 (record AMSB wino) and S2 (heavy AMSB wino) fail the dark matter.
- Open, in order: (1) the volume hold (chi-sign clash, D2559) — the one failing link; (2) the wino -> dark decay channel and its timing (thin margin 0.70 vs 0.64 GeV); (3) a non-AMSB wino
  mass source; (4) place psi in the geometry; (5) referee pass on D2549-D2565.

## FOUR-ENGINE SYSTEM (29 Nov 2026, 09:57 — D2576)
Negative space -> dark photon -> visible -> positive space, forward and backward, then reversed: SAME RESULTS. Fixed point meets every engine goal, CMB clean, volume held at 1.11e4 by a natural
(O(1)) positive loop-type layer — the hold is CONDITIONAL-PASS in the analytic model. Owed: full two-modulus numerical check (rerun D2575), the loop coefficient's sign/size for a real shape,
the wino -> dark decay channel, psi's place in the geometry, a referee pass on D2549-D2576.

## CLOSURE SETS (29 Nov 2026, D2587-D2598)
- [x] Full web coupled (D2587) - one combination closed; [x] centre engines X, A, F (D2588); [x] 13-layer cascade PATTERN (D2589)
- [x] phi0 derived from inflation ~ M_P (D2594); [x] 17-layer ladder CLOSED, robust (D2595); [x] wino withdrawn, gravitino ok, N-branching (D2596)
- [x] EFT/KK control (D2597); [x] soft-scale Majorana (D2598) — both SUPERSEDED after referee rounds 1-4 by the D2601 requirement
- [x] referee pass on D2585-D2601: rounds 1-3 NOT BALANCED (D2598a, D2599a, D2600a), round 4 NULL — BALANCED (D2601a)
- [x] D2602 joint potential: DERIVED-PASS WITHDRAWN (racetrack holds the visible cycle, D2602a)
- [ ] BINDING (D2603): hold the overall volume during inflation (m_vol >~ 10 H_inf ~ 5e13 GeV inside the 4D window, or sequestered inflaton, or lower H_inf)
- [ ] ONE post-inflation potential with racetrack + LVS pieces giving the volume modulus an energy fraction below the D2601 table (dphi <~ 0.01-0.7 M_P)
- [ ] Z (Higgs-modulus coefficient) — only matters if the modulus fraction is near the D2601 bound
- [ ] tan beta ~ 1 + non-degenerate spectrum for m_h = 125 GeV at M_S ~ 1e13 GeV
- [ ] baryogenesis J1 (inflaton era) derived
- [ ] referee pass on D2549-D2584

## FOLD FAMILIES (29 Nov 2026, cloud C58–C60) — details in REPORTS/C60_cloud_fold_families_hypercharge_2026-11-29.md
- [x] 467f CY data confirmed by CYTools (29, 17, chi 24); refined 29-class ring with 10 odd classes (= h11-)
- [x] three clean families: U(3)@E16 (dP1) x U(2)@E15, no exotics, budget 10.4 / Whitney room 13
- [x] B-field lowers the visible cost to 2.0 (C60a)
- [x] massless hypercharge: Pati–Salam on the copies (C61e), Y inside SU(4)xSU(2)R; abelian routes OUT (C59d, C60i, C60k, C61c)
- [x] hidden sector on the k=2 copies: curly F = 0, non-chiral, no D-term (C60j)
- [x] Whitney flux: half-integral odd F_W cancels the Whitney chirality (C61g); [ ] Whitney room beyond the smooth formula
- [ ] PS Higgs/breaking vector-like fields (cohomology)
- [ ] v6 amendment: f_i = T_i + c_i S, c <= 1.5 on the fold (v6 has 9S)
- [x] omega'_S = 1 derived-conditional (C60; 1409.1931 eqs 2.18–2.19)
- [ ] eps_centre (derive-next)
