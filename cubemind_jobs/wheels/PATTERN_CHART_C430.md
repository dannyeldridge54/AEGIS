# UFE pattern chart (C430, 3 Dec 2026) — every pattern seen, kept for the simplification pass

Danny 13:23: "keep charting the pattern ... write down all the different patterns onto a plan ... so we can simplify it later."
Each pattern: what it is, evidence (with source), status, and the simplification it allows. Updated as each lane lands.
Labels: STRUCTURAL (real, derived), CO-FLIP (lights move together), TUNED (a dial fit), NUMEROLOGY (seen after the data, not a result), LENS.

## P1. The volume ladder (STRUCTURAL) — one scale, many rungs
Every mass scale of the lead is M_p x k x Vol^(-n/2), k = W0 sqrt(g_s/8pi) = 0.247:
| rung n | scale | value | ladder (M_p Vol^-n/2) | ratio |
|---|---|---|---|---|
| 1 | M_s | 1.5e15 | 9.4e15 | 0.16 (convention) |
| 2 | m_3/2 | 8.9e12 | 3.6e13 | 0.25 = k |
| 3 | volume modulus m_Phi | 3.4e10 | 1.4e11 | 0.24 = k |
| 3 | E3 Majorana M1 = M_s e^(-2 pi tau_s) | 1.4e10 | 1.4e11 | 0.10 |
| 3 | CKLQ Hubble ceiling m32^(3/2)/M_p^(1/2) | 1.7e10 | 1.4e11 | 0.12 |
| 3 | LVS E3 seesaw M_R | 2.7e10 | 1.4e11 | 0.19 |
| 4 | m_3/2/Vol (sequestered soft, p = 1) | 1.3e8 | 5.4e8 | 0.25 = k |
Why: in LVS e^(-2 pi tau_s) ~ W0/Vol, so instanton scales land on rungs too.
Simplification: replace scattered scale formulas in field.py / units by one ladder function rung(n, k_n); every new unit reads its scale from the ladder.
Consequences already seen: H_inf (5.8e12, rung ~2) sits two rungs above the CKLQ ceiling (rung 3) -> P2.

## P2. The unheld volume (STRUCTURAL CONFLICT) — one root, several OUT lights
High-scale inflation (r 4.6e-4, H 5.8e12 ~ rung 2) vs LVS well (holds only up to rung 3, 1.7e10): violated x312 (0806.0809).
Same root drives: U39 lvs_barrier OUT; U36 leptogenesis diluted by the displaced volume (D ~345) OUT; Kahler-moduli inflation with this r needs Vol <~ 620.
CO-FLIP block: {U39, U36 x2}. Fixing the root (low-r inflation from a modulus, or a smaller-volume vacuum) moves all three.
Lane running: Kahler-moduli (blow-up / fibre) inflation at our vacuum (agent I).

## P3. Selection-rule zeros (STRUCTURAL) — anomalous U(1)s forbid, instantons rescue at e^(-S)
Perturbatively forbidden by the quiver's U(1)s (they act as global symmetries):
- Giudice-Masiero H_u H_d (U(1)_U2 charge -2): z = 0 (agent Z);
- renormalisable lepton Yukawas (B3b);
- E3 lift of the massless quark (B2c);
- a single-axis Higgs quartic (lambda2 >= 0, agent Q);
- Majorana N N (needs an E3 on a B-L-charged cycle; agent LG).
Every escape is an instanton e^(-S) with S ~ 2 pi tau or 2 pi/(6 g_s) -> lands on the ladder (P1).
Simplification: one table of (operator, U(1) charge, cheapest instanton S) — a single 'selection' unit instead of per-unit guesses.

## P4. The tuned-dial family (TUNED) — every "natural" fix needed one number set by hand
| dial | needed | literature / derived | factor |
|---|---|---|---|
| volume hold beta*tau_b | 1/3 (beta ~2e-4) | none derived | tuned |
| sfermion channel p | 0.57 +- 0.01 | 0.75 (equation.py) | tuned |
| loop ratio R (hypercharge) | 0.185 | 0.0127 (0.0004-0.071) | x15 |
| dark-energy beta | -0.2 | |beta| < 0.073 (CMB) | excluded |
| modulus displacement phi0 | 0.014 M_p | ~1 M_p generic | x70 |
| E3 Majorana prefactor x | 0.94-182 | O(1) assumed | open |
Common root: uncomputed Kahler-sector coefficients (loop C^KK, C^W, matter metrics, X metric). Simplification: one 'Kahler coefficients' dial block with literature bands, so every tuned dial shows its distance from its band (sigma-like 'tuning pull').

## P5. One-number blocks (CO-FLIP) — several lights that are really one number
- Hypercharge triple {U53:sin2w, U56:alpha_MZ, U53:hypercharge_D7} = one aY_MZ (referee m7; RTWO circularity).
- Landscape blocks (LANDSCAPE stage): {flavour x6 + Li7 + IGMF}; {n_s, sin2w, extra radiation, moduli DR}; {asymmetry pair}.
Simplification: score each block once (one pull per independent number) so chi^2 and OUT counts are not inflated or deflated by copies.

## P6. Two sides barely touch (STRUCTURAL)
LANDSCAPE separability residual 0.47 OUT over 480 points: vacuum side and dark side nearly additive; lights split vacuum 13 / dark 3 / both 4 / fixed 8.
One volume cliff at Vol 2.9e4 -> 4.0e4 (17 -> 13 OUT).
Simplification: search the two sides separately and combine (product grid -> sum), ~an order of magnitude fewer spins.

## P7. The flavour step = one rung (NUMEROLOGY -> CONDITIONAL mechanism)
c/t ~ Vol^-1/2 (one ladder step); agent F: r = m32/(sqrt2 M_s) from a tachyonic bifundamental (CONDITIONAL). CT locked test EDGE (+18% at 1e16 GeV).
NUMEROLOGY (post-hoc, not locked): r_u, r_d, r_e = Vol^-1/2, Vol^-1/3, Vol^-1/4 fits u, d, e to < 0.5 sigma. Exponent ladder 1/2, 1/3, 1/4 = 1/(n+1).
Blocked so far by P3 (democratic Higgs vacuum). Next: S3 breaking lane (agent S3); two-loop targets (agent Y).
If S3 breaking gives sector-dependent powers, this becomes a test: lock the exponents first.

## P8. Model-mismatch units (HOUSEKEEPING)
Units written for other models gave the lead's verdicts: U40 (Pati-Salam), U57 (full mirror), u57p cores (unitarity ceiling used as prediction, agent C), u57p chiral pion formula at kappa 11.
Simplification: every unit declares its model assumptions; the lead's na list is generated from them, never by hand.

## P9. Two dark scales (INCONSISTENCY)
Board dD_p 3460 (kappa ~3500, a steered tie) vs darkmirror running kappa ~11 (LamD_ratio 11.33 in U56/U77). Results differ by regime (heavy-quark vs light-quark dark QCD).
Simplification: one dark scale from one formula; the steered tie moves to its own label.

## P10. Requirement vs lens (LABELS)
Lights whose requirement status is itself contested: cores (feedback may suffice: 2206.05295, 2501.16602), IGMF (may be astrophysical: 2505.14774), Li7 (stellar depletion).
Simplification: a 'requirement' field per light (REQUIRED / LENS / DATA-TENSION) so the OUT count separates model failures from contested data.

## P11. Data-side tensions (DATA)
Li7 (no late decayer works; D/H floor), S8 DES vs CMB (no coupling reaches 0.79 with DESI), DESI w0wa vs any LVS field.
These are where data may move; keep them on the board as DATA, scored separately.

## Simplification plan (to run after the lanes land)
1. Ladder function (P1) -> refactor scale formulas; teeth: goldens unchanged.
2. Selection table (P3) -> one unit for forbidden operators + instanton rescue.
3. Kahler-coefficient block with tuning pulls (P4).
4. Block scoring (P5) and requirement field (P10) in H1/TIERS.
5. Two-sided search (P6) in LANDSCAPE/steer.
6. Unit model-assumption declarations (P8); one dark scale (P9).
Each step: lock, change, goldens, press, record.

## Updates (round 3)
- **P2 is now a WALL (agent I):** no Kahler-moduli inflation fits this vacuum. Blow-up: volume runs away (CQ index 52.8), n_s 0.957 even if held. Fibre: needs Vol ~700, m32 ~8e14, r ~0.008, tuned loop ratio for n_s. Every inflation route pushes toward ONE of two vacua: (a) Vol ~6.7e4 with an inflaton outside the Kahler moduli and a tuned volume hold, or (b) Vol ~700 fibre inflation. Next: test (b) as a second lead on the whole board (lane running).
- **P3 gains a positive member:** U(1)_5 = 3B (anomalous) makes the proton perturbatively stable - the same selection-rule mechanism that forbids z, lepton Yukawas and the quark lift also protects the proton. One table, both signs.
- **P12 (new) DESI vs S8 (STRUCTURAL for this rail):** a coupled field that fits DESI raises S8 (fifth force + lower h); anchored at recombination no point meets DESI, |beta| < 0.073 and S8 together (agent CA, 1025 points). DESI and DES-Y6 pull a coupled DE-DM field in opposite directions.
- **P13 (new) small-cycle closure:** the vacuum's tau_s 1.85 assumes lambda = 1; dP3 geometry gives lambda 0.192 -> tau_s 4.8 and a condensate prefactor 3.4e7 (agent I). Every rung-3 scale (M1, M_R, H ceiling) inherits this; lane running.
- **P14 (new) node-coupling sum rule:** D3 quiver sum alpha_a^-1 = 1/g_s (9.4) vs SM-like node couplings ~35-37 at M_s (agent PD) - the same gap as B6/G33 (k_Y, a23 split). One root for gauge-coupling questions; lane running.
- **P7 note:** threshold-correct targets (agent Y) put c/t at 2.9-3.2e-3 at M_s; the one-rung prediction 3.85e-3 is +21-33% -> the rung step alone is too big; tan beta (unfixed) moves it 10%.
- **P7 closed for one curve (agent S3):** one resolved curve -> one r for all sectors; only c/t fits. The sector ladder (Vol^-1/2, -1/3, -1/4) would need three curves with sizes in a volume-power ratio - the one remaining flavour hypothesis, testable only if the three blow-up sizes are derived first (lock exponents before computing).
- **Round 4:** P7 BLOCKED as a mechanism (agent B3: one singularity cannot give three sector r's; leptons have no quiver fields) - the sector ladder stays NUMEROLOGY. P2: the Vol~700 fibre lead trades 3 cosmology lights for 4 SUSY/Higgs lights (m32 x100) - the two-vacuum choice is a seesaw on the ladder (P1): moving inflation down a rung moves every soft scale up a rung.
- **P15 (new) the seesaw:** on the ladder, H_inf and m32 are tied (H <~ m32^(3/2) for a held volume); every vacuum choice trades inflation lights against SUSY/Higgs lights. A held volume with r ~1e-3 needs m32 ~1e15; Higgs stability needs m_soft < 10^10.4. Both cannot hold with sequestering p <= 1 unless r drops below ~1e-6 or the inflaton is not a modulus of this LVS.

## P16 (new) centre and spiral - Danny 13:36 "patterns coming from the center and spiraling out?" (VORTEX lens, lock PREREG_C430_VORTEX)
- **Centre: NO (corrected, referee round 4).** The lead ranks 8th of 48 vacua; OUT falls steadily toward larger Vol and smaller g_s (r = -0.57 with ln Vol, +0.62 with g_s); 19% of other vacua as 'centre' give as steep a radial slope. It is a slope, not a basin - and it points the same way as the convergence pull.
- **Spiral in the landscape: not established.** Best log-spiral arm (k = 3) vs shuffled angles: p = 0.095 (LENS-NULL). With L1 (p 0.08) that is two weak hints; a third, pre-registered test on a larger vacuum set would settle it.
- **Spiral in the scales: YES, exact, structural.** The volume ladder (P1) is a logarithmic spiral: every rung is the same ln sqrt(Vol) = 5.559 step out from the centre (M_p). In vortex terms: one centre (the volume), one pitch (1/2 power), everything else sits on the arm. That is the LVS power law itself - the spiral IS the derivation.
- **Convergence pull (new):** three independent walls point the SAME way along the arm - small g_s / large volume: gauge couplings at dP3 need g_s ~0.004-0.035 (P14, agent NC); blow-up inflation is held only for xi_hat >~ 95 i.e. g_s <~ 0.015 (agent I); an E3 small cycle with A_s ~1 gives Vol ~1e12 (agent LV); hidden EFT wanted Vol ~1e10 (B8). Only fibre inflation pulls the other way (Vol ~700). Third lead lane: g_s ~0.01-0.03 on the whole board.

## P17 (new) centre + bending ratios + ladders (Danny 13:37; locks BEND, BEND2)
Idea: everything reduces to the centre; the steps out carry the bending ratios (golden phi^2, silver (1+sqrt2)^2, Markov - the loops around rho in WEAVE_INSIDE_OUTSIDE_MAP) and ladders go up/down in every direction from different sequences.
- Scales: YES - one ladder (sqrt Vol per rung), structural (P1/P16).
- Particle ratios: first test hinted for sqrt(Vol) and phi^2 (p 0.03, 0.04; 7 trials), silver/Markov null; the locked replication on the neutrino sector did NOT replicate (p 0.47, 0.56). So the ratios are not on a bending-ratio ladder beyond chance with this data.
- What would make it real: a mechanism that puts a fraction or Markov multiplier into the exponent (e.g. modular weights at rho/i in the Weave picture, or the dP3 Z3/Z6 charges) - derive the exponents first, then test (P3 selection rules are the natural carrier: charges set powers of the instanton/rung factor).
- Simplification it suggests regardless: one 'centre + generator + exponent' representation for every derived number (value = centre x g^(n/q)), so the engine can read any new number as (generator, exponent) and the lens tests run automatically on each new lane.

## P18 (new) the Rodin-coil pattern in the geometry (lock COIL)
- The lead's Z12 singular point, weights (7,2,3), has the coil's three parts, one per direction: the full {12/5} star winding (7 = 5 run backwards, like the counter-wound second wire), a 6-step cycle (the doubling-circuit length), and the {0,3,6,9} axis (the coil's empty 3-6-9 pins).
- It is real geometry, but generic: 4 of 24 Calabi-Yau Z12 points share it (p 0.17, LENS-NULL). Reading: the coil pattern is what Z12 symmetry with the CY sum rule (weights add to 12) does, so it shows up wherever the vacuum has a Z12 point.
- Where it can matter: the {0,3,6,9} direction is the y5 coordinate - the one whose twisted sectors (10, 15, 20 of Z30) carry the 6 twisted moduli (agent A2), and the O3 count after resolution (A5c). The 'gap' direction is where the extra moduli and O3 planes live. A lockable follow-up: do the twisted-sector charges follow the doubling cycle mod 9 more than chance?

## P19 (synthesis, Danny 13:43) how the coil point relates to the spirals
One centre, two ways out:
1. **Around (the coil / charge walk = P3 + P18):** every discrete symmetry of the vacuum is a ring of stations walked in fixed steps - Z12 point (7,2,3), Z30 Landau-Ginzburg grading, the flat direction's Z10 charges (X 1, Y 3). An operator exists only when its steps close the loop (sum = 0 mod N); the 'gaps' are the forbidden operators. Examples already computed: the flat direction is lifted first by X^7 Y at order 8 because 7 + 3 = 10 closes the Z10 ring (agent A); the 6 twisted moduli sit only in sectors 10, 15, 20 of Z30 - the 6-station sub-ring generated by 5 (the doubling-circuit length); U(1)_5 = 3B stops the proton for the same reason (no closed walk with Delta B = 1).
2. **Out (the spiral arm = P1 + P16):** resolving the centre turns stations into cycles - the Z12 point blows up into 7 junior points (7 exceptional divisors, 7 O3 planes, A5c) - and each cycle's size tau becomes an instanton factor e^{-2 pi tau}, i.e. a rung on the sqrt(Vol) ladder. So 'which station' (charge) decides IF a thing exists, and 'how far out' (rung) decides HOW BIG it is.
3. **The pull (P16):** gauge couplings, inflation hold and the small cycle all push the arm outward (larger volume, smaller g_s).
Representation for the simplification pass: every derived quantity = (ring, station) x rung^n - one table replaces the per-unit selection guesses (P3) and the scattered scale formulas (P1).
Caution: the number 7 appears three times (star weight, junior points, X^7 lift) - not yet shown to be one fact; lock before reading meaning into it.
Next lockable tests: (a) twisted-sector charges vs the doubling cycle mod 9; (b) predict the sizes of the 7 resolved cycles from the Z12 weights and check them against the instanton scales the board needs (M1, M_R, flavour r).

## P20 (new) the full vortex map and its reduction (c430_vortex_map.py; cloud_runs/C429/VORTEX_MAP.json)
41 engine points, 66 'uses' links from today's engine and agent results; acyclic.
- **Centres (roots):** WP4 shape weights (7,2,12,6,3); flux N 100; the dP3 quiver; the partial dark copy; and H_inf. H_inf being a root IS the inflation wall: it is not fed by anything in the vacuum.
- **Layers out:** 0 roots -> 1 g_s, W0, chi, Z12 point, small cycle, fibre, flat direction, h21 -> 2 Vol, gauge couplings, twisted moduli, junior cycles -> 3 M_s, m32, tadpole room -> 4 M1, m_Phi, m_soft, flavour r, H ceiling -> 5 most lights -> 6 baryogenesis (the outermost light, which is why it breaks whenever anything inside it moves).
- **Rings around:** Z30 (shape), Z12 (corner point), Z10 (flat direction), U(1)^6 with the D6 hexagon (quiver), and U(1)_B-L, U(1)_5 = 3B, U(1)_Y, U(1)_U2, dark U(1).
- **Hubs (corrected map, referee round 4: 4 wrong edges removed, put-in inputs added):** shape weights and flux feed 11 of 14 light groups (flavour, dark energy, dark pions are fed by fitted or steered inputs, not the shape); g_s 10; W0, chi, small cycle, Vol 9. g_s is the most central derived number (it feeds both the arm via Vol and the quiver via the couplings 1/(6 g_s)).
- **No narrow throat:** the quiver and H_inf reach lights directly, so no small set of derived nodes carries everything; the true reduction is at the centre.
- **Reduction target:** 5 centres -> 2 (shape + flux, and the quiver) if H_inf is derived from the shape (an inflaton that is a cycle of this geometry - P2 wall) and the dark copy is tied to the same geometry (P9, one dark scale). Everything else already spirals out of those two: rings decide what exists (P3/P18/P19), rungs decide the sizes (P1/P16).

## P21 naming layer (ANALOGY; Danny 13:46) - 1, 2, Trinity, 4 corners vs 5 senses, 7 chakras/virtues
1 = the centre; 2 = the two sources after reduction (geometry, quiver), the coil's two wires, the two motions; 3 = the three roles of the Z12 corner (star, 6-loop, 3-6-9 axis); 4 = the {0,3,6,9} axis stations; 5 = the five centres before reduction; 7 = the seven cycles / O3 planes of the Z12 corner (and the step-7 star, the X^7 lift - not yet one fact).
Inner numbers name the source structure, outer numbers what it opens into. Frame only; physical claims need locked tests. Also written into UFE_EQUATION_v6 section 7.

## Round 5 corrections and results
- P16 centre claim withdrawn (slope, not basin); P20 hubs corrected; GAUGEABS target fixed (D1, OUT unchanged).
- TAUS (lock): the dP3 coefficient makes the small cycle an SU(3)-condensate cycle at tau_s ~5.5; the E3 Majorana on it is ~1 GeV -> leptogenesis needs a separate cycle with tau <= 1.86 (TUNED).
- Z7 (agent): the 7 Z12 cycles do not set the board's rungs; one dP2, non-diagonal block; condensate N ~3 again (P13 confirmed twice).
- **P18 follow-up (TW):** twisted-moduli charges do not follow the doubling cycle (LENS-NULL). The 3-6-9 'gap' placement of all untwisted moduli is just the degree 30 = 3 mod 9.

## SIMPLIFY readout (lock PREREG_C430_SIMPLIFY; ufe_simplify.py, stage SIMPLIFY)
24 OUT -> 12 blocks -> 9 required failures, the same 9 in DERIVED, RAILS and NATURAL (rails/natural dials only remove copies). Root merge: 4 of 9 (gauge abs, neutrino scale, volume hold, hypercharge) + baryogenesis (follows the hold) point to ONE move - smaller g_s, larger volume (the P16 pull and the landscape slope). Independent leftovers: dark radiation, dark pions, flavour, dark energy. Largest tuning pull: the steered dark scale (2.1 dex).
Simplest next step implied: the third lead (g_s ~0.01-0.03, Vol >~ 1e6-1e10) tested on the whole board.

## P22 (new) two constraints meet at one g_s (lock GN)
Gauge coupling at the dP3 point (alpha^-1 = 2/g_s = 42.9 -> g_s 0.047) and the LVS Weinberg neutrino scale (m3 ~0.05 eV) point to the SAME g_s, with an SU(3)-condensate vacuum at Vol ~1e11. PASS for k = 2, FAIL for k = 1 - the convention decides it (being settled). If k = 2 holds, the small-g_s pull (P16) has a target: g_s ~0.047, Vol ~1e11, m32 ~7e5 GeV, M_s ~5e11 GeV - a third lead. Cost: inflation must live below H ~0.4 GeV (CKLQ) and the volume modulus is light (~GeV) - the P15 seesaw again.
- **P22 withdrawn (agent K2):** the convention is k = 1 (alpha^-1 = 1/g_s, nodes 1/(6 g_s)); on that branch the gauge-fixed g_s predicts m3 ~500+ eV. The gauge coupling and the neutrino scale want different g_s (0.004-0.023 vs ~0.05-0.06). Small g_s helps each, but not at one point.

## P23 (Danny 14:02) the 9 are the outer layer - connect to the layer above
The 9 required failures are the last ring of the map. Above them sit the 4 roots (unheld volume / inflation scale put in; strong couplings at the D3 point; quiver U(1) selection zeros; no quintessence field). Above the roots sits one choice: the construction itself - which geometry, and WHERE the Standard Model lives (D3 at a dP singularity vs D7 on a 4-cycle) and which cycle inflates. Moving g_s inside the same construction does not reach the layer above (third lead: 9 -> 16-29 failures).
Map of the layer above (candidate moves, each changes a root, not a light):
- SM on D7 branes (f = T, alpha^-1 = tau ~25-45 natural in LVS): fixes the D3 coupling root (U87, hypercharge) without moving g_s; changes the selection-rule ring (D7 Yukawas, Higgs pairs, z).
- Inflaton = a cycle of the geometry with a held volume (fibre at small Vol, or a separate sector below the CKLQ ceiling): fixes the inflation-scale root (U39, baryogenesis).
- Dark sector tied to the same geometry (one dark scale): removes the largest tuning pull.

## P24 (Danny 14:05) both directions past the map
- **Inward (back through the layers, 'negative space'):** past the 9 failures -> the 4 roots -> the construction (geometry, where the SM lives, which cycle inflates) -> the space of constructions (other Calabi-Yaus, D7 vs D3 visible sectors, F-theory). This is where the model changes; lane running: SM on D7 in this geometry.
- **Outward (forward past what is marked):** the things this construction says exist but nobody has measured - where a discovery would show. Current list (each must be locked as a prediction before its data):
  - tensor ratio r (SERAPIS 4.6e-4: LiteBIRD/CMB-S4);
  - proton decay channels protected only by U(1)_5 = 3B (Hyper-K);
  - a QCD axion with f_a ~ M_s (haloscopes);
  - the dark sector: dark baryons ~TeV (or ~27 GeV on the running scale), a massless dark photon (tiny Delta N_eff ~1.6e-4), dark pions decaying to dark photons;
  - neutrino mass sum and ordering (LVS Weinberg scale as a function of Vol);
  - extra radiation Delta N_eff from the volume axion (CMB-S4 sigma ~0.03);
  - dark energy w(z) (the lead says w = -1 unless a field is added: DESI DR3).
- Rule: a forward item counts as evidence only if it is locked before the data arrives (WEAVE_TEST_PLAN gate G1).

## P25 g_s ladder (C436 NODEDIALS) - DERIVED requirement map
Four nodes demand four g_s values spanning x30: U87 gauge ~0.019, U86 proton <= 0.06, lead 0.106, U82 flux budget >= 0.54. One dial cannot serve them; a missing factor sits in at least one formula. Simplification target: find the one factor that collapses the ladder.

## P26 four unbreakable U(1)s (C436 agent SEL) - DERIVED
Q1-Q0, Q2-Q0, 2Q4-Q3, 9Q0+3Q3+Q5 survive every D3-instanton (rows 0-2 of the quiver matrix identical, rows 3-4 proportional). Every perturbatively forbidden operator is charged under one: dark radiation, Weinberg, N N stay exact zeros in the pure quiver. The cheapest neutral correction is a full regular instanton, e^-59.
## P27 node requirements cluster (C436)
Of the 9 required failures: 3 need a discrete new mechanism (baryogenesis source, thawing field, Weinberg route), 3 need one number moved by x3-x60 (Vol hold via m32 x56, hyperD7_dev x0.32, axion branching x0.03), 1 is the g_s ladder, 2 are structural zeros (flavour, neutrino) fixed by the quiver's shape.

## P28 fold loop map (C437 FOLDLOOP, engine mode `wheel.py foldloop`) - 38 failing lights
- STRUCTURAL 24: no input of the light's own unit, alone or in its strongest pair, turns it IN over x10^+-3 -> the formula or the mechanism is missing (flavour 6, dark energy family 5, neutrino, S8, sin2w, alpha_MZ, IGMF, moduli DR, CMB, relic, neutron, Omega_L, birefringence, leptogenesis).
- MECHANISM-SWITCH 7: only an on/off choice turns them IN (baryogenesis source x2, O3 poles, Li7, lepton circulant, dark U(1) x2).
- CONFLICT 5: a single number turns them IN but breaks others: volume hold (m32 x49+) breaks the soft/Higgs chain; proton + gauge (g_s down) break LVS closure and the flux budget (the P25 g_s ladder, now confirmed on the full board); w0 -0.5 breaks chronometers + growth.
- UPSTREAM 1: dark radiation U48 needs U60's axion output x<0.05, and U60 is itself structural.
- CANDIDATE-FIX 1: hypercharge, hyperD7_dev 0.387 -> <= 0.20 (x<=0.51), board net -1, nothing broken, robust over 13 vacua and perturbations. Form not identifiable (lens weak).
- Lens resolution limit (teeth): a constant factor matched inside a window of a few % has p_LE 0.1-0.2 against simple numbers; no single-factor match is evidence. Requirement windows here are one-sided bounds, so the lens identified nothing (all p_LE >= 0.6).

## P29 conflict map (C438 CONFLICTFOLD, `wheel.py foldconflict`) - the 5 conflicts compiled and folded
- g_s ladder (U86 proton, U87 gauge): lowering g_s breaks U82 flux budget and U45 LVS closure. U82 repairs on its own dial (tadpole room x2 or more). U45 repairs only by shrinking |chi| (x0.07-0.6): a GEOMETRY change, and it breaks n_s. Reading: the low-g_s branch needs a different Calabi-Yau (smaller |chi|) plus more tadpole room - not a number on this host.
- Volume hold (U39, m32 x50+): breaks Higgs tan-beta, stability, soft scale, window. Stability repairs with seq_power x3 (lens weak); the other three have windows but no clean repair. PARTIAL.
- Dark energy (U63, w0 above -0.9): U51 growth is a hard BLOCKER - no input of the growth unit repairs it. A rolling field that satisfies U63 must also suppress growth: needs new physics in the growth unit (coupling / clustering), proven at node level.
- Data guard: one repair asked for m_t x1/2 - measured data, refused (reported only).

## P30 requirement state and ingredients (C439-C442, `wheel.py foldall full`)
- Requirement state: 9 moves turn 38 failing lights into 29 (nothing that passes at the lead breaks). The 9 moves fall in 6 sectors: dark-energy thread (w0 -0.90), hypercharge (D7 deviation 0.18),
  baryogenesis + birefringence switches (U36), volume-holding inflation (U39), lepton circulant (flavour), dark sector (xi_D and Lambda_D/Lambda_QCD both x0.001).
- Residue 29 -> 13 ingredients + 9 hubs (READ graph); ~10 counting the dark-energy family once. Hubs = the centre numbers (Vol, m32, M_s, g_s, seq_power, T_rh, M_PS, w0, wa).
- EFT stage, now complete with process scales for U82-U87: every residue light needs an O(1) change at its own scale -> the missing pieces are leading-order terms.

## P31 node sum rule (C443 agent GS) - DERIVED
Sum over the six dP3 nodes of 1/alpha_a = 1/g_s, independent of B-periods and blow-ups. At the lead 1/g_s = 9.39, so the D3-quiver SM can never reach the observed 1/alpha ~ 25-43: the g_s ladder (P25) is a theorem, not a missing factor.
Correction to P29: U45 LVS closure at small g_s does NOT need a new Calabi-Yau - a small-cycle gaugino condensate SU(N) (a = 2 pi/N, N ~ 6 at g_s 0.023) repairs it (N is a KNOB). The real wall at small g_s is U82 tadpole room (x5-10).
## P32 literature fold results (C443)
dark radiation: standard formula is scale-free; needs Giudice-Masiero z ~ 3 (KNOB) -> ACCEPT-CONDITIONAL-WITH-KNOB. flavour: standard dP Yukawas leave the first family massless; dP>=2 cannot give realistic tree-level CKM -> STRUCTURAL (construction). g_s ladder: sum-rule no-go -> needs g_s <= 0.019 + condensate + tadpole room, or D7 SM.
