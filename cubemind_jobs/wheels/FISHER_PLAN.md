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
| 12 | Dark energy (thread) | phantom; w0/wa knobs (gap table: 'axion dark energy' mechanism, no G-number) | First test whether the crossing survives the SN-sample change (DESY5 recalibration 2511.07517; 2605.13546). Then the DE–DM coupling test (2611.12792, β ≥ 0.05), with β from the thread's effect on the dark masses | Prereg; scalar_axion light; clock/EP bounds (baryons uncoupled) |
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
| Controls | Add C250 scales.control, C264 control_mx, C266 loop-inflaton formulas, C267 AD cutoff | controls.py all PASS |
| Data | Registry freshness check before each refit; covariances where available | Data-freshness tooth |
| Speed | Machine lock (done); J columns cached by unit version. Compiled inflaton ODE: not bit-identical (about 1e-12), so it needs its own prereg. JAX and emulators later | Timing knots in the report; the compiled ODE matches the old one to 1e-10 before adoption |
| Automation | Time boxes and no-progress exits on every loop; never auto-bless regress drift; rotate scan outputs | A re-bless needs a written reason |
| Source of truth | SYSTEM_MAP.json: dials and lights with kinds, J edges, windows, locks, ledger | One schema, read by every component |
| Interface | The 10:00 click-through page reads SYSTEM_MAP.json | Opens, shows the tree and its edges |
| Balancing (Danny's three directions) | **Top-down:** centre-out filtration (C273) + Schur centre. **Bottom-up:** data → residuals → the knobs that hold them (J columns). **Side to side:** J eigenvectors (sectors sharing directions). **Compress/expand:** the pinch + LM loop to a fixed point | The fixed point is reached, with every direction's change logged |
| Reporting | Every step appends to CLOUD_DERIVATION_LOG; the auto tracks refresh the UFE_DERIVATION write-ups; MODEL_CARD is updated when a gap's status changes; the gap list (gaptable) is linked to these sections | The log entry exists for each C-number |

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
0. **SYSTEM_MAP.json schema; Fisher-threshold prereg; kill-criteria template; verify and commit C278.**
   - Exit: the schema is committed; the prereg is hashed; metronome and dupes run clean; C278 is committed with that evidence.
1. **Geometry engine, plus the physics batch in parallel** (barrier depth, A_s, DE–DM coupling; one prereg; agent + main under the lock).
   - Exit: exact h21±; O3 count agreeing two ways; batch results scored against its prereg.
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
