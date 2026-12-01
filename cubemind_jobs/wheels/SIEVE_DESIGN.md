# THE SIEVE: automatic filtration engine for the UFE (design, 2026-12-01)

Danny (08:36–08:37 CT) asked for this in order:
1. A full list of what the UFE contains, re-checked until a pass finds nothing new.
2. A design for an engine that does the work faster, better and automatically from start to finish. It takes an instruction or an equation, examines it, fits it, and switches rails on and off for the equations underneath.
3. The design layered and redone until a pass finds nothing new, before any programming.
4. A check of the current engine's progress right before building.
5. The build itself, as a new system.

## 0. What the design stands on (the inventory, `inventory.py` → `UFE_INVENTORY.md`)

The inventory is generated from code and data, never from memory. It was run until a pass found nothing new: code-graph passes 28 → 9 → 2 → 7 → 2 → 5 → 1 → 0; reference passes 67 → 0.

**Contents**
- 81 units carrying 175 lights, sorted into 16 sectors (S0–S15).
  - S15 "everyday matter" was missing from the plan sheet.
  - S2 "scales" has no light of its own; scales are tested only through other sectors.
- 167 dials, 37 of them knobs, plus 10 field strings.
- 126 data entries, all dated. 8 are read only outside the units: fermion, adgen, angles.
- Physics code: 51 files, 5.3k lines, reached from live_board.py and field.py through imports and exec'd files.
- Controls 38, preregs 102, goalposts 62 (58 open), live candidates 4.

**Loose ends the new engine must carry**
- 28 lights with no lock and 24 with no control (grandfathered RETRO units).
- Preregs C107 and C112 have no sha.
- 4 lights have no wall kind assigned.
- 5 lights are not scored at the fit (alternatives and the reference lens).

**Cost**
- A cold score is 4.6 s. Of that, field.wire takes 2.8 s, the scipy.stats import inside u62 about 0.8 s, the BBN ODE (hex) 0.58 s and the background ODE (janus) 0.44 s.
- A warm score is 1–4 ms (memo hit).
- The machine has **2 cores**. Two auto tracks running nonstop plus a composer that starts a fresh Python per movement re-pay the cold cost every time and compete for both CPUs.

## 1. Design passes (each pass reviews the previous one; stop when a pass finds nothing new)

### Pass 1: architecture
- **A. Graph.** One graph of nodes covering dials, data, derived strings, unit outputs and observables, with edges for the functions between them. It is built automatically from the existing board and field (adapter). SYSTEM_MAP.json is its serialisation.
- **B. Rails.** Every node may have more than one implementation. A rail switch selects the one in use. Today's `inflation`, `AD_cut_winding`, `winding_running`, `fermion_model`, `alternatives` and the C287-style data slots all become rails.
- **C. Residuals.** Every light becomes a continuous residual z (a pull, a one-sided bound or a condition margin) on the uniform ladder: |z| ≤ 2 is IN, ≤ 3 is EDGE, above that OUT. Lights stay as the human view.
- **D. Evaluation core.** One warm process with incremental recompute: dirty flags flow down the graph, so only nodes downstream of a changed dial run again. The existing memo is kept.
- **E. Fit.** Ring centre-out to reach the basin, then Levenberg–Marquardt on all dials at once with bounds, then Fisher, Schur and validation. It never goes backward.
- **F. Intake.** An equation or an instruction becomes a structured spec, which is parsed and resolved, auto-locked, controlled, attached as a rail, scored with the rail on and off, and reported.
- **G. Staged filtration, cheapest first.**
  - F0: spec, symbol and dimension check.
  - F1: control.
  - F2: one evaluation at the current fit.
  - F3: local refit of the adjacent knobs.
  - F4: global refit, Fisher and validation.
  - Each stage prunes before the next.
- **H. Integrity, in-process.** Auto-prereg on intake (file plus sha, committed before scoring), controls, teeth, the drift check, swallow_guard and data freshness. A changed locked spec forces a deviation note.
- **I. Data.** The registry with source, date and covariance; a refresh queue; a data change marks its nodes dirty and triggers a rescore.
- **J. Outputs.** SYSTEM_MAP.json, scoreboards, write-ups, the plan-sheet status and the inventory.
- **K. One runner, event-driven.** It replaces the two auto tracks, the composer and the pinch chaining. It reacts to code and data hash changes, is time-boxed, exits when it stops making progress, and never auto-blesses drift.

### Pass 2: what pass 1 missed
1. **Parity before replacement.** The new engine must reproduce the old lights and score exactly at the four fitted states. It runs in shadow mode until it does.
2. **Non-closed-form equations** (the ODE engines) enter as callables with declared inputs and outputs, not only as sympy expressions.
3. **Dimensions.** Each node carries a GeV power, checked at intake only, so the hot path pays nothing.
4. **A new top-level equation re-roots the graph.** When it predicts existing nodes, those nodes gain a "derived from" rail and the old implementation stays as the alternative. This is the rails-for-the-equations-underneath behaviour.
5. **Non-smooth lights.** Pure boolean conditions are rewritten to the signed margin of their inequality (AST). Where that is impossible the light stays a discrete residual and is listed in a coverage report.
6. **Knob taxonomy is built in:** geometry stand-in, theory nuisance (gets a prior), phenomenological fit, or dead (zero Jacobian column → frozen). The ledger counts the fitted parameters.
7. **Identifiability.** Fisher rank, effective parameters against constraints, and a "derived vs fitted" ledger in every report.
8. **Multi-start** from the old fit, the centres and a few random draws, because it is cheap once warm.
9. **Failure isolation.** A unit that crashes becomes an ERR node with a large residual. The run continues and reports it.
10. **Determinism.** Seeds are fixed and every result is hashed (the drift check stays).

### Pass 3: still missing
1. **Queries** are answered from the graph plus J: what holds light X; what does dial Y move; what if rail Z is off.
2. **New hosts and candidates** enter through intake as a candidate spec (geometry data: h11, h21, χ, quiver type, branches). This covers host robustness, item 5.6.
3. **Forecasts and kill criteria.** Fisher plus experiment σ (LiteBIRD r, CMB-S4 N_eff, DESI DR3, JUNO, Hyper-K) gives the band each forecast should land in and the value that would kill it.
4. **Evidence.** A Laplace approximation from Fisher compares rails and candidates (AIC/BIC alongside).
5. **Balancing in three directions** (the 10:00 task), all read from the same J:
   - top-down: centre-out ring fit;
   - bottom-up: the data → residual → knob columns of J;
   - side to side: the eigenvectors of JᵀJ, which show sectors sharing a direction.
6. **Plain-words reports**, generated by the engine with no model calls and no cost.

### Pass 4: could it be better?
1. **Speed on 2 cores.** Parallel finite differences gain at most 2×. The big gains are elsewhere:
   - incremental recompute: a knob column costs only its downstream units;
   - Broyden rank-1 Jacobian updates between full Jacobians;
   - warm memo;
   - one process instead of a fresh Python per movement;
   - no idle-busy tracks.
2. **Heavy engines** (BBN hex 0.58 s, background ODE 0.44 s, sound) get validated emulators. Each is a cached table over its own few inputs, trusted only where its error at the fit point is under 0.05σ of the observable; otherwise the exact code runs. JAX is not installed, and rewriting the physics into it is out of scope; numba is available for hot kernels.
3. **field.strings** is wrapped as one coarse node at first (1 s cold, ms warm, keyed by the master dials only, so knob moves never trigger it). It is split into finer nodes only if profiling shows a need.
4. **Physics stays as is.** The new system is a new engine around the existing physics library (51 files). Rewriting the physics would add risk with no gain, and every function is already hashed and controlled.

### Pass 5: review of the review
1. **applies/na, dedupe and alternatives** move into the scoring layer, so the score matches the composer exactly. This is part of parity.
2. **The residual ↔ light sign control:** every residual's band must equal its light on all four candidates.
3. **Emulator error budget** is declared per observable in SYSTEM_MAP.json, and an emulator tooth fails when it is exceeded.
4. **Migration.** The old engine stays runnable for rollback. The auto tracks stop only after parity. The runner respects MACHINE_LOCK.
5. **Auto-prereg** commits the lock (file plus sha) before scoring. Commit and push to cloud-C58-C60 is standing permission. Nothing is published anywhere else.

### Pass 6: against Danny's words ("examine it")
1. Intake examination becomes an explicit report:
   - attach points (which nodes and lights the equation feeds);
   - overlap with existing nodes (does it duplicate one, or compete as a rail);
   - new parameters it brings (ledger change);
   - a two-way check against any existing implementation;
   - limit checks declared in the spec (for example N → ∞);
   - sensitivity (its row of J at the fit).
2. The spec is plain JSON, so an instruction in words becomes a spec in one step.

### Pass 7: nothing new
Re-read against the inventory loose ends, the FISHER_PLAN sections (0–14 + S15, engine table, 4a, 4b, 5, 6) and Danny's five requests. Each is covered in section 2 below. **Null.**

## 2. Final design (modules, each with its exit check)

| # | Module | Does | Exit check |
|---|---|---|---|
| 1 | `sieve/graph.py` | Builds nodes and edges from board + field. Each node carries kind, sector, epoch, code hash, lock, control and data key. Rails registry. Writes SYSTEM_MAP.json | Every inventory unit, dial, light and data key appears once; schema valid |
| 2 | `sieve/residuals.py` | AST margin rewriter: each light gives z (a pull, a bound in log space, or a condition margin); discrete fallback listed | Sign control: band(z) = light for every light on all 4 candidates; coverage report |
| 3 | `sieve/core.py` | Warm evaluator: incremental dirty propagation, memo, batch evaluation, scoring with na/dedupe/alternatives | Parity: the same lights and score as `lungs.score` at all 4 fitted states; time per knob column reported |
| 4 | `sieve/fit.py` | Bounded LM on residuals (all dials); FD Jacobian with incremental columns; Fisher, eigen, Schur, dead detection, solid lock (stiff and stable); never backward | Toy control recovers known parameters; on lbu the fit matches or beats score 12 |
| 5 | `sieve/intake.py` | Spec (JSON) for an equation, rail, data, observable or candidate. sympy or callable; symbol resolution; dimension check; auto-prereg (file + sha + commit); control; staged filter F0–F4; rail on/off report | Re-entering C286 (loop inflaton) as a spec reproduces its numbers; a deliberately broken spec is stopped at F0 or F1 |
| 6 | `sieve/report.py` | Scoreboard, ledger (derived vs fitted), three-direction balancing from J, forecasts and kill criteria, plain-words summary | Report written for all 4 candidates |
| 7 | `sieve/run.py` | Event-driven runner: hash watch → dirty → rescore → refit when the residuals moved; time box; machine lock; replaces the auto tracks after parity | One end-to-end automatic pass; old tracks stopped only after parity PASS |

**Build order:** 1 → 2 → 3 (parity gate) → 4 → 5 → 6 → 7. Each module is committed with its exit check result.

## 3. Engine progress, checked right before building (08:55 CT)

**Composer sheets (07:54–08:01)**
- All four show fitall as failed. That was the pre-C278 frozen-knob crash.
- A fresh fitall on lbu at 08:55 runs clean: score 12, not IN = O3_poles, lvs_barrier, scalar_axion (all EDGE).

**Fitted scores of record:** lbu 12 · one-host 60 · blow-up 72 · mirror 148.

**Pinch state:** frozen knobs 3–6 per candidate. Every solid lock is inactive, because its signature is stale after C280–C286 changed code and data; this is by design (C276).

**Tracks:** two auto tracks running nonstop on a 2-core machine (fast turn about 79 s; the composer about 90 s per candidate). Teeth all PASS.

## 4. Build results (exit checks)

| # | Module | Exit check result |
|---|---|---|
| 1 | graph.py + rails.py | SYSTEM_MAP.json v2 written for 4 candidates (lights with residual kind, sector, wall kind, held_by; dials with knob kind; J edges; Fisher; ledger; rails; unit graph). Rails switch in ms (lbu inflaton: loopblowup 12 / blowup 40 / serapis 28) |
| 2 | residuals.py | Sign control PASS on all 4. Per candidate: 23 pulls, 64–73 bounds, 38 conditions, 53–57 discrete (listed; the next step is for units to emit their pulls) |
| 3 | core.py | **PARITY PASS:** the same lights and score as lungs.score at all 4 fitted states. Cold 1 s, warm 2–30 ms |
| 4 | fit.py | Toy control PASS (error 1e-9). Full LM + Fisher per candidate in 3–16 s. lbu: n_eff 6 of 42 free dials; χ²/dof 1.62 over 18 pulls (p 0.08); centre-only σ reported |
| 5 | intake.py | C286 re-entered as a spec reproduces field.py exactly on lbu (two-way 0.0; refit identical). A spec with an unknown symbol stops at F0; a wrong control stops at F1 |
| 6 | report.py | SIEVE_REPORT.md: scoreboard, ledger, top-down / bottom-up / side-to-side, forecast bands with kill values. The experiment σ values are design goals still to be verified before any kill is locked |
| 7 | run.py + cycle.py | One full cycle in 112 s: parity, fits (27 s for 4 candidates), report and map, bookkeeping, controls 37 PASS, teeth all PASS, no drift. **09:05: the two auto tracks are stopped and the sieve runner is the single automatic track** (it sleeps when nothing changes) |

## 5. Operating notes
- **Start the runner:** `python -m sieve.run --every 60 --hours 1.95` (time-boxed; restart before the box ends).
- **Run one cycle:** `python -m sieve.run --once`.
- **Intake:** drop a JSON spec in `sieve/specs/queue/` and it is examined in the next cycle. Examples are in `sieve/specs/`; `"dry": true` keeps a test out of the rules folder.
- **Scheduled reminders still carry their pre-sieve text.** Editing them was refused here. When the restart reminder fires, restart `sieve.run`, not auto.py. When the 10:00 self-balancing task fires, build only the click-through page on SYSTEM_MAP.json, SIEVE_REPORT.json and UFE_INVENTORY.json; the inventory, the balancing and the runner already exist.
- **Still open:**
  - discrete lights → emitted pulls;
  - C287 (DES-Dovekie) → a data rail through regcache.slot and U18/U62 (locked, paused);
  - O4 symmetric fraction;
  - verified experiment σ for kill values;
  - the geometry engine (h21±, O3 count; the O3 worker is not to be restarted unless Danny asks).
- **Designed but not built yet:**
  - intake kind 'candidate' (new hosts);
  - the dimension check at F0;
  - a forced deviation note when a locked spec's hash changes;
  - a query command (what holds X; what Y moves);
  - leave-one-sector-out validation;
  - emulators for the heavy engines (not needed at the current speed: one fit takes seconds).

## 6. Extension (Danny 09:09): any equation, any agent, any big problem set; and the UFE told through time
**Requests:**
- (G1) Show how matter and dark matter connect and spread through time, explaining each effect.
- (G2) Take any equation, pasted as text, and let an AI agent drive the engine with instructions.
- (G3) Take a huge puzzle set (Santa 2026, about 140k files): categorize anything, solve it, keep the simplest best solution.

### Pass 1
- **G1 `sieve/explain.py`: the timeline.**
  - Rings R1–R6 (wheel_config epoch_rings, the units' epoch_T_GeV), from the Big Bang to today.
  - For each ring:
    - its units and key quantities;
    - visible and dark side by side;
    - the master dials that set them (d value/d dial);
    - the data that test them (lights and pulls);
    - which later rings each result feeds (unit edges).
  - Output: SIEVE_TIMELINE.md and a timeline block in SYSTEM_MAP.json.
- **G2 `sieve/agent.py`: one JSON verb interface** (stdin/stdout or file), for an agent or a person. Verbs:
  - `examine`: a pasted equation, read, checked and matched to UFE names;
  - `fit`: an equation against data, parameters with errors;
  - `compare`: several equations on the same data, the simplest best by BIC plus description length;
  - `ufe`: attach as a UFE rail (intake);
  - `query`;
  - `timeline`;
  - `solve` (a pack);
  - `status`.
  - The paste reader accepts ^, ×, −, ², √, π and implicit multiplication.
- **G3 `sieve/pack.py`: problem packs.** A pack declares its items, features, solvers (rails with a cost), a score (lower is better), a complexity measure, a validity check and a writer. The engine:
  - fingerprints every item;
  - sorts items into exact-signature buckets, then splits each bucket by numeric features;
  - races the solvers on a sample per category, cheapest first;
  - runs the winners on the whole category;
  - keeps the best result per item (score first, then simplicity) in sqlite, resumable and never backward;
  - writes the submission only when the total improves.

### Pass 2: what pass 1 missed
1. **G1:**
   - The pairs table is explicit: m_p ↔ m_pD, m_e ↔ m_eD, α ↔ α_D, T ↔ ξT, η_B ↔ dark asymmetry, recombination ↔ dark recombination, Ω_b ↔ Ω_DM, photons ↔ dark radiation.
   - A density history ρ_b, ρ_DM, ρ_r, ρ_DE against redshift is added, from the registry plus the field's thread.
   - Any quantity the field does not compute is listed as "not computed", never filled in.
2. **G2:**
   - Parsing uses sympy parse_expr with a restricted namespace; any '__', 'import' or 'lambda' is rejected.
   - Several equations and systems are accepted.
   - Variables are told from parameters by the data columns.
   - Errors come back as plain messages, never stack traces.
3. **G3:**
   - A category report: sizes, the best solver per category, what rule it found, gains.
   - Only categories whose solvers changed are re-run.
   - Fixed seeds.
   - The pack's own metric is the judge.

### Pass 3: scale and use
1. **140k items:** streaming, features cached by content hash, chunked sqlite writes, a fork pool over items (2 cores here; any core count on Danny's PC); a time box per item and per solver.
2. **Agent use:** AGENT_API.md lists every verb with an example request and response. Outputs are deterministic JSON, the same contract an agent or CubeMind would call.

### Pass 4: proof before trust
- **A demo pack with known answers** (`sieve/packs/sequences.py`): integer sequences made by hidden rules (arithmetic, geometric, polynomial, linear recurrences, periodic). Solver rails run from the simplest family up. "Simplest" means the shortest description that reproduces every term.
- **Exit check:** at least 95% of the hidden rules recovered, at the right complexity.
- **Equation exit checks:**
  - a pasted Kepler-law equation fits synthetic data and recovers its constant;
  - `compare` prefers the true model over a more complex one;
  - `examine` of "n_s = 1 - 5/(4(N+0.625))" maps N to infl_Nstar.

### Pass 5: tie-ins
- A pasted equation can be a pack solver rail.
- A pack can be driven from the agent verb `solve`.
- The UFE remains pack zero: its items are the lights and its solvers are the rails.

### Pass 6: nothing new

## 7. Dissection (Danny 09:12): the whole field taken apart layer by layer, with every connection, every pattern, and every piece explained
### Pass 1
`sieve/dissect.py` builds one tree on the same numbers as the fit:

> field → time ring (R1–R6) → sector (S0–S15) → unit (wheel) → quantity (dial, string, output, light) → the equation inside → its terms → sub-terms (as deep as the expression goes)

- **Connections at every layer:**
  - unit → unit through shared names;
  - dial → light weights from the fit's J;
  - dial → quantity on request.
- **Patterns:** visible ↔ dark pairs, and pieces that move together across sectors.
- **explain(path):** a plain-words chain for any node.

### Pass 2: missing
1. **The bits inside a unit** are its real equations. Each output's expression is read from the unit's source, following local assignments, and its terms are evaluated with the unit's own local values captured at the fit. That gives each term's share of the output: additive terms as fractions, multiplicative factors as log shares.
2. **More patterns:**
   - repeated equation shapes (the AST with names and constants abstracted);
   - knots: one quantity read by units in several sectors (the "one quantity, two jobs" signature);
   - co-movement clusters: lights whose J rows point the same way.

### Pass 3: generic
The dissect engine runs on any system that supplies nodes with layer tags, an evaluate(state) function and edges. The UFE adapter is the sieve core; packs and equations supply their own adapters.

### Pass 4: outputs
- DISSECT_<cand>.json (the tree for the click-through page);
- SIEVE_DISSECT.md;
- the agent verbs `dissect` and `explain`.

### Pass 5: nothing new
