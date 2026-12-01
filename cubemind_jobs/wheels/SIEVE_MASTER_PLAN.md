# THE SIEVE: master plan (one document, 2026-12-01)
Everything needed to build, connect, speed up and test the engine is in this file. SIEVE_DESIGN.md (sections 0–7) is the history it grew from; this file supersedes it.

## Working process (Danny 11:16–11:18, standing; see PROCESS.md; re-read every loop and every hour)
Every loop covers the ENTIRE field. Its phases run in order, each repeated until null:
1. Review and research it all.
2. Lens it all.
3. Fit it all.
4. Plan how to program it all efficiently and fast.
5. Wire it all up (lock, cache, background job, controls and parity pass).

Every phase ends with teething and full testing: controls, tests T1–T12, teeth, parity and drift green, and each background result checked before use. After any engine change, reset and get teeth green before the next loop.

Then loop back to 1. The work never stops, and an hourly self-check keeps it on track.

## 0. Danny's requests, in order (the requirements come from these words)
| Time | Request |
|---|---|
| 08:36 | List everything the UFE contains, re-checked until null. Design an engine that does it faster, better and automatically from start to finish: it takes instructions or an equation, examines it, fits it, and puts rails on and off for the equations underneath. Re-run the design until null; check the engine's progress; then build it as a new system |
| 08:37 | Layer the design too; do it the best possible way from the start |
| 09:09 | Take any equation (pasted) and let an AI agent plug in and give instructions. Lens big puzzle sets (Kaggle Santa 2026 "Elf Calculator", about 140k files): categorize anything, solve it, keep the best and simplest solution. Starting from the UFE, it must still hit every UFE parameter and work like the wheels: show how matter and dark matter connect and spread through time, and explain the effects it calculates |
| 09:12 | Keep the wheels' way: everything categorized and definable, patterns shown between pieces. Do the complex calculation easily, while taking the bits inside it apart and showing how they are connected and interwoven: one whole field problem dissected on as many layers as needed |
| 09:12 | The same layered engine takes any other equation, for example Riemann |
| 09:14 | Put all of it in one document. Check it and re-plan over and over until perfected, including the coding, the connections and the speed, and the best way to build it. Then build it and test it with equations, including all the prize equations. Keep the reminders up; don't stop until it's set |

**Standing rules (memory /preferences.md, FISHER_PLAN section 2):**
- biggest net: attack all open pieces as one system;
- best code, not the convenient code: full machine, nothing competing for the CPUs;
- prereg (+ sha) before scoring anything predictive; deviations logged;
- commit and push to cloud-C58-C60 with the attribution lines;
- never press Zenodo Publish; never type passwords;
- keep cost low and integrity high;
- re-check the plan until null before messaging Danny; report at the end.

## 1. Where things stand (09:15)
**UFE inventory (inventory.py, null):**
- 81 units, 175 lights in 16 sectors, 167 dials (37 knobs);
- 126 data entries, a 51-file physics code graph (5.3k lines).

**The sieve, built (SIEVE_DESIGN section 4):**
- core with PARITY PASS (same lights and scores as the old engine on all 4 candidates);
- recording residuals (23 pulls, 64–73 bounds, 38 conditions, 53–57 discrete per candidate);
- LM + Fisher fit (toy control PASS; 3–16 s per candidate);
- rails; intake (F0–F4, auto-prereg);
- report (three balancing directions, forecasts); SYSTEM_MAP.json;
- runner (replaced the auto tracks at 09:05; a 74–112 s cycle that sleeps when nothing changes).

**Not built yet:**
- the generic System kernel; the equation adapter; dissection to the bits inside; the pattern finder; the time-ordered explanation;
- the agent API; problem packs; the math lens library and the prize-equation tests;
- discrete → emitted pulls; C287 (DES-Dovekie data rail); O4; the geometry engine (the O3 worker stays stopped unless Danny asks).

**Santa 2026:** neither the data nor the rules are in this cloud session. Asked Danny at 09:10 for the overview text, sample files, or a link to his computer. The pack layer is built generic, so Santa only needs its own adapter.

## 2. Requirements (each traced to section 0; each has a test in section 9)
| # | Requirement | From |
|---|---|---|
| R1 | Every UFE parameter and light stays covered; parity with the wheels at every change | 08:36, 09:09 |
| R2 | The whole is computed fast (one fit over every dial at once) | 08:36, 09:12 |
| R3 | Dissection: field → time ring → sector → unit → quantity → equation → terms → sub-terms, as deep as needed | 09:12 |
| R4 | Connections at every layer, with numbers (what feeds what, how hard) | 09:12 |
| R5 | Patterns: visible ↔ dark pairs, repeated equation shapes, co-moving groups, knots (one quantity, many jobs) | 09:12 |
| R6 | Explain any node in plain words with its chain of numbers, including how matter and dark matter connect and spread through time | 09:09, 09:12 |
| R7 | Any equation pasted as text: parse, examine, dissect, explore, fit, compare, attach to the UFE as a rail | 08:36, 09:09, 09:12 |
| R8 | An AI agent can drive every capability with plain JSON instructions | 09:09 |
| R9 | Problem packs: categorize anything (140k items), race solvers, keep the simplest best, resumable, never backward | 09:09 |
| R10 | The same engine on other equations (Riemann and the other prize problems), honestly labelled: numerical evidence is not proof | 09:12, 09:14 |
| R11 | As fast as possible, and built the best way (tests first, gates, one process warm) | 08:37, 09:14 |
| R12 | Integrity kept: preregs, controls, teeth, parity, no auto-bless, sources | standing |
| R13 | Reminders kept up; keeps running; reports at the end | 09:14 |

## 3. Architecture (one kernel, many systems)
```
                 +-------------------- agent.py (JSON verbs, stdin/stdout, --serve keeps it warm) --------------------+
                 |  examine  fit  compare  dissect  explain  explore  ufe  query  timeline  solve  status            |
                 +--------------------------------------------------------------------------------------------------+
                                   |                         |                          |
        ENGINES (work on any System): evaluate | fit (LM+Fisher) | dissect (tree+connections+patterns+explain) |
                                      explore (lenses) | intake (F0-F4 + auto-prereg) | pack solver (categorize, race, keep)
                                   |                         |                          |
        SYSTEMS (adapters, one interface):  UFESystem (sieve.core)   EquationSystem (text/sympy)   PackSystem (items)
                                   |
        LENS LIBRARY (math knowledge as rails): zeta | elliptic (BSD) | navier_stokes | yang_mills | hodge | sat (P vs NP) | ricci (Poincare)
                                   |
        RUNNER (run.py/cycle.py): watch -> parity -> fit -> dissect -> report/map -> bookkeeping -> controls/teeth -> commit
```
**The System interface (`sieve/system.py`)**, which every adapter implements:
- `nodes() -> {id: Node(id, label, layer, parent, kind, meta)}`
  - layers are named per system:
    - UFE: field / ring / sector / unit / quantity / term;
    - equation: equation / side / term / factor / atom;
    - pack: pack / category / item.
- `params() -> [Param(name, value, box, lin)]`: the free dials.
- `evaluate(state, rails) -> Eval(values, residuals, lights, score)`: memoized by a hash of the state and rails.
- `edges() -> [Edge(src, dst, kind, weight)]`: the structural edges. Numeric weights come from the engines.
- `expression(node) -> ExprTree | None`: the bits inside a node.
- `explain_context(node) -> dict`: domain words for explanations.

**ExprTree (`sieve/exprtree.py`)** is one node format for any expression, Python-AST or sympy:
- fields: label, src, value, share, op (add/mul/pow/call/atom/branch), children;
- shares:
  - additive terms: value/total;
  - multiplicative factors: log|f|/Σ log|f| (sign kept apart);
  - power: base and exponent shares by d ln y.

## 4. Module specifications (code level)
| Module | Contents | Speed notes |
|---|---|---|
| `system.py` | Node, Param, Eval, Edge dataclasses; the System base class; `memo_key(state, rails)` = sha1 of sorted repr | — |
| `exprtree.py` | `from_python(expr_ast, env, defs, depth)`: evaluates each sub-expression with `eval(compile(ast.Expression))` in env = unit globals + captured locals; follows a Name into its local assignment (defs map) up to depth 6; IfExp → the branch taken; Call → args + function name (a registry read is labelled "data <key>"); a Call of a known Python function (same module or board) recurses into that function's own return expression with the arguments bound: one more layer, depth-limited. Any sub-expression whose evaluation takes > 0.5 s is marked 'slow' and not expanded. `from_sympy(expr, subs, depth)`. `shares(tree)`. `signature(tree)` (shape with names → x, constants → c; for pattern matching) | Each sub-expression is evaluated once (cached by node id); depth and node caps (2000 nodes) |
| `ufe_system.py` | UFESystem(core, cand): nodes from the rings (wheel_config epoch_rings + epoch_T_GeV), sectors (sectors.py), units, quantities, lights. `capture_locals(unit)`: one call under `sys.setprofile` grabs the unit frame's f_locals at return (the setprofile hook is set only during that call). `expression(quantity)`: AST of the unit source → the output's expression (return dict keyword / Dict key / `out['k'] =`) → ExprTree with the captured env | Locals captured on demand per unit (ms); the board is never re-spun for this |
| `dissect.py` | `dissect(system, depth)`: the tree with connections at every layer: (a) structural edges; (b) dial → light weights from the fit's J; (c) dial → quantity d value/d dial on request (one FD column per dial, cached). Patterns: P1 pairs (visible ↔ dark table for the UFE; generic: nodes whose names differ only by a D/dark tag or a mirror map); P2 shapes (groups of equal `signature`); P3 co-moving clusters (cosine of J rows > 0.9, single-linkage); P4 knots (a quantity read by units in ≥ 3 sectors); P5 time chains (UFE: ring k → ring k+1 edges); P6 cross-match: a pasted equation's signature compared with every UFE expression signature ("this has the same shape as X in the UFE"). `explain(system, node)`: the chain value ← expression terms (shares) ← inputs ← dials, with the data that test it, and the lights it feeds | J reused from the fit; d value/d dial cached per state hash |
| `timeline.py` | UFE: rings R1–R6, Big Bang → today. Per ring: units, key quantities, visible ↔ dark pairs (m_p ↔ m_pD, m_e ↔ m_eD, α ↔ α_D, T ↔ ξ T, η_B ↔ κ_D-scaled dark amount, recombination ↔ dark recombination, Ω_b ↔ Ω_DM, γ ↔ dark radiation dN), with what sets them and what tests them. Density history ρ_b, ρ_DM, ρ_r, ρ_DE(z) at z = 1e9, 1e6, 3400, 1100, 10, 1, 0 from the registry ω values and the thread. Anything not computed is labelled "not computed" | one evaluate + J reuse |
| `equation_system.py` | `parse(text)`: normalises unicode (× · − ² ³ √ π ≤ ≥ →), `^` → `**`, sympy `parse_expr` with standard + implicit-multiplication + convert_xor transforms and a restricted local dict; rejects `__`, `import`, `lambda`, `exec`, `eval`, `open`. Several equations separated by `;` or newlines. `lhs = rhs` → residual lhs − rhs; a bare expression is examined as is. Symbols are split into variables (data columns or declared) and parameters (the rest). Special functions map to sympy/mpmath (zeta, gamma, Ei, li, besselj, ...). `lambdify` to numpy (mpmath for complex or high precision). `classify(eq)`: algebraic (polynomial degree) / transcendental (which functions) / differential (ODE/PDE order, which derivatives) / series-product / identity / inequality; the class routes the lenses. `solve(eq, var)`: sympy solve, otherwise a numeric root; results put in their simplest form (simplify, nsimplify) | Compiled once; vectorised over data |
| `lenses/` | Each lens: `match(system) -> bool` (function names or structure present), `probes(system, **opts) -> [Probe(name, value, expect, PASS, explain)]`, plus the layers it adds to the dissection. Lenses: zeta, elliptic, navier_stokes, yang_mills, hodge, sat, ricci. Generic lenses on every equation: symmetry (x→−x, x→1−x, x→1/x, scaling), zeros (sign changes + brentq; complex via argument principle), limits (sympy limit with a numeric fallback), sensitivity (relative d ln y/d ln x), dimension (when units are declared) | Each probe time-boxed; results cached by (equation hash, probe, options) |
| `datafit.py` | `fit(eq, data, params0)`: the LM from fit.py on residuals (y − f)/σ, Fisher errors, χ²/dof, p. `compare(eqs, data)`: BIC = χ² + k ln n plus description length (sympy count_ops); the simplest within ΔBIC < 2 of the best wins | Vectorised residuals |
| `agent.py` | JSON verbs (section 5); `--serve` is a JSON-lines loop that keeps the core warm; `--text` for a quick paste | A warm call takes ms |
| `pack.py` + `packs/` | Pack interface: `items()`, `features(item)`, `solvers` (name, cost, fn), `score(item, sol)` (lower is better), `complexity(sol)`, `valid(item, sol)`, `write(best)`. Engine: content-hash feature cache (sqlite WAL); categorize = exact signature of the categorical features, then numeric k-means inside (k by BIC, at most 50); per category, race the solvers cheapest first on a sample (≤ 64 items) and rank; run the top 2 on the whole category with a fork pool; keep per item the best (score, complexity); write only on a total improvement; category report. `generic_features(path)` sniffs unknown files (size, kind json/csv/text/image/binary, token and character statistics, shape) so anything can be categorized before a specific adapter exists. Demo pack `sequences` with hidden rules and known answers | Fork pool (2 cores here, all cores on the PC); batch commits every 500 items; resumable |
| `run.py`/`cycle.py` (exist) | Add the dissect + timeline outputs to the cycle; add T11 (the sieve tests) to the cycle's checks | — |
| `tests/` | One test file per module with the section 9 exit checks; `python -m sieve.tests` runs them all | Under 60 s total |

## 5. Agent API (the contract; AGENT_API.md repeats it with examples)
Request: `{"verb": ..., ...}` → response `{"ok": true|false, "result": ..., "error": "plain words"}`.

| Verb | Fields | Returns |
|---|---|---|
| examine | text | parsed equations, symbols (matched to UFE names when they exist), structure, symmetries found, zeros/limits where cheap, lenses that apply |
| fit | text, data {col: [..]}, params0, sigma | best parameters with errors, χ²/dof, p, residuals |
| compare | texts [..], data | ranking by BIC + simplicity, the winner and why |
| dissect | system ("ufe:<cand>" or text), depth, node | tree with shares, connections, patterns |
| explain | system, node | plain-words chain with numbers |
| explore | text or lens name, options | lens probes (e.g. zeta: zeros on the line up to T) |
| ufe | spec (intake JSON) | F0–F4 report |
| query | cand, what ("holds", "moves", "rail"), name | the dials that hold a light, the lights a dial moves, rail settings |
| timeline | cand | rings R1–R6 with visible ↔ dark pairs and the density history |
| solve | pack, options | category report, best totals, submission path |
| status | — | runner state, last cycle, parity, tests |
| run | steps [ {verb...}, ... ] | the steps in order (an agent's instruction list); stops at the first error unless `continue: true` |

## 6. Connections (data flow and files)
- **UFE:**
  - wheel_config / registry / live_board / field → sieve.core (parity-gated);
  - core → fit (C191 state of record, never backward);
  - fit (J, Fisher) → dissect / timeline / report;
  - all of it → SYSTEM_MAP.json + DISSECT_<cand>.json + SIEVE_TIMELINE.md + SIEVE_REPORT.md.
- **Equations:** text → EquationSystem → engines → `cloud_runs/sieve/eq_<hash>/*.json`. A UFE attachment goes through intake (prereg first).
- **Packs:** items → feature cache (sqlite) → categories → solver races → best store (sqlite) → submission (only if the total improves) → PACK_<name>_REPORT.md.
- **Agent:** any verb → the same engines; outputs written where the verb's engine writes them; the response carries their paths.
- **The 10:00 click-through page** reads SYSTEM_MAP.json + DISSECT_<cand>.json + SIEVE_TIMELINE.md.

## 7. Speed plan (measured costs → technique → target)
| Path | Measured now | Technique | Target |
|---|---|---|---|
| UFE warm evaluate | 2–30 ms | unit memo (exists) | keep |
| UFE fit + Fisher (4 candidates) | 11–27 s | incremental columns (exist); fork-parallel columns only when one costs > 50 ms | ≤ 30 s |
| Dissect UFE (all units, depth 6) | — | locals captured once per unit; sub-expressions evaluated once; J reused | ≤ 10 s per candidate |
| Agent call | cold 2–5 s | `--serve` warm loop | ms warm |
| Equation probes | — | lambdify to numpy; mpmath only for zeta/complex; probe time boxes | ≤ 30 s per prize test |
| Zeta zeros up to T | — | siegelz on a grid of about 10 points per unit t, refine by brentq, count = mpmath nzeros(T) | T = 200 in about 20 s; T configurable |
| Pack (140k items) | — | feature cache, fork pool, sample-first races, batch writes | linear in items; resumable |

## 8. Build method
1. Tests first: each module ships with its exit-check test in `sieve/tests/`; `python -m sieve.tests` runs them.
2. Build order:
   1. system + exprtree;
   2. equation_system;
   3. ufe_system;
   4. dissect + timeline;
   5. datafit;
   6. lenses (generic, then the 7 prize lenses);
   7. agent;
   8. pack + the sequences demo;
   9. wire into the runner;
   10. AGENT_API.md;
   11. prize suite run;
   12. report.
3. Gates: UFE parity must still PASS after every module (the runner checks on every code change); the controls and teeth stay green.
4. Commit after every module, with its test result in the message.
5. Honesty labels in every output: computed / evidence / not proof / not computed.

## 9. Test plan (exit checks)
| # | Test | Pass rule |
|---|---|---|
| T1 | UFE parity after each module | the same lights and score on 4 candidates |
| T2 | exprtree on u72 (dark recombination) | the tree reproduces the output value to 1e-12; additive/multiplicative shares sum to 1 |
| T3 | Dissect UFE lbu | every unit placed in a ring and a sector; every light's dials listed; patterns P1–P5 non-empty; explain() works on 5 random nodes |
| T4 | Timeline lbu | R1–R6 present; the pairs table filled or labelled "not computed"; ρ history ordering right (radiation dominates at z = 1e6; matter at z = 1; DE at z = 0) |
| T5 | Paste equations | "n_s = 1 − 5/(4(N+0.625))", "E = m c²", "y = a·x^b", "ζ(s) = 0" all parse; N maps to infl_Nstar |
| T6 | datafit | Kepler T² = k a³ on synthetic data recovers k to 1e-6; compare picks a·x^b over a cubic polynomial on power-law data |
| T7 | Agent | every verb answers on an example; malformed input gives a plain error |
| T8 | Pack demo | ≥ 95% of the hidden sequence rules recovered at the right complexity; a re-run is resumable and never backward |
| T9 | Prize suite (section 10) | every probe runs, every PASS/FAIL is reported honestly, and every result carries the "evidence, not proof" label |

## 10. The prize equations: what the engine does with each (Clay Millennium Problems)
| Problem | Equation fed in | Dissection layers | Probes (what is computed) | Honest label |
|---|---|---|---|---|
| Riemann hypothesis | ζ(s) = Σ n^{-s} = ∏ (1 − p^{-s})^{-1}; ξ(s) = ½ s(s−1) π^{-s/2} Γ(s/2) ζ(s) = ξ(1−s) | series ↔ prime product ↔ functional equation ↔ zeros ↔ primes | (a) series vs product at s = 2 (both → π²/6); (b) symmetry ξ(s) − ξ(1−s) at random s; (c) zeros on the line up to T: sign changes of Hardy Z(t) = nzeros(T) (Turing-style count); (d) explicit formula: ψ(x) rebuilt from the first K zeros vs the true ψ(x) | evidence up to height T, not a proof |
| Navier–Stokes existence and smoothness | ∂u/∂t + (u·∇)u = −∇p/ρ + ν∇²u, ∇·u = 0 | time change ↔ advection ↔ pressure ↔ viscosity | (a) exact solutions satisfy it symbolically (2D Taylor–Green; an ABC/Beltrami flow); (b) term shares in time (advection vs viscous); (c) energy decay matches 2ν∫|∇u|² | checks known solutions; says nothing about 3D blow-up |
| Yang–Mills existence and mass gap | F = dA + A∧A, D*F = 0 (SU(2)) | potential ↔ field strength ↔ field equation ↔ self-duality | (a) the BPST instanton is self-dual (F = *F) symbolically, so it solves D*F = 0; (b) action = 8π²/g² (topological charge 1); (c) mass-gap toy: transverse-field Ising chain (exact diagonalisation) gap closes at the critical point | a classical-solution check and a toy gap, not the 4D quantum mass gap |
| Birch–Swinnerton-Dyer | E: y² = x³ + a x + b; L(E, s) = ∏ (1 − a_p p^{-s} + p^{1−2s})^{-1} | curve ↔ point counts mod p ↔ L-function ↔ rank | (a) a_p by counting points mod p; (b) the Nagao–Mestre sum Σ_{p ≤ X} (1 − N_p/p) log p grows like −r log X; estimate r for curves of known rank 0, 1, 2, 3 (y² = x³ − x; 37a; 389a; 5077a) | rank evidence for 4 curves, not a proof |
| Hodge conjecture | Hodge numbers h^{p,q} of a variety | diamond ↔ symmetries ↔ Euler characteristic | (a) the diamond symmetries hold for the quintic (h11 1, h21 101) and the UFE hosts (from the ring library); (b) χ = 2(h11 − h21) | bookkeeping checks only; the conjecture itself is not testable numerically |
| P vs NP | random 3-SAT instances at clause ratio α | pack: instance → features → category (α band) → solver | (a) DPLL work per instance against α shows the hardness peak near α ≈ 4.26; (b) the satisfiable fraction crosses ½ near there | an empirical pattern, not a resolution |
| Poincaré conjecture (solved, Perelman 2003) | Ricci flow ∂g/∂t = −2 Ric | metric ↔ curvature ↔ flow | (a) round S³: r(t)² = r0² − 4t (n = 3), extinction at r0²/4, checked symbolically and numerically | reproduces a known, proved behaviour |

## 11. Reminders and continuity
- **Runner restart:** the restart reminder fires at about 09:57 CT and restarts `sieve.run`, not auto.py.
- **10:00 task:** build only the click-through page on SYSTEM_MAP.json, DISSECT_<cand>.json and SIEVE_TIMELINE.md.
- **Self-reminders:** a send_later check-in every 60 minutes while the build runs ("continue SIEVE_MASTER_PLAN build order at the next unchecked step"), re-armed at each check-in.
- **Santa:** waiting on Danny's data/rules (asked 09:10). The pack layer is ready for its adapter.

## 12. Review passes (until null)
*(each pass re-reads sections 0–11 against Danny's words and the code; changes are applied above and logged here)*

**Pass 1 (against Danny's words):**
- "Categorize anything" covers equations too: added `classify`.
- "Best solution, the simplest": added `solve` with simplest forms.
- "Patterns between it all" across systems: added P6, the cross-match against UFE shapes.
- "Give it the instructions it needs": added the `run` verb (a list of steps).

**Pass 2 (code and connections):**
- Locals capture uses sys.setprofile, filtered on the unit's own code object.
- Board-exec'd units take their source from live_board text; module units take theirs from inspect.
- Calls recurse into known functions, one more layer per call.
- Slow sub-expressions are marked, not expanded.
- Dial → light weights come from the fit's J (already written).

**Pass 3 (speed of the prize probes), checked against costs:**
- zeta: siegelz grid up to T = 200, about 2000 calls.
- BSD: numpy point counts with a square table per prime, X ≤ 2e4 (about 2e7 operations).
- SAT: DPLL at n = 30 over α ∈ [2, 6], about 850 instances.
- Mass-gap toy: exact diagonalisation of a 10-site chain (1024 states), checked against the exact gap 2|1 − h|, which gives the probe its own control.
- BPST self-duality: checked numerically at random points through lambdify (no symbolic simplify).
- Navier–Stokes (Taylor–Green and an ABC/Beltrami flow with e^{−νt}): exact symbolic residuals.
- Ricci flow on S³: r² = r0² − 4t, symbolic.

**Pass 4 (build method):**
- The runner runs `python -m sieve.tests` every cycle.
- Each module is committed with its test.

**Pass 5 (gaps):**
- Unknown file formats are now covered by `generic_features`.
- The click-through page (10:00 task) reads the new DISSECT files.

**Pass 6:** re-read sections 0–11 against the 6 requests, R1–R13 and the speed table. Every requirement has a module, a connection, a speed line and a test. **Null.**

## 13. Build status (09:40 CT)
| Step | Module | Exit check |
|---|---|---|
| 1 | system pieces + `exprtree.py` | T2 PASS: the U72 and U66 term trees reproduce the board values to 1e-12; shares sum to 1 |
| 2 | `equation_system.py` | T5 PASS: pasted text read; N → infl_Nstar; code-like text refused |
| 3 | `ufe_system.py` | 81 units placed in 6 rings (13 placed today); 645 nodes; 306 equations taken apart |
| 4 | `dissect.py` (+ timeline) | T3 PASS (no unplaced units; P1–P5 found; explain works). T4 PASS (radiation 99.7% at z = 1e6, matter 79% at z = 1, dark energy 69% today). Built in about 1 s |
| 5 | `datafit.py` | T6 PASS: Kepler k recovered exactly; compare picks a·x^b over a cubic |
| 6 | `lenses.py` | T9 PASS: 7 prize problems, every probe labelled (PRIZE_SUITE.md) |
| 7 | `agent.py` | T7 PASS: every verb answers; a malformed request gets a plain error |
| 8 | `pack.py` + the sequences demo | T8 PASS: 100% of 800 hidden rules (8000 in 2.5 s); a rerun improves nothing (never backward); a changed item voids its old best |
| 9 | runner wiring | the cycle runs the dissection every pass and the tests when code changes (takes effect at the next runner restart) |
| 10 | AGENT_API.md | written |
| T1 | parity | PASS after every module (12 / 60 / 72 / 148) |

**Fixes found by the tests and recorded:**
1. Explicit-formula probe: a single-point test is not a valid convergence check (the truncated sum oscillates); it now uses the mean error over 100–1000.
2. Ising toy: in the ordered phase on a ring, the lowest excitation in the ground-state parity sector is a pair of domain walls, so the gap is (E2 − E0)/2.
3. Pack fallback: a category's top solvers can miss an item; every other solver is now tried.
4. Pack: a changed item voids its old best.

**Still open:**
- Santa 2026 adapter (waiting on the data and rules);
- the click-through page (the 10:00 task);
- discrete UFE lights → emitted pulls;
- C287 data rail; O4; the geometry engine.

## 14. Gap pass (10:00–10:20 CT, Danny 09:42: "keep going until filled, give me an equation")
1. **Steerable lights:** 56 → 21. The 21 left are yes/no flags or do not apply.
2. **Knob census C289:** 5 knobs retired on lbu (3–5 per candidate). The P1 prediction failed and is recorded: Fisher-dead does not mean switchable. Every remaining knob is mapped to the lights it holds.
3. **C287 DES-Dovekie and C288 indirect detection:** scored, predictions met.
4. **Honest scoreboard, lbu:** 131 scored lights, 128 IN, 96 IN with no knob, 3 EDGE (the LVS barrier, the O3 count, rolling dark energy).
5. **The UFE equation:** written as a doc, "The UFE Equation" (https://claude.ai/artifact/4WKZQKZTdB6DdNnwCGZSVW). It holds the action, the chain from the centre to the numbers, the mirror pairs through time, the ledger, the scoreboard and the levers.

**Remaining gaps are research problems**, ranked by how many lights each frees:
1. flavour from the dP3 superpotential (14 knobs, 11 lights). C290 (locked, MISS): the matter-generation ladder (Vol powers from the single point) does not carry the family hierarchy. The next step is the quiver's intersection and flux numbers, under their own lock. C292 lead: Z3 family charges 0, 1, 2 with the three Higgs arrows give a circulant, i.e. the Koide shape. Leptons fit with a = √2 and δ = 2/9; quarks do not. A rail would be a postulate and needs a lock;
2. the dark-energy thread without knobs (2 knobs, 5 lights);
3. Z from the Kähler potential (5 lights; the quiver's 3 Higgs arrows lower the needed Z to 3.7, not to 1);
4. M_N at the gravitino scale (pattern only);
5. τ_Y on the host;
6. the three walls.

The cosmological constant and ⁷Li stay declared inputs.

## 15. Added 2026-12-01 (10:00–10:10)
- **Explorer page.** `sieve/explorer.py` exports `cloud_runs/explorer/data.json`, which the published page reads (https://claude.ai/artifact/TWPN7PYCzMMunGBuepVtzA).
  - Contents: the field → rings → sectors → units → quantities, each with a plain-words explanation, its term tree, the dials that hold it, what each dial moves, and the unit links. The timeline, the visible/dark pairs and the knots are shown below.
  - **To do:** have the runner re-export after each cycle and republish only when the code signature changes.
- **Senses layer (C291), the Z3/Koide lead (C292) and the duality tree (C293):** these are leads.
  - The next locks are the lepton circulant rail and a duality-cascade unit at the point.
- **Patterns and ciphers (10:10).** `sieve/patterns.py` adds the agent verbs `pattern` and `cipher` and test T10 (PASS). PATTERNS_AND_PUZZLES.md lists the strategies and data sets.
  - **Waiting on Danny:** the OEIS file (attach `stripped.gz`, or OK a clone of GitHub oeis/oeisdata) and any Kaggle files.
  - **Next:** columnar, Playfair and homophonic solvers; a puzzle pack; the LMFDB curves.

## 16. What is still missing, and the lensing phase (Danny 10:18: "plan what else is missing … review until no … then lensing … how to do it fastest")

### 16.1 Review that found the gaps (each pass re-reads the board, the gap table G01–G65, the inventory's loose ends, and Danny's words from today)

**Pass A (board, 10:20):**
- 3 lights are not IN: the LVS barrier, the O3 count and scalar_axion.
- 27 lights are held only by knobs. 31 knobs remain.
- Ω_Λ and ⁷Li are declared inputs.

**Pass B (gap table vs board):**
- **The gap table is stale.** Of 59 "open" gaps, 22 have every one of their lights IN. Some of those (G21, G32, G48, G49) are IN only through knobs; others were closed by later C-tests:
  - G38 by C283;
  - G39 by C284;
  - G17 and G18 by the data refreshes.
- 5 lights listed under open gaps are OUT or EDGE on branches the lead does not score: U34 neutrino_mass, U36 cosmic_strings, U28 PS_scale, U37 fibre_ns/r and U4 theta12.
- **Missing:** an automatic gap status. *Added as M1.*

**Pass C (inventory loose ends):**
- 28 lights have no lock and 24 have no control.
- C107 and C112 have no sha256.
- U69 has no sector.
- 4 lights have no kind.
- 8 data keys are read only by off-board scripts (D/H, the CKM angles, eta_B, running, s2th23).
- *Added as M2.*

**Pass D (Danny's words today, 08:36–10:18):**

| Request | Covered by |
|---|---|
| inventory to null | done |
| filtration engine | done |
| layered design | done |
| equations | done |
| agent | done |
| packs | done |
| dissection | done |
| prize equations | done |
| equation doc | done; W0 typo fixed at 10:17 |
| matter-generation scaling | C290 |
| senses, chakras, sins, colours | C291 (the sins column is Danny's to fill) |
| Vitruvian Man | lens L9, not yet built |
| vortex 0-1-2 | C292 |
| tree from the centre | C293 |
| pattern and cipher data sets | patterns.py; OEIS waiting on Danny |
| "what else can it do / which data sets" | answered 10:16; the AI Feynman benchmark is to add (M6) |
| presentable equation | the write-up, M5 |

**Missing:** the Vitruvian lens, the AI Feynman benchmark and the write-up. *Added below.*

**Pass E (walls in LITERATURE_WALLS / needs_physics / needs_geometry):** every item maps to R1–R10 or G1–G4 below.

**Pass F:** re-read 16.1–16.4 against Passes A–E. **Null.**

### 16.2 The missing list, ranked by lights freed per unit of effort

**Bookkeeping (minutes each; no physics claim):**
- **M1. Automatic gap status.** gaptable reads the board: done when its lights are IN with no knob; "held" when IN through a knob; open otherwise. It also links the C-test that closed it.
- **M2. Close the inventory loose ends:**
  - sha256 for C107 and C112;
  - a sector for U69;
  - a kind for the 4 unkinded lights;
  - controls and locks for the 24/28 lights that lack them (generated from the light type);
  - put the 8 off-board data keys on the board, or mark them as references.
- **M3. Explorer refresh.** The runner re-exports data.json after each cycle and republishes only when the code signature changes.
- **M4. Equation doc refresh.** The values in "The UFE Equation" come from the state of record automatically, so nothing goes stale again (the W0 typo came from hand copying).

**Writing:**
- **M5. The presentable write-up (G47).**
  - A paper-style doc: abstract, the action, a derivation chain per derived number with its sources, the locked-test methods, the scoreboard, and the open list up front.
  - A short deck version.
  - Built from the dissection, so every number is live.

**Benchmarks:**
- **M6. AI Feynman.** 100 known physics formulas hidden in data, run through sieve.datafit/compare. This is the honesty test of the law-finder. It is public on GitHub.
- **M7. OEIS** into patterns.py, once Danny attaches stripped.gz or OKs the GitHub clone.

**Physics research (each one locked before it is scored):**
- **R1. Flavour (G21/G32/G48/G49; 14 knobs, 11 lights).**
  - a. The lepton circulant rail (C292: a = √2, δ = 2/9) replaces eps_lepton and q_lepton as a postulate.
  - b. The quartic and quintic dP3 loops with blow-up modes for the quarks (G48).
  - c. The duality-cascade unit at the point (C293).
- **R2. Dark-energy thread (G16/G30/G62; 2 knobs, 5 lights).** The DE–DM coupling test, then the thread potential from the late plateau.
- **R3. Giudice–Masiero Z (1 knob, 5 lights).** Z from the Kähler potential with the 3 Higgs arrows (needs Z ≈ 3.7).
- **R4. Neutrino partners M_N2/M_N3 (1–2 knobs, 3 lights).** A mechanism at the gravitino scale.
- **R5. τ_Y (G31/G33; 1 knob, 2 lights).** Loop stabilisation of the spare Kähler moduli.
- **R6. LVS barrier (U39 EDGE).** The exact barrier after uplift, or the lower-energy inflaton exit (C206–C227).
- **R7. scalar_axion (U63 EDGE).** The DE–DM coupling; DES-Dovekie already weakens the phantom pull.
- **R8. Asymmetry (G12/G24).** One mechanism for both walls (κ = 5.36).
- **R9. Explicit flux W0 (G13/G26).** A flux solve on the host inside the W0 window.
- **R10. c_H (G25).**

**Geometry tools:**
- **G1. O3 count (G60).** Only when Danny says go.
- **G2. Line-bundle cohomology for the Higgs curve (G03).**
- **G3. Global consistency (G34, G50–G54):** tadpoles with both walls, K-theory, Freed–Witten, moduli masses.
- **G4. One-host rebuild (G56).**

**Data (on release; the slots already exist):**
- **D1.** DESI DR3, Simons Observatory/LiteBIRD r, ACT/SPT running and N_eff, JUNO/NuFIT.
- **D2.** Full CMB likelihood (G35).
- **D3.** SN swap (G36), already one rail flip.
- **D4.** MCMC error bars (G37).

### 16.3 The lensing phase (Danny's lenses as a layer of the engine)

**What a lens is.** A lens maps UFE objects (numbers, scales, ratios, integers, the dissection tree, the timeline) onto a pattern family. It always carries:
1. its source: Danny's words and the date;
2. labels: FACT (exact math or physics), ANALOGY (organising) or TEST (scored);
3. a null: what random structure would give;
4. a promotion rule: a hit becomes a hypothesis spec in sieve/specs/queue. It is then locked automatically by intake (F0–F4) and only then scored.

**The lenses (registry `sieve/lens.py`; existing work is reused, not redone):**

| Lens | Covers | Existing work |
|---|---|---|
| L1 numbers | primes, golden, silver, Fibonacci, Pell, Markov, Catalan and the rest of the patterns.py families | C173, C195, C196 |
| L2 vortex | digital roots mod 9 → Z3 charges, the 3-6-9 axis, the doubling cycle | C173, C292 |
| L3 tree | the Markov/duality tree from the 0-1-2 centre; which UFE integers and ratios sit on it | C293 |
| L4 unfolding ladder | U24 stages; every scale as a Vol power from the single point | C290, C192, C195 |
| L5 senses | five gates on the atomic rung, with the dark copy | C187, C188, C291 |
| L6 seven bands | colour, chakra and (Danny's) sin columns on the visible band and its dark copy | C291 |
| L7 octave and music | ratios as intervals (the eye's octave; scale steps) | — |
| L8 mirror | visible/dark pairs (P1) and the self-balance between them | — |
| L9 Vitruvian | circle and square, two centres, body fractions (1/7, 1/10) against the two-centre visible/dark field | — |
| L10 sky and lore | Danny's site lenses; organising only | — |
| L11 prize | the 7 Millennium lenses | lenses.PRIZE, kept as is |

**How lenses enter the engine:**
1. **L-a.** `sieve/lens.py`: one registry, each lens with `map(D)`, `null(n)` and `labels`. It reads the warm DISSECT JSON, so no re-spin is needed.
2. **L-b.** Every lens on every layer: field, rings, sectors, units, quantities and the timeline. The result is a lens table (`LENS_<cand>.json`) and a lens column in the explorer (toggle per lens).
3. **L-c.** Honest nulls:
   - vectorised Monte Carlo (10⁴ random sets in one numpy array per lens);
   - a look-elsewhere correction across all lens × layer cells (Holm);
   - only corrected p < 0.01 counts as a hit.
4. **L-d.** Promotion: a hit writes a spec into sieve/specs/queue; the runner's intake locks it and tests it as a rail. Danny's lenses never enter the score unlocked.
5. **L-e.** The agent verb `lens`: `{"verb": "lens", "name": "vortex", "target": "U42"}`.
6. **L-f.** Test T11:
   - each lens's planted control (for example, a φ-chain must score a hit and random chains must not);
   - the Holm correction checked on a pure-noise run.

### 16.4 Fastest way to do it (same method as the sieve build)

**Order.** The bookkeeping (M1–M4) and the lens registry are independent, so they run together. Physics research runs one locked test at a time, highest lights-per-knob first (R1a, R3, R2).

**Speed:**
- **No re-spin.** Lenses read the dissection already in memory: one warm process, and maps as pure functions over JSON.
- **Vectorised nulls.** One numpy draw per lens, not a Python loop. C290's 22,000 random sets took under 3 s.
- **Cache by signature.** The lens table is recomputed only when the lens code or the dissection signature changes (the same code_sig as SYSTEM_MAP).
- **Both cores.** The runner keeps one core and the lens/benchmark jobs take the other. No duplicate tracks; MACHINE_LOCK is respected.
- **Locks in batches.** All lens specs found in a pass are locked in one commit before any is scored.
- **Cheap probes first.** Trial division only below 10⁷ (the C293 hang taught this), and bounded tree depth.

**Exit checks:**
- tests T1–T11 PASS;
- controls 38/38 and teeth PASS;
- parity PASS;
- the explorer shows the lens column;
- the gap table is automatic;
- a review pass finds nothing new.

### 16.5 Build status (10:35 CT)
- **M1 done.** The gap status is now read off the lead's board, and retired (C289) knobs no longer count. Result: 4 done by text, 9 done on the board, 10 held by knobs (flavour, W0flux, S8, Li7, zGM, w0), 39 open.
- **M2:**
  - U69 now has sector S11.
  - The C107/C112 originals are not in field_tests/rules (only their deviation files are), so no sha256 is made after the fact; recorded as an exception.
  - Locks and controls for the 24/28 unlocked or uncontrolled lights: still to do.
- **M3 partly done.** The runner cycle now writes the lens table and re-exports the explorer data when the code signature changes. Republishing the page is a Claude step, done on the hourly check-in.
- **Lens registry built (L-a to L-f).**
  - `sieve/lens.py` has 8 test lenses on 4 dimensionless sets (geometry counts, the scale ladder, the mirror ratios, the flavour ratios), with 10,000-set Monte Carlo nulls and Holm correction over 14 cells, plus 10 reading lenses.
  - It is in the agent (`lens`), test T11 (planted golden chain hit, no noise hits; PASS), the cycle, and the explorer page (version 2).
- **First lens result: no cell beats chance after correction.** The closest is the mirror ratios on the quarter-power volume ladder: 3 of 8 against 0.84 expected, raw p = 0.043, corrected 0.60.
- **Next:** the M2 locks and controls, M4, M5 (write-up), M6 (AI Feynman), then R1a (the lepton circulant rail lock).

### 16.6 Full pass (Danny 10:25: "do the entire set … don't stop") — status at 10:55 CT

**Gaps:** every one of the 62 is in GAP_PLAN.md, generated from the board. Status now: 11 closed in writing, 21 closed on the board, 23 held by knobs, 7 open.
- M1b: lead evidence lights attached to the gaps, and only scored lights count.
- Closed this pass: G16, G36, G38–G44, G46, G50, G51, G55, G56; G34 superseded.

**Physics locks this pass:**

| Test | What | Result |
|---|---|---|
| C294 | CMB spectra vs Planck plik-lite | running |
| C295 | lepton circulant | PASS, adopted; 2 knobs become 2 postulated constants |
| C296 | MCMC over the centre dials | queued after C294 |
| C297 | b–τ unification | OUT |
| C298 | TM2 from the circulant | REJECT |
| C299 | Cabibbo texture zero | ADOPT; knob_ckm12 retired |

Knobs on the lead: 31 → 28.

**Bookkeeping:**
- M2: old-unit locks are cited from the log's prereg ids; 20 legacy exploratory units are listed apart; 7 units still lack a control (U6, U9w, U13w, U22, U36, U37, U56).
- M4: equation.py writes from the state of record; wheel_memory treats None as off.

**Benchmarks:** M6 (sieve/discover.py, AI Feynman, 119 equations) is running.

**Write-up:** M5/G47, "The UFE: Status Paper" (Docs): sections filled except the abstract and the CMB/MCMC section.

**Needs Danny or a tool:** G60 (O3 count, his go), G52 (K-theory, tool), G19 (future data), the OEIS file, the Santa files.

### 16.7 Speed, standing rule (Danny 11:06: "do that to everything you've wired in … as fast and as best as possible … going forward")
Every slow piece is now either incremental or a background job keyed by its inputs. The board reads cached results instantly.

| Piece | Before | Now |
|---|---|---|
| Bookkeeping (post.py × 4) | 80 s every cycle | only candidates whose code, config or state changed, two at a time (both cores) |
| Explorer export | 122–200 s inside the cycle | background job `explorer` (sieve.jobs), keyed by code + state; plain-words chains only for lights and units (quantities keep their term trees) |
| CMB spectra (C294) | 45 min run by hand | background job `cmb`, fast mode (amplitude in closed form, about 5× fewer CAMB calls); U76 reads the cache instantly; a stale cache shows EDGE |
| MCMC error bars (C296) | by hand | background job `mcmc`, keyed by the state of record |
| Lens table | 3 s | stays in the cycle (vectorised nulls) |
| Controls, tests | every code change | unchanged (they gate verdicts) |

**Rule from now on:** a new piece of work is wired in this way from the start. It gets an input key and a cache; if it takes more than about 5 s it becomes a background job; it takes the fastest exact method first (closed forms before searches, vectorised before loops); and both cores are used without starving the runner.

## 17. Finish line: fully derived and presentable (Danny 13:54)
See PROCESS.md, "Finish line". There are eight roots (R1–R8), and each has a build and an acceptance window. Order: R1 flavour → R4 dark energy / decay → R2 W0 (the hub) → R3 hypercharge → R5 dark photon. R6 and R7 are presented as a declared input and as data tensions. R8 follows the builds. The plan is not done until every knob is derived and the docs are regenerated from the engine.
