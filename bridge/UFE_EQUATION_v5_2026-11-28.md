# The UFE, version 5 — the equation with every term tagged and a test at every point (28 Nov 2026)

**Read this first.** Danny asked for a completely derived, ready-to-test equation. This is the equation in its best current form. It is **ready to test at every point** — every term below has a named test and, where it has been run, the result. It is **not completely derived**: 6 of its 19 terms are derived or computed, 5 are fitted, 4 are inputs, and 4 are assumed or open. The derivation loop works on those last 13, in the order at the bottom. Nothing in this file should be quoted as "derived" unless its row says so.

Sources: UFE v4 (21 Nov), the ground-up pass D2304, the global fit D2314, batches A-E (D2315-D2319), D2320.

---

## 1. The equation

Four-dimensional N = 1 supergravity on a type IIB six-fold-twisted fold (Z6-II class), written in one line:

    L/√−g = ½ M_P² R − K_{ij̄} ∂Φⁱ∂Φ̄ʲ − V − ¼ Σ_a Re f_a F_a² + ¼ Σ_a Im f_a F_a F̃_a + (matter kinetic + Yukawa + seesaw)

**Fields.** S (axio-dilaton, the coupling), T_vis and T_dark (cycle sizes), U₃ (the one free torus shape), φ (dark-energy field), matter, X and A′ (dark particle and dark photon), N₁₋₃ (heavy neutrinos).

**Kähler potential.**

    K = −ln(−i(S − S̄)) − 2 ln 𝒱(T_vis, T_dark) − ln(−i(U₃ − Ū₃)) + Σ_α K_α |Φ_α|²

**Gauge kinetic functions.**

    f_vis = T_vis + 9 S + (threshold)        f_dark = T_dark

    threshold:  δ(1/α_s) = B̃/(4π),   B̃ = Σ_{j=ρ,i} E_j · (b′₃ − 12/7 b′₂ + 5/7 b′₁)_j,   E_ρ = 1.0335,  E_i = 1.0547

**Superpotential.**

    W = W₀ + (condensates on T) + Y_q(u) Q H q^c + Y_ℓ(ρ) L H e^c + Y_ν(i) L H N + ½ M_N N N + X² L H / M

**Potential.**

    V = V∞ · (4/9) y² |∇ ln E(S, 3/2)|² · [1 + C (E(S,3/2) − E(ρ,3/2))]  +  V_stab(T)  +  V_DE(φ)  +  V_soft

    E(S, 3/2) = 2ζ(3) y^{3/2} + 4ζ(2) y^{−1/2} + 16π√y Σ_{N≥1} N σ₋₂(N) K₁(2πNy) cos(2πNx),      S = x + i y

**Vacuum.** S = ρ = e^{iπ/3} (g_s = 2/√3), U₃ = i, charged leptons read ρ, neutrinos read the i-image.

---

## 2. Every term: standing and test

| # | Term | Standing | Test | Result so far |
|---|---|---|---|---|
| 1 | The two special points ρ, i; E_{3/2} critical there | **DERIVED** (theorem + recomputed) | gradient, shape, Laplace identity | 1e-9; 0.375/0.375 and −0.2196/+0.9696; 1e-8 (D2304) |
| 2 | E(S,3/2) and its instanton tower | **DERIVED** (exact modular sum) | E(τ) = E(−1/τ); term ratios | machine precision; 0.002-0.007 per step, total ~1% |
| 3 | V vanishes at ρ and i; plateau 1 − 7.2983 y⁻² | **COMPUTED** | direct evaluation | 1e-17; 7.2976 |
| 4 | Masses at the vacua (isotropic at ρ; ratio 19.5 at i) | **COMPUTED** | Hessian | isotropy 5e-6; 19.49 |
| 5 | Field takes the ρ exit at the end of inflation | **COMPUTED** (locked two-field run) | offsets up to 0.03 | ρ in 6/6; isocurvature leak ≤ 6e-8 |
| 6 | Dark-matter mass 12.811 GeV | **COMPUTED** (given the portal) | recount with superpartners | identical in both counts (D2318) |
| 7 | WHY V has the species-gradient form | **ASSUMED** — the one founding step | r = 4.6-5.4e-4; a derivation | not derived; proved: cannot be the F-term of any modular W(S) (D2317). Not a state of moduli-space quantum mechanics either (D2326: E(S,3/2) lies below that spectrum). What is exact: V is the |∇w|² term, w = ln E(S,3/2), of the factorised Laplacian — a statement of form, not origin. Exact form (D2334): V/V∞ = K^{SS̄} ∂ln Λ⁴ ∂̄ln Λ⁴ — the dilaton F-term norm with ln Λ⁴ in place of the tree-level Kähler potential; what is missing is the energy that multiplies it. The literature mechanism (Casas–Ibáñez) multiplies the dilaton's OWN F-term, with tree-level energy cancelling and a gravitino mass independent of the coupling — the last was proved impossible with the tree-level Kähler potential (D1543). A seven-brane position field does give a flat F-term (D2336, locked test PASS) but that is a tree-level constant carried by another field, not what the mechanism multiplies: candidate WITHDRAWN (D2341). No candidate origin at present. D-term and gravitational Hamilton-Jacobi routes closed |
| 8 | S rolls (Branch A), frozen at ρ (Branch B), or both in sequence | **WORKING PICTURE: "A then B"** (candidate; Danny 28 Nov) — S rolls while the seven-branes are apart, the host forms at ρ when they meet | future r: ~4.4e-4; fit of both at once (D2339) | A-then-B preferred by +1.17 in score (χ² 1.93 vs 1.63, one dial fewer); open: holding the volume during the roll. Condition (D2344): exceptional branes forbid a global weak-coupling regime, so the plateau needs a branch with only SO(8)-type stacks and a transition to the exceptional branch at the end — a rare, tuned start. The colour and weak branes themselves can be present throughout: in the Sen form they are what the orientifold stack becomes at finite coupling (D2345, orders checked) |
| 9 | Tilt C = 8.0e-7 (v5.1; was 1.1e-6) | **FITTED** to n_s | full CMB likelihoods on the PC with n_s freed prefer 0.9707 (Planck PR4) and 0.9684 (SPT-3G); ours 0.9698-0.9706 | inside both; the compressed value 0.9728 that pulled C to 1.1e-6 is the weaker evidence (D2324) |
| 10 | Plateau height V∞^{1/4} = 4.9e15 GeV | **INPUT** (sets A_s) | — | — |
| 11 | Threshold B̃ | **CONDITIONAL — fixed by geometry in the candidate host** (was fitted −3.54) | α_s = 0.1180; the crossing matter (3,2)+3+2 has threshold weight exactly −3 | α_s = 0.1175, −0.54σ, no dial (D2331); the whole effect comes from one vector-like quark-doublet pair (the triplet and doublet cancel, D2348); 2 of 7 possible contents pass — if that counts as a choice, A and A-then-B are indistinguishable on present data; conditions: formula carried over by analogy, hypercharge normalisation (in the published weak-coupling geometry this needs the V cycle to be 3× the colour cycle, D2387), no control at order-one coupling, and the threshold function's additive constant taken as zero (α_s = 0.1175 + 0.0032 b; D2371). The two weights E_ρ, E_i themselves follow from the one-torus backward construction with no input (D2371) |
| 12 | V_stab(T): holding the volume | **CONDITIONAL (29 Nov, D2417-D2443)** — two objects in sequence: the separate 3/2 copy on the size's own lattice holds the size during the roll (D2394, D2418 PASS; light but its quantum wander is ~2e-6, D2423; invisible in n_s, r at fixed N*, D2437), and a magnetised condensing stack whose gauge coupling contains the rolling S (f = |m| S + |w| T) switches the racetrack on in the last fraction of an e-fold: at a kappa = 4 pi m / N = 2 (one flux unit, dual Coxeter 6-7 — v4's own group sizes) the size lands on s* = 3.275 with 2e-5 left over, nothing pushes the roll, n_s -0.0014 and r +7% (D2424, D2428, D2443). Open: (i) that flux on v4's stacks without chiral zero modes (D2426), (ii) the copy's literature home at order 3/2 (D2432). Earlier record follows. | stabiliser ≥ 5.7e12 GeV during inflation | v4 as built: 1.6e8 (fails). E6+E8 on the constant-coupling fold: 5e15 (after arrival at ρ). During the roll the plateau's flatness needs m₃/₂ ≪ H, E-type stacks cannot be present on the plateau (D2344), but ordinary stacks can: requirement = two unmagnetised condensing stacks of rank ≥ 9 on a size-20 cycle (D2317, D2344a) — allowed by geometry, blocked in v4 only by its rank budget; not shown to fit in one geometry with the Standard-Model branes. Locked test (D2361): the ordinary parents of the end-state stacks, (SO(10), SO(16)), hold the visible cycle during the roll at 3.1e14 GeV with the same shared ratio, but its barrier is only 0.69 of the inflation energy (marginal; passes for stabiliser strength ≥ 1.21, D2370); the dark cycle is not held at all (barrier 6e-7 of the inflation energy): FAIL — something else must hold it during the first use (D2370, D2370a); sizes would jump 14% and 33% at the hand-over, and a sudden jump releases 370–26,000 times the inflation energy: FAIL (D2362) — the stabiliser's coefficients must vary continuously with the rolling field; that function is not in hand |
| 13 | Control at g_s = 1.155 | **OPEN, candidate host** | a geometric (F-theory) description of the fold | exists for K3 (Dasgupta-Mukhi) and, in 4D N = 1, as the 'non-Higgsable' class (arXiv:1409.8295): SU(3) on a type IV brane, SU(2) on a type III brane, Standard-Model matter (3,2), 3, 2, 1 where they cross, E6 at the crossing — a candidate host (D2327); hypercharge, generations and our numbers not yet placed in it. At the weak-coupling end a published geometry has the same gauge group with ordinary branes, a massless hypercharge and the MSSM spectrum (arXiv:1708.09452, D2349); the two are members of one published deformation family of six SU(2)×SU(3) brane collisions, whose unique rigid member is the type III × type IV one, and whose matter includes the vector-like quark-doublet pair (arXiv:1905.05174, D2360) |
| 14 | Lepton sector: Koide, rungs 0/1/2 | **ASSUMED principle + 2 INPUTS** | m_τ = 1776.969 vs 1776.93 ± 0.09 | +0.43σ |
| 15 | Neutrino sector: TM1 at the i-image, fluxes (4,4,8) | **FITTED choices + assumed S4** | θ₁₂, δ_CP, Σm_ν, m_ββ, ordering | +1.03σ, −0.02σ, limits OK; ordering forward |
| 16 | Quark sector: one spurion |u| = 0.0266 | **FITTED**, no geometric home | CKM + masses | fits by construction |
| 17 | Soft terms: m₃/₂ = 2.6e5 GeV, wino 0.687 TeV, gluino 4.93 TeV, v/m_SUSY | **DERIVED chain from W₀ + 1 tuned INPUT** | collider limits; proton 1.6e35 yr | inside all limits |
| 18 | V_DE(φ): dark-energy field (2 dials: Λ's size and the start) — the SAME function as inflation, run in reverse at low height, ending at i (the Reverse Thread, D1626/D1638, published) | **Shape from the same function; heights INPUT; NO carrier among the fold's own moduli: sizes excluded (D1906b), the i-side shape U₃ pinned by the flux (D2377). Requirement: the second use needs its own torus — a dark-sector coupling or an open-string modulus on the dark stack, untouched by the bulk flux** | full CMB+BAO+SN likelihoods (on the PC) | thawing thread: +0.1 to −3.4 vs constant on Planck PR4, −5 to −7 on SPT/ACT; free two-parameter fit −11 to −12. By the lens the thread is field 2 at i and couples to the dark baryon only, not the wino (D2352); the PC code must be made two-component before a run. The tracker's proposed source (a condensing dark group) gives exponent > 2 against the fitted 0.62 ± 0.18: MISS (D2352). Candidate (D2332): dark-matter-coupled tracker field (literature: −12.4, coupling 0.054) — a dark-sector scalar, not a volume modulus; the PC run to test it is set up but not launched |
| 19 | Dark photon, portal scale M — mixing from strings with one end on the visible stack and one on the dark stack (mechanism: arXiv:0803.1449; D2366); fits our window only if those states are paired with splitting 3e-6–1e-3 | **INPUT window, mechanism named** | mixing 3e-9 … 8e-7 at 0.3-12.8 GeV | open per 2024 tables |

**Both branches fitted at once (D2339).** Best parameters: C = 9.0e-7 (n_s 0.9708, r 4.4e-4), threshold weight −3 from geometry (α_s 0.1175); χ² = 1.93 on seven two-sided rows with 11 dials, against 1.63 with 12 dials when the threshold is fitted.

**Scoreboard at this point.** Nine two-sided measurements: χ² = 3.4, all within 2σ, seven within 1σ. Seven one-sided limits satisfied. Twelve dials. Twelve forward predictions locked (D2268), none scored yet; a second forward lock for the v5.2 point (D2343: n_s 0.9698–0.9708, r 4.3–4.4e-4, α_s 0.1175 conditional) sits beside it.

## 3. Ready to test — the points that can fail

| Prediction | Value | Decided by |
|---|---|---|
| sin²θ₁₂ | 0.318 | JUNO |
| Neutrino ordering | normal | JUNO / DUNE |
| Σm_ν | 0.0588 eV | DESI DR3, Euclid |
| m_ββ | 1.6-3.8 meV | LEGEND-1000, nEXO |
| r | 4.6-5.4e-4 (flag, D2407/D2408: lower by 1–4% if the literature's joint function applies and the paired torus is one of v4's two large ones; 1.8–2.9e-4 only for a torus of volume 20–40, which the dictionary makes unlikely) | LiteBIRD, CMB-S4 |
| Running; running of running | −1.0e-3; −2.6e-5 | SO / CMB-S4 |
| Birefringence ratio reionisation/recombination | 0.997-0.999 | LiteBIRD |
| m_τ | 1776.969 MeV | Belle II |
| Wino | 0.687 TeV | HL-LHC, CTA |
| Dark matter | 12.8 GeV | LZ, XLZD |
| Proton lifetime | 1.6e35 yr | Hyper-K |
| Extra vector-like doublet pairs | 1 or 3 | collider / threshold |

## 4. Derivation order (what the loop works on, most load-bearing first)

1. Term 7 — origin of the potential (D-term / loop / non-supersymmetric source, since the F-term route is closed).
2. Term 12 with term 8 — holding the volume; a 4D embedding of the constant-coupling fold, or a heavy stabiliser on Branch A.
3. Term 13 — control at ρ.
4. Term 11 — the doublet-pair count from an actual spectrum.
5. Terms 15, 16 — S4 and the quark home.
6. Term 18 — a carrier for the dark-energy field.
7. Term 19 — the dark photon.
8. Terms 9, 10, 14, 17 inputs — try to remove dials.

**Flavour in the candidate host (D2329, a permit not a derivation):** renormalisable Yukawas are generated at the E6 crossing of the colour and weak branes (coupling ρ, Z3) — where v4 puts the charged leptons; the doublet-only neutrino mass term lives on the weak brane (coupling i, Z2) — where v4 puts the neutrinos. Quark spurion: candidate reading = small displacement from the E6 point.

The zoomed-out pattern guiding the order (D2319, pattern not evidence): each special point carries a ladder of gauge groups — at ρ: SU(3) → E6 → E8; at i: SU(2) → E7; SO(8) exists at any coupling (corrected D2328; assignments verified from the fibre table). Colour and the weak force sit on the bottom rungs, the hidden stabiliser on the top of the ρ ladder, v4's ranks 6 and 12 on the middle rungs.

## 5. The lens: two fields and the lattice that runs through infinity (D2350)

One tile of the lattice has three special points; everything in the table above sorts under one of them or at a junction.

| | Point at infinity (weak coupling) | i — field 2 | ρ — field 1 |
|---|---|---|---|
| Branes | ordinary stacks | weak force SU(2); E7 | colour SU(3); E6; E8 |
| The potential | plateau | zero, lopsided (mass ratio 19.5) | zero, round |
| Inflation | happens here | 69% of all paths end here | our path ends here |
| Matter | — | neutrinos | charged leptons |
| Quarks and the α_s shift | — | at the meeting of the two fields | (same) |
| Volume stabiliser | rank ≥ 9 stacks needed | E7 unused | E6 + E8 |
| Dark sector | — | the dark-energy thread ends here (our own framework, U24; corrected D2350a); dark cycle held by (E7, E8) | — |

"A then B" is the roll from the point at infinity to ρ, with the branes changing type on the way. Every open structural row sits at a junction between columns. The two fields are the inflaton (ends at ρ, early universe) and the thread (ends at i, late universe) — the same map as our outward framework (U22′, U24), now read inward. Test (D2351, locked): with one shared coefficient ratio (≈190), (E6, E8) holds the visible cycle and (E7, E8) the dark cycle at v4's sizes within 2.5%, both heavy; it is the only one of 36 assignments that works (p = 0.028; headline not blind; end state only).

**The layered scalar joins here (D2353, D2354).** The layers Danny's model stacks outward are the scalar's modes toward the point at infinity; the strength at which a tower switches on equals the lattice's spectral edge 1/4 (locked test PASS, agreement 3e-9 — an identity between equations). The two knots select the allowed layer ratios: 1.93, 1.68, 1.58, 1.55 (in mass-squared; literature frequencies). Our potential's function sits below the edge; the layers sit above it. Not shown: that the 4D tower is this field-space spectrum; any observable carrying the ratio.

**Which predictions are distinctive (D2358).** Only three differ measurably from the nearest standard models: r = 4.4e-4 (plateau models of the Starobinsky type give 3–5e-3), the 12.8 GeV dark-matter state, and the 0.687 TeV wino share. The rest (θ₁₂, Σm_ν, m_ββ, running, thawing dark energy, proton lifetime) are shared with wider classes. Nearest-model values are from memory.

## 6. The whole on one page (28 Nov, 16:20 — written at Danny's request; every line carries its standing)

**In words.** There is one source: the point at infinity of a lattice. One function lives on that lattice. It is used twice, in opposite directions. Used forward at the top of the energy scale it is inflation, and it stops at the knot ρ. Used in reverse at the bottom it is the dark energy acting now, and it is heading for the other knot, i. Each use has its own cycle, its own ladder of forces ending in E6 or E7 under a shared E8, its own leptons (charged at ρ, neutrinos at i) and its own dark matter (the wino share, the 12.8 GeV state). Everything at a knot has an ordinary parent at infinity; nothing jumps on the way. The layered scalar is the same function's family of standing patterns. The stabiliser is the container: it pins the sizes of the six folded dimensions. The observer is a position on the second use: "you are here".

**As a history (D2366).** source at infinity → S rolls forward, stops at ρ → heat, matter → φ runs the same function in reverse → now. One path, two ends; the only hand-set numbers sit at the ends (the heights at the start, the position at the end). The outward tail never has to be caught: it sums to about 1% and the rest is a bounded remainder.

**Run backwards on the simplest piece (D2368, locked).** Starting profile at the source, one condition at the knot i, nothing else: the chain gives the plateau's form with coefficient 8.0 in the fine limit (exact: 7.2983, so 9.6% from the backbone alone) and 9.05 at the package's ratio 1.6 — FAIL at the 15% tolerance (one direction only). **On one whole torus (D2369, locked, PASS):** the same backward run with both directions of ONE torus and only its own symmetry gives 7.298308147311 (exact 7.298308147308) with no number put in; the two knots alone, with a single pattern, give 7.3079 (0.13%). Nothing from the other tori enters.

**In one line.**

    V  =  V_top · F(S)   +   V_Λ · F(φ)   +   V_hold(T ; coefficients on the same lattice)

    F(·) = (4/9) y² |∇ ln E(·, 3/2)|² · [1 + C (E − E(ρ))]        S: runs forward, stops at ρ        φ: runs in reverse, ends at i

**Standing of each piece.**

| Piece | Standing |
|---|---|
| The lattice, its two knots, the function E and its zeros | derived / computed (terms 1–4) |
| F as the form of the potential | **assumed** — but the function inside it is forced by one torus, its symmetry and the source power 3/2 (D2369); the 3/2 is the literature's power for the coupling's leading correction (D2372); by a lemma (D2373) any scale-free potential with at most two traced derivatives is a function Φ(u) of u = y²|∇ ln E|² alone; what stays assumed is Φ linear near the knots ("the knots are ordinary massive resting points"); r and the n_s–N relation do NOT depend on that choice (corrected D2373a: the plateau coefficient drops out of r, D1588) |
| First use: inflation, stops at ρ | computed; n_s fitted with one tilt; r = 4.4e-4 predicted |
| Second use: the Reverse Thread | computed and published; level with a constant on Planck PR4, ahead on SPT/ACT; weakest measured part |
| V_top, V_Λ | inputs |
| Where φ is today | tuned 1 in 100; Danny's reading: the observer's position (interpretation) |
| Two cycles from one ratio; E6/E7 under E8 | locked test passed, unique among 36 (p ≈ 0.03); end state only |
| Parents at infinity → children at the knots | published for colour and weak (one deformation family); assumed for the hidden stacks |
| V_hold during the roll | racetrack version: visible marginal, dark not held, sudden hand-over FAILS. Same-function version (Danny's postulate, D2394): PASS — held for every strength tried, hand-over continuous; size-scale mismatch with v4 open. Literature's joint function: as it stands FAIL (runs away, D2399–D2400); with a chosen frame factor CONDITIONAL — resting point at the knots, continuous valley, barrier very thin on the plateau (D2402); roll from the plateau FAILS — outward (D2403); 'our potential along the valley' withdrawn (D2402a) |
| Forces: α_s shift from the one pair charged under both fields | 0.1175 (−0.54σ), conditional |
| Layers = standing patterns above the lattice's edge | identity checked (3e-9); as 4D physics not shown; coupling tension with the handed package |
| Fit to data | χ² 1.93 on seven two-sided rows with 11 dials; all seven limits met — consistency, not evidence |
| What could count as evidence | r, the 12.8 GeV state, the 0.687 TeV wino share |

## 7. From now back to the single string (D2378)

The function is a sum over single strings, one per lattice point: E(S, 3/2) = Σ y^{3/2}/|m + nS|³ (checked: 1.6e-7 after one logged rerun). The source profile is the fundamental string alone; the knots are where strings tie — three at ρ, two at i.

| Level, from now inward | What it is | Standing |
|---|---|---|
| 0 Now | the observer: a position on the second use | marker (interpretation); tuned 1 in 100 |
| 1 Second use | dark energy: the function in reverse, toward i | computed and published; **no carrier** |
| 2 Matter and forces | what sits at the knots and at the crossings | fitted / conditional |
| 3 Heat | the first use ends at ρ and reheats | computed |
| 4 First use | inflation: the roll along one torus from the source | computed; r predicted |
| 5 The energy | V = Φ(u) | lemma + one regularity condition (knots are ordinary massive resting points); r independent of it |
| 6 The function | forced by the source profile, one torus, two knots | demonstrated |
| 7 The lattice | all strings at once | identity |
| 8 The single string | one lattice point; at the source, the fundamental string alone | identity |
| Container | the sizes held around all of it | racetracks fail during the first use; **candidate that passes (D2394, locked): the same function on the size's own lattice** — no runaway at any strength, heavy for strength ≥ 0.1 of the inflation height, continuous hand-over; a postulate; holds sizes at order one, not v4's 20 and 40 |

## 8. The same-function container: what is shown, what the fits need, what is being derived (D2394, D2395)

- **Shown (locked):** with the same function on the size's own lattice the size cannot run away at any strength; it is heavy during inflation for strengths ≥ 0.1 of the inflation height; the hand-over at the end of inflation is continuous.
- **Container lemma (locked, ours):** this works unconditionally only for the source power 3/2. For power 2 it needs a minimum strength (0.19); for 5/2 it fails far out. So the one number 3/2 shapes the plateau, sets r, and closes the container.
- **Fits:** inflation, neutrinos, leptons, dark matter and the forward lock are untouched. The size ends at its knot (≈ 1) instead of 20 — and that MISSES the unified gauge coupling by a factor 2–3 (D2411; the earlier '1/28' here was a misreading, corrected).
- **Postulate, not derived:** that the size's potential is this function. The member the literature attaches to a torus (power 1, the threshold function) is only a conditional container: it overshoots its plateau and holds the size only for strengths ≳ 0.1–1 of the inflation height (D2396).
- **Literature home (D2397):** in eight dimensions (one torus) the exact correction is ONE 3/2 function on a rank-three lattice that holds the coupling and the torus's size together; the shape carries the power-1 member. So the size does carry 3/2 — jointly with the coupling, not on a lattice of its own. By analogy for our fold.
- **Rank-three test (D2398, locked, CONDITIONAL):** the joint function gives the size a resting point with positive mass at both knots (no added term), but on the plateau the size direction is 20–75× steeper than the coupling direction: a two-field roll. The single-field r and n_s are not carried over to it. It also brings one scheme constant c (needs c > −3.67).
- **Two-field roll (D2399, locked, FAIL):** with the size free the roll does not end at a knot — coupling and size run out together onto a second, lower plateau (level 1/3) and keep going (r 1.0e-3, n_s 1.02 there). Control with the size frozen: r 4.2e-4, n_s 0.959. So the joint function alone does not contain the size during the roll; the separate-copy postulate (D2394) does but has no literature home.
- **Basin map (D2400, locked, NARROW):** a resting point is reached only from y ≤ 2.5 with the size within about one unit of its resting value (10 of 45 starts); everything from y ≥ 4 runs away. Inflation starts near y = 54–60.
- **Why the lower level is 1/3 (D2401, argument):** in the large-size corner the joint function is our single-field potential plus a constant 1/3, and the size feels no leading force. The 1/3 would be removed by the volume factor that converts to four-dimensional units, which was not included in D2398–D2400 — to be tested next.
- **Frame-factor test (D2402, locked, CONDITIONAL):** 'our potential + 1/3' confirmed to 1% in the large-size corner. With the factor ν^(1/2) (chosen, not derived) the energy vanishes at both knots at a finite size (t0 = −0.74; barrier 8% of the inflation height toward large size, wall 3.2 toward small), a valley runs continuously from the plateau to the knot. The scheme constant c sets the size. CORRECTED (D2402a): the potential along the valley is NOT exactly our single-field one — that was asserted, not computed. Locked roll from y = 60 in the valley (D2403): FAIL — the field rolls outward; the finite-size terms put a hump in the plateau inside y = 60. Size mass (D2405): heavy at the knots (≈11) and for y ≤ 2, very light on the plateau.
- **What the factor is (D2404, by hand):** ν^(−1/2) is the torus's volume in ten-dimensional Einstein units, so the frame-factored function is the joint function PER UNIT VOLUME — E(S,3/2) plus finite-size corrections. The power 1/2 is therefore fixed; what stays assumed is that the energy is built from the per-volume function. The constant c enters as c/volume and does not touch the inflation potential.
- **Valley potential, computed (D2406, locked, NO ROOM):** with the per-volume function the valley potential has a hump at y = 3.8 (height 1.18) and only 7 e-folds inside it; it differs from our potential by up to 0.72 where the size is order one. The joint function returns our potential only when the torus is large (1% at volume 400), but left to itself it parks the torus at volume 1.5–3. So the size must be held by something other than this function.
- **Finite-size shift (D2407, locked, LARGE):** size held from outside at volume V; the joint function's finite-size terms lower r by about 11/V of itself and n_s by about 0.1/V: V = 400 → −3.6% in r; V = 40 → −28% (r 2.9e-4, n_s −0.002); V = 20 → −54% (r 1.8e-4, n_s −0.007); V = 5 → fewer than 50 e-folds. The separate-copy container has no such shift, so r discriminates between the two pictures. The forward lock D2343 is unchanged; this is a flag beside it. The dictionary between v4's cycle sizes and V is not worked out.
- **Dictionary (D2408, by hand):** torus area = sqrt(T_j T_k / T_i); v4 fixes only two of the three cycles. If all three are alike (20–40) the tori have volume 3–6 and inflation does not fit; with the record's own total volume 1e4–3e5 two tori are large (r lower by only 1–4%) and the third is far below the string length. Open: which torus pairs with the coupling; what the very small one does.
- **Small torus (D2409, locked, NO PLATEAU):** with the size frozen at volume 1 or below the coupling sees no plateau inside y = 300 (the potential is pushed outward; at 0.015 it is a tiny power law). So the torus paired with the coupling must be one of v4's two large ones. 
- **Do the tori add? (D2410, literature):** no — in the maximal case the correction is ONE function on the whole space (E7 in four dimensions; arXiv:1004.0163), whose ten- and eight-dimensional members are the functions we have used (eigenvalue 3/4 and the pole both match our record). The four-dimensional member cannot be computed here; v4's very small third torus leaves the finite-size shift of r OPEN (a few percent if only the large tori matter).
- **Gauge coupling under the separate-copy container (D2411, by hand):** during inflation the resting size is set by the strength (h ≈ 0.1 puts it at v4's value and heavy), so the old 'size mismatch' was a dial. But after inflation the push is gone and the size relaxes to its knot: 1/α(unified) = 8.7–13.8 against the 27.94 v4 fits — a MISS by a factor 2–3. Each candidate now fails in a different place: racetracks during the roll, the separate copy at the end. Requirement for term 12: one object that holds the size at about 20 both while the coupling rolls and after it stops. (Corrects my D2395 line 'unified coupling 1/28' — a misreading of the record.)
- **Being derived next:** nothing further on the container without a new idea; back to the other open rows (a home for the second use; the layers as 4D physics); the uniqueness argument for the size's own space; the refit; both sizes with the coupling rolling through the hand-over.
