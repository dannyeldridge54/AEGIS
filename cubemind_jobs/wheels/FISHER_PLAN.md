# UFE engine plan of record (complete sheet, 2026-12-01 08:15 CT)

## 1. Goal
Get the real physics: a theory where the host geometry plus a few chord numbers (W0, g_s, p) produce the observables. Every fitted number stays visible as a gap.

**The honest limit:** no framework derives physics. The machine shows exactly which numbers the theory still has to supply, and it tests each new formula in seconds.

## 2. Standing rules (Danny, 2026-12-01)
- **R1** Code: find the best way first (fastest, cleanest, every speedup, the whole machine), not the most convenient.
- **R2** Cast the biggest net: attack all open pieces together as one system.
- **R3** Before every message, recheck the plan and repeat until a pass finds nothing new.
- **R4** No message until every section and every check is on this sheet and saved. Right before messaging, stop and confirm it.
- **R5** Lock a prereg (+ .sha256) before scoring anything predictive. Deviations go to *_DEVIATIONS.md.
- **R6** Push to cloud-C58-C60 with the attribution lines. Never publish to Zenodo. Never type passwords.
- **R7** Keep cost low and integrity high. Use agents only for parallel work, on sonnet, with tight scopes.

## 3. Where things stand (08:15 CT)

**Leading candidate: quiver_onehost_lbu.**
- Host a723d5aa1c7b:x2, dP3 quiver.
- Loop blow-up inflaton (2403.04831).
- Winding-scale running (C264); U10 axion branching (C265); AD cutoff from 1207.2771 (C267); one-light cores (C268).
- Master point: W0 10, g_s 0.121, p 0.735, Vol about 4.2e4.
- Result: 3 EDGE, 0 OUT (score 12).
  - **O3 poles:** the O3 count was never computed.
  - **LVS barrier:** about 5× over.
  - **Rolling DE:** phantom crossing.

**The other candidates:** one-host 6 not IN, blow-up 8, mirror 13. Mirror retirement is Danny's decision.

**The pinch engine** (C272–C277) reached a fixed point in 3 passes with no further improvement.
- Dead knobs are frozen per candidate.
- Solid locks on lbu: τ_Y, q_up, q_down, q_lepton, M_N2, M_N3, ν_CP.

**Inventory**
- 44 fitted dials.
- Of the 120 lights on lbu, 59 have no knob upstream, and 56 of those are IN.
- Flavour: 17 knobs for 15 anchors, so it is not derived (G48). The best fermion model, M5, uses 15 parameters and gets χ² 181.
- The Giudice–Masiero Z is fitted at 6.4; its natural value is about 1.

**Open engineering**
- **C278 fix, written but not yet verified:** frozen knobs keep their box, and the fitters skip them. The dupes and metronome KeyError crashes need a verification run.
- The O3-count worker was stopped from outside; do not restart it unless Danny asks.
- Tracks are running under the machine lock (C277).
- The supervisor restart is scheduled for 08:35. It must not kill a running build: it waits while cloud_runs/MACHINE_LOCK has a live holder, as well as while a composer is running.
- The 10:00 self-balancing task is scheduled; it builds on this sheet.
- One stale loop-tick timer can't be deleted here (Danny may delete it).

## 4. Section-by-section plan (every section, with its check)

### Physics, centre outward

| # | Section | Not solid | Action | Check |
|---|---|---|---|---|
| 0 | Host geometry | O3 count unknown; h21− only estimated | Geometry engine: exact h21+/−, O3 count by Lefschetz AND a direct count | Both counts agree; h11± matches the ring's h11m |
| 1 | String centre (W0, g_s, p) | m32 prefactor convention open; W0 window differs between U37 (1e-3 to 1e2) and U9w (0.1 to 100) | Lock one m32 convention and one W0 window; Fisher errors; Schur centre | Prereg; scales control; a two-way m32; one W0 window used by both units |
| 2 | Scales (M_s, M_X, m32, H, T_rh) | winding-scale O(1) normalisation | Pin it from 0901.4350's threshold formula | Prereg; control_mx in controls.py |
| 3 | Gauge running | τ_Y is a knob (pinched 0.6%) | Derive τ_Y from the D7 cycle volume on the host (G33) | Derived τ_Y falls inside the pinched window [80.8, 85.4] |
| 4 | Inflation (loop blow-up) | A_s assumed; barrier EDGE about 5× (G49/G50) | A_s from the full LVS prefactor; exact barrier depth H_b = m32·√(c/3V) | Prereg; control for n_s = 1 − 5/(4N*) and r; barrier recorded as a wall if still above |
| 5 | Reheating / moduli | Z fitted at 6.4 | Derive Z from the Kähler potential; natural prior on Z | If Z ≈ 1, ΔN_eff reopens: report it either way |
| 6 | BBN | ⁷Li knob | Declared nuisance (the known lithium problem) | Tagged in the knob taxonomy |
| 7 | Asymmetry (AD) | O(1) normalisation; CP-phase knob (G24) | Settled by section 2; CP phase as a uniform nuisance | Verdict reported as "unsettled" if it flips within the O(1) range |
| 8 | Flavour (17 knobs) | not derived (G48) | Fisher count of the pinned directions; test q powers from the cycle geometry | Derived q inside the solid windows (q_up 1.096–1.104, q_down 0.650–0.654, q_lep 0.748–0.774) |
| 9 | Neutrinos | μ of the inverse seesaw | Tie μ to m32/√V | Predicted M_N3 inside its window [8.08e12, 8.87e12] |
| 10 | Higgs / EWSB / SUSY | knob_EWSB dead | Frozen (done); tan β and stability stay as tests | Lights stay IN with the knob frozen |
| 11 | Dark sector (mirror atoms, cores) | several dark knobs (G65) | Tie the dark couplings to the mirror symmetry (one mismatch parameter) | Fewer knobs and cores still IN |
| 12 | Dark energy (thread) | phantom; w0/wa knobs (gap table: 'axion dark energy' mechanism, no G-number) | First test whether the crossing survives the SN-sample change (DESY5 recalibration 2511.07517; 2605.13546). Then the DE–DM coupling test (2611.12792, β ≥ 0.05), with β from the thread's effect on the dark masses | Prereg; scalar_axion light; clock/EP bounds (baryons uncoupled); the field excursion (~1 M_P for the coupled route) against the swampland distance conjecture |
| 13 | Late universe (S8, growth, drift, GW) | S8 and birefringence knobs | Fisher degeneracy with DE; merge if degenerate | Eigenvector overlap reported |
| 14 | Rare processes (proton, EDM, n–n̄) | none | Forecast bands + kill criteria | Preregistered kill values |

### Engine

| Section | Action | Check |
|---|---|---|
| Lights → residuals | Margin rewriter (AST over the exec'd board), light kinds, residuals by registry key | Every margin's sign matches its light on all candidates; coverage report |
| Fitting | Jacobian (two step sizes), Fisher, LM fit, profile likelihoods | Toy-board positive control recovers known parameters (E21) |
| Solid-lock (Danny 07:57: breathe both ways, simplify what is solid) | A dial whose in-walls and out-walls agree (window ≤ 2% of box, stable two passes) is locked; it reopens when code, data or the string centre change (C274/C276). Fisher later replaces the window test with the stiff-direction test | Lock list in PINCH_STATE; reopen events logged |
| Theory vs fit | Three layers (inputs / derived / knobs); ledger tooth; Schur centre | The ledger tooth fails if the fitted share rises without a log entry |
| Validation | Leave-one-sector-out | A sector predicted IN without its own data counts as a prediction |
| Statistics | Global χ²/dof p-value; expected EDGE count; preregistered thresholds | Thresholds locked before the first run |
| Candidates | Evidence (Laplace) + AIC/BIC + ledger count | Reported together |
| Controls | [DONE 09:10] Added c_scales (C250 + C264), c_loopinfl (C266: direct slow-roll on the potential matches n_s to 3e-6 and r to 3e-4) and c_adcut (C267: two-way identity + branch wired). 37/37 PASS. **New small field gap:** the loop-inflaton n_s formula counts e-folds from φ = 0, but inflation ends at \|η\| = 1, about 0.62 e-folds earlier. The correction is Δn_s ≈ +3e-4, a tenth of σ(n_s); it needs a prereg before the model changes | controls.py all PASS |
| Data | Registry freshness check before each refit; covariances where available | Data-freshness tooth |
| Speed | Machine lock (done); J columns cached by unit version. Compiled inflaton ODE: not bit-identical (about 1e-12), so it needs its own prereg. JAX and emulators later | Timing knots in the report; the compiled ODE matches the old one to 1e-10 before adoption |
| Automation | Time boxes and no-progress exits on every loop; never auto-bless regress drift; rotate scan outputs | A re-bless needs a written reason |
| Source of truth | SYSTEM_MAP.json: dials and lights with kinds, J edges, windows, locks, ledger | One schema, read by every component |
| Interface | The 10:00 click-through page reads SYSTEM_MAP.json | Opens, shows the tree and its edges |
| Balancing (Danny's three directions) | **Top-down:** centre-out filtration (C273) + Schur centre. **Bottom-up:** data → residuals → the knobs that hold them (J columns). **Side to side:** J eigenvectors (sectors sharing directions). **Compress/expand:** the pinch + LM loop to a fixed point | The fixed point is reached, with every direction's change logged |
| Reporting | Every step appends to CLOUD_DERIVATION_LOG; the auto tracks refresh the UFE_DERIVATION write-ups; MODEL_CARD is updated when a gap's status changes; the gap list (gaptable) is linked to these sections | The log entry exists for each C-number |

## 4a. Field gap register (from the engine's own gap table, GAPS_quiver_onehost_lbu.md, 08:20 CT)
Every open goalpost, every knob-held wall, every assumption and target, and every observable the field does not test yet. Each one maps to a section in 4 and has a check.

### Open goalposts (29)
| G | What | Lights | Section | Action / check |
|---|---|---|---|---|
| G01 | 3 families, no exotics | U30 PS_to_SM_library | 0 | Geometry engine: chiral index on the host quiver; check = 3 families, 0 exotics |
| G02 | PS → SM breaking curve | U27 PS_vectorlike | 3 | A PS-free dP3 route (one-host) makes it moot; mark not-applicable for dP3 candidates; check = applies-table |
| G04 | gauge couplings / g_s | U27 v6_fS, U31 PS_coupling_match | 2–3 | Winding running (C264) + τ_Y derivation; check = sin²θ_W and α_MZ IN without knobs |
| G05 | volume balance | U35 volume_balance | 1 | Fisher Schur centre on Vol; check = the light IN at the island |
| G06 | inflation n_s, r (fibre branch) | U37 fibre_ns, fibre_r | 4 | Superseded by the loop inflaton on lbu; keep the fibre lens as a reference only |
| G08 | radiative EWSB at the weak scale | U38 radiative_EWSB | 10 | Derive the soft-term sign (G44) from sequestering; check = the light IN with knob_EWSB frozen |
| G09 | neutrino masses | U34 neutrino_mass, U40 nu_inverse | 9 | μ = m32/√V tie; check = M_N3 inside its window |
| G10 | θ12 | U4 theta12 | 8–9 | Fermion model or knob; check = the pull |
| G11 | DM identity + abundance | U33, U34, U31 | 11 | Mirror dark baryons: abundance from the asymmetry ratio; check = Ω_DM/Ω_b IN |
| G12 / G24 | matter asymmetry η_B | U36, U41 | 7 | AD at 1207.2771 normalisation + the O(1) nuisance; check = unsettled vs IN reported honestly |
| G13 / G26 | explicit flux W0 in 10–100 at g_s 0.12 | U36 W0_explicit | 1 | Geometry engine: a flux vacuum search on the host (or accept as input); check = an explicit W0 inside the island 8–12 |
| G14 | thread static after inflation | U37 fibre_visible | 12 | Thread dynamics; check = the light |
| G15 | birefringence | U36 birefringence (knob_beta) | 12–13 | Rolling axion; tie β to the thread (c ≈ 18); check = the knob replaced |
| G16 / G30 | dark energy evolution, DE from the geometry | U18, U50, U62 | 12 | SN-sample robustness + the DE–DM coupling test; check = U18/U62 pulls |
| G19 | PS leptoquarks K_L → μe | U32 KL_mue | 14 | Bound only; forecast band |
| G20 | monopoles, strings, proton, EP, clocks | U28, U36, U23, U40 | 14 | Bounds; forecast bands + kill criteria |
| G21 / G32 / G48 / G49 | flavour hierarchy; the dP3 superpotential → Yukawas; quartic source; leptons | U42 | 8 | Geometry engine: Yukawa textures from the 18-field superpotential at the island; check = derived q and ε inside their solid windows |
| G22 | lensing S8 vs DES | U48 lensing_S8_DES (knob_S8) | 13 | Dark-wall suppression; Fisher degeneracy with DE; check = the pull |
| G23 / G58 | lithium-7 | U44 Li7 (knob_Li7) | 6 | Declared nuisance (the universal Li problem) |
| G25 | PS field Hubble mass c_H > 0 | U29 breaking_during_inflation | 4 | Assumption dial c_H → derive from the Kähler potential; check = the light |
| G27 | dark wall from geometry | U48 extra_radiation (knob_branch) | 11 | Second dP point geometry; check = knob_branch replaced |
| G33 | unification without PS (τ_Y) | U31, U28, U53, U56 | 3 | τ_Y from the D7 cycle; check = inside [80.8, 85.4] |
| G44 | soft-term sign for radiative EWSB | U38 | 10 | See G08 |
| G45 | vacuum energy Ω_Λ | U44 dark_energy_Omega_Lambda (knob_OmegaL) | 12 | The cosmological-constant problem: declared input (not derivable here); the LVS uplift is recorded as the mechanism, with the de Sitter conjecture noted as a theory risk |
| G57 | neutron lifetime beam vs bottle | U43 (knob_n_dark) | 11 | Dark-neutron branch; check = both lifetimes |
| G61 | hidden-sector scale | U22 hidden_EFT (knob_hid) | 11 | Gaugino condensate scale from the hidden D7 stack: Λ = M_P (W0/V²)^{1/3}; check = knob_hid → 1 |
| G63 | Giudice–Masiero Z | U60, U48 | 5 | Derive Z from the Kähler potential; natural prior |
| — | sound-ruler drift; dark radiation ↔ ruler ↔ drift ↔ H0 (unclassified) | U58 drift, U59 coupled (knob_w0, knob_wa) | 12–13 | Tie to the DE thread and the axion-DR Z (one physics, not two dials); give U59 a gap kind; check = both lights IN without separate knobs |
| G64 | magnetogenesis at a flip | U61 IGMF (knob_B) | 13 | Mechanism or declared input; check = IGMF bound |
| G65 | cores (dark plasma) | U57 | 11 | Mirror-tied dark couplings + dark photon mass (knob_mgD) |

### Assumption dials (5) → theory nuisances, each preregistered with a range and a source
beta_calibrated, cS, c_H, c_tree, rho_w.

### Targets (3) → stay as targets
- **KL_bound.**
- **N_star:** now derived on lbu.
- **vol_balance_max.**

### Registry flagged "older than 2025-06" (3)
- **A_s (Planck 2018):** still the current Planck value. Re-check against ACT DR6 + Planck PR4 and refresh the date.
- **fibre_ns_benchmark, fibre_Ne_benchmark:** literature constants, not data. Tag them as constants so the freshness tooth skips them.

### Observables the field does not test yet (coverage audit, 08:22 CT) → new units, one prereg (C279), data with sources

| # | Observable | Why it matters here | Unit to add | Data to source |
|---|---|---|---|---|
| O1 | Electroweak precision: M_W, S, T | heavy PS / SUSY states, the quiver Higgs sector | U66 EW precision | PDG 2025 M_W (with the CDF tension noted), S/T fit |
| O2 | FCNC: B_s → μμ, b → sγ, ε_K | flavour knobs + sequestered soft terms | U67 FCNC | LHCb/CMS B_s→μμ BR, HFLAV b→sγ, ε_K (PDG) |
| O3 | DM direct detection | mirror dark baryons via the Higgs/photon portals | U68 direct detection | LZ 2024/2025 spin-independent limit vs mass |
| O4 | DM indirect detection | dark-atom annihilation/decay, dark photon | U69 indirect | Fermi-LAT dSph limits; CMB energy injection (Planck p_ann) |
| O5 | Stellar cooling / SN1987A | the closed-string QCD axion (f_a ~ M_s), dark photons | U70 stellar | SN1987A f_a bound, red-giant/HB g_aγ, dark-photon cooling |
| O6 | Reionization optical depth τ | late-time energy injection | U71 τ | Planck 2018 τ = 0.054 ± 0.007 (+ newer) |
| O7 | Lyman-α forest | small-scale suppression by the dark wall (DAO), S8 | U72 Lyα | the Lyα bound on a suppression scale (WDM-equivalent mass) |
| O8 | Black-hole superradiance | QCD axion with f_a ~ 1e15 GeV (m_a ~ 6e-9 eV), thread axion | U73 superradiance | the excluded f_a / m_a ranges from stellar and supermassive BH spins |
| O9 | Direct neutrino mass (KATRIN m_β) | the inverse-seesaw spectrum (U40) | U74 m_β | KATRIN latest bound (2024/2025) |
| O10 | Higgs couplings (LHC κ fits) | high-scale SUSY + quiver Higgs: should be SM-like; test, not assume | U75 Higgs couplings | ATLAS/CMS combined κ values |

**Status (09:00 CT): 9 of 10 scored, all with a prereg, a control, sourced data, and teeth PASS. Controls 34/34.**

| # | Unit | Prereg | Result (lbu / one-host / blow-up / mirror) |
|---|---|---|---|
| O1 | U66 S,T + M_W | C279, C285 | IN on all four (χ²_ST 0.52; M_W pull −0.56) |
| O2 | U67 b→sγ + B_s→μμ | C282, C285 | IN on all four (pulls 0.21, +1.02); ε_K has no single SM number (not scored) |
| O3 | U68 dark-ion direct detection | C283 | IN on all four. New tightest ceiling on the photon lace eps_D: lbu 1.3e-10; **blow-up 1.8e-12, headroom 1.8×** |
| O4 | indirect detection | context only | Planck p_ann registered. Pending: the residual symmetric fraction of the asymmetric dark baryons and f_eff via the photon lace |
| O5 | U70 stellar / SN1987A | C279 | IN on all four (f_a about 2e15 GeV) |
| O6 | τ_reion | already context (C189) | The audit had missed it. τ_reio was re-checked against PDG 2026 |
| O7 | U72 Lyman-α reach | C284 | IN on lbu, one-host and mirror (k_D 2e5–1e6 Mpc⁻¹). **EDGE on the blow-up** (dark recombination at 19 keV, k_D 172 Mpc⁻¹): needs the full DAO → Lyman-α mapping |
| O8 | U73 superradiance | C279 | IN on all four (f_a 150× below the band) |
| O9 | U74 KATRIN | C279 | IN on all four |
| O10 | U75 Higgs κ | C282 | IN on all four (χ² 1.90/8, p 0.98; ATLAS 2608.07332) |

**Every new unit was checked for:**
- a prereg (C279) locked before scoring;
- a control (published benchmark reproduced);
- registry entries with source and date;
- teeth T2 and T3 pass.

## 4b. Standing checks (run on every pass, by the auto tracks and before every commit)
- **controls.py.** Every positive control must PASS (29 now, 33 after step 3).
- **teeth.py.** T1 controls, T2 wiring, T3 rules, T4 votes, T5 gates, T6 numbers, T7 field, T8 mirror (work copy = repo), T9 drift, T10 swallowed code. Any FAIL holds verdicts.
- **regress.py.** The drift check; a re-bless needs a written reason (never automatic).
- **gates.py.** Gate cards are rebuilt for every candidate after any light change.
- **Preregs.** A .sha256 next to each; deviations in *_DEVIATIONS.md.
- **ast.parse and swallow_guard** after every edit; a two-way check for every new formula.

## 5. Cross-cutting items
1. **Mirror and one-host as one family.** They are two sides of one point on the volume ladder, so give them one parametrisation.
2. **Theory O(1) factors as nuisances** (winding normalisation, barrier depth, A_s prefactor). A verdict that flips inside a range is reported as unsettled.
3. **Two-way computation of every derived quantity**: M_s from the volume and from the running; T_rh by two decay routes. Disagreement is caught automatically.
4. **Convention and units linter.** Constants live in single helpers (as scales.py does), and a tooth fails any formula rebuilt by hand.
5. **Experiment design.** Fisher forecasts for LiteBIRD, CMB-S4, DESI DR3, JUNO and Hyper-K: which measurement decides it, and when.
6. **Host robustness.** Run the pipeline on other hosts from the CY library. Is the island generic or special?
7. **Adversarial referee**, rotating through the units on a schedule. Every unit carries its source paper and equation.
8. **Blind runs.** New data is locked behind its prereg.
9. **Literature watch.** A scheduled arXiv check against the open gap list.
10. **Reproducible claims.** Each result carries its commit, prereg hash and data hash.
11. **Observable coverage audit** against PDG and the cosmology probes: CMB lensing, Lyman-α, isocurvature, spectral distortions, neutron-star cooling, gravity tests.
12. **Knob taxonomy**:
    - geometry stand-in: computed, never fitted;
    - theory nuisance;
    - phenomenological fit;
    - dead.

    The pinch sort routes stand-in-only walls to a needs-geometry list.
13. **Dead detection** needs the box-end census AND the local Jacobian slope to agree.
14. **Kill criteria** for every forecast.

## 6. Build order (each step has its exit check)

**Status 09:10 CT:** steps 2–4 and 7–8 are now done inside THE SIEVE (SIEVE_DESIGN.md sections 2 and 4):
- the residual rewriter;
- Jacobian, Fisher, the toy control and the 4 controls;
- LM fit, Schur and global goodness of fit;
- the knob taxonomy, ledger and needs-geometry split;
- one automatic runner and SYSTEM_MAP.json.

Steps 5 and 6 are not done: leave-one-sector-out, and priors/evidence (Laplace evidence exists per rail in the intake) plus kill criteria with verified experiment σ. Step 1 (geometry engine) is still open; the O3 worker stays stopped unless Danny asks.
0. **SYSTEM_MAP.json schema; Fisher-threshold prereg; kill-criteria template; verify and commit C278; registry date fixes (A_s re-check; fibre benchmarks tagged as constants).**
   - Exit: the schema is committed; the prereg is hashed; metronome and dupes run clean; C278 is committed with that evidence; the freshness list is empty.
1. **Geometry engine, plus the physics batch in parallel** (barrier depth, A_s, DE–DM coupling; one prereg; agent + main under the lock).
   - Geometry jobs from the register: h21± and the O3 count (G-none); the chiral index / 3 families (G01); a flux-vacuum W0 (G13/G26); Yukawa textures from the 18-field superpotential (G21/G32/G48/G49); τ_Y from the D7 cycle (G33); dark-wall geometry at the second dP point (G27); the hidden-condensate scale (G61).
   - Exit: exact h21±; O3 count agreeing two ways; each geometry number compared to its pinched window; batch results scored against its prereg.
1b. **[DONE 09:00 except O4] Coverage units O1–O10** (EW precision, FCNC, direct detection, indirect detection, stellar cooling, τ_reion, Lyman-α, BH superradiance, KATRIN m_β, Higgs couplings): prereg C279 first; data sourced with dates; a published-benchmark control each.
   - Exit: 10 units on the board; controls PASS; T2/T3 PASS; results scored against C279.
   - Risk: the host polytope may be missing. Fallback: Kreuzer–Skarke via pip or GitHub; report if unavailable.
2. **Margin rewriter + light kinds + residuals by registry key + coverage audit.**
   - Exit: the sign control passes on all candidates; the coverage list is written.
3. **Jacobian + Fisher + toy control + the four missing controls.**
   - Exit: the toy control passes; 29+4 controls PASS.
4. **LM fit + profile likelihoods + Schur centre + global goodness of fit.**
   - Exit: the fit matches or beats the pinch island; the p-value is reported.
5. **Leave-one-sector-out validation.**
   - Exit: a per-sector prediction table.
6. **Priors, nuisances, evidence, forecasts with kill criteria.**
   - Exit: priors are preregistered; the forecast table is written.
7. **Knob taxonomy in the pinch, ledger and sort.**
   - Exit: the needs-geometry list is separated; the ledger tooth is live.
8. **Cache + wiring + stop rules + rotation; the 10:00 page reads SYSTEM_MAP.json.**
   - Exit: an automatic pass end to end; the page is published.

## 7. Decisions waiting on Danny
- Retire the mirror, or keep it in the one-host family (item 5.1)?
- Go-ahead to start the build at step 0.

## 8. Design history (kept for the record)
**Design iterations**
- **v1** Hessian.
- **v2** Gauss–Newton, log coordinates, one-sided penalties, local inside global.
- **v3** Schur centre, priors, evidence, forecasts, J map, cache, toy control.
- **v4** The margin rewriter.
- **v5** Assembly.

**Review rounds**
- **Rounds 1–15:**
  - light kinds;
  - dedupe by datum;
  - covariances;
  - non-smooth units;
  - discrete choices;
  - profile likelihoods;
  - preregistered priors;
  - evidence with AIC/BIC;
  - deviation logging;
  - leave-one-sector-out;
  - unit provenance and the rotating referee;
  - nuisances;
  - the geometry engine first;
  - knob taxonomy;
  - the centre in the solid-lock signature;
  - dead detection two ways;
  - stop rules;
  - machine lock;
  - controls;
  - the physics batch;
  - the 10:00 task built on this;
  - coverage audit;
  - global goodness of fit;
  - threshold prereg;
  - geometry data risk;
  - parallel tracks;
  - SYSTEM_MAP.json;
  - no auto-bless;
  - output rotation;
  - kill criteria.
- **Converged** at round 15.
- **Final sheet assembled** at 08:15.
