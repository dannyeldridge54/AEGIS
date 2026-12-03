# Engine plan: same capabilities, simpler and faster (3 Dec 2026)

Danny 11:40: "keep its capabilities, but simplify it and make it faster while still doing all that ... research online ... latest coding and wiring techniques ... repeat until you don't find any answers." Research ran in three rounds; the third added nothing new (null), so the plan is closed. Sections 6-8 added the same afternoon from the day's steering (Danny 12:15).

## 0. What the engine does now (measured, not guessed)
- Size: about 150 Python modules in the wheels folder plus 37 in sieve/; the UFE core alone (engine, derive stages, field, board, wheel, memory) is about 5 500 lines; 60 board units.
- **Profile of one board spin:** 0.125 s per spin, about 85 % of it the board memory writing every unit call to SQLite (about 2 500 `execute` calls per spin). The physics itself is a few milliseconds.
- **Measured fix that already exists:** `WHEEL_NORECORD=1` skips those writes: 0.236 s → 0.009 s per spin (**26×**), lights hash-identical on three points.
- Pain points: a cache keyed on all board code; `string`-role dials that silently overwrite overrides; spawn pools that hung; fork workers deadlocking on a shared SQLite handle; results spread over jsonl, pickles and SQLite; a solver failure that wiped 11 unrelated lights (the U4 wall); garbage values scored as real (n_s = −1e90).

## 1. Principles
1. **One spine.** Every computation is a pure function with declared inputs and outputs; the engine builds the dependency graph from the declarations (Hamilton dataflow pattern).
2. **One cache.** Keyed by a hash of a function's inputs and code (Mandala pattern); an edit recomputes only what it touches.
3. **One results store.** Parquet + DuckDB for every spin, stage and pattern report.
4. **One runner.** One persistent worker pool, batched tasks, a store per worker, timeouts and resume.
5. **Batch, don't loop.** Board on arrays of points (NumPy; JAX `jit`+`vmap` where vectorisable; Numba for step-by-step solvers).
6. **Guard values, not just code.** Every unit declares its physical range; outside it is a flagged failure.
7. **Locks come from the stage itself.** The stage declaration writes its PREREG and hash before it runs.

## 2. Speed ladder (biggest measured gain first)
| Step | Change | Expected gain | Evidence |
|---|---|---|---|
| S1 | `WHEEL_NORECORD=1` for every scan; record only pressed points | 26× per spin | measured, identical lights |
| S2 | Buffered memory writes in one transaction (WAL) when a run must record | most of the 26× with the record kept | standard SQLite fix |
| S3 | Batch spin on arrays | 10–100× more on scans | JAX vmap (QuantEcon comparison) |
| S4 | Numba for SERAPIS, the U4 table, period series | 2–10× there | Numba for sequential loops |
| S5 | Surrogate (emulator) of the board in steering, confirmed by real spins | far fewer real spins | CosmoPower-type emulators |
| S6 | Bayesian optimisation (Ax/BoTorch), multi-objective with Pareto fronts | fewer batches | Ax 1.0 |
| S7 | Free-threaded Python 3.14 | later only | 5–10 % single-thread cost, C-ABI breaks |

## 3. Simplification (same capabilities, less code)
| Now | Becomes |
|---|---|
| ufe_engine + ufe_derive(+_tw/_e3/_dk) + ufe_steer + ufe_target/2/3 + ufe_cond, each with its own runner | one `stages/` package of declared functions, one runner |
| board-code fingerprint cache | per-function content hash cache |
| field.wire roles that can overwrite overrides | explicit derivation graph |
| jsonl + pickle + SQLite + JSON status | Parquet + DuckDB; one small JSON status for the display |
| hand-written PREREG files | auto-written from the stage declaration; deviations still hand-written |
| teeth T1–T15 | kept, plus Hypothesis range tests and golden snapshots of the lights |
| gplearn | PySR / SymbolicRegression.jl with early stopping |
| retired lenses in the code | removed (archive keeps them) |
| environments by hand | one `uv`/`pixi` lockfile for the cloud and the PC |

## 4. Migration without breaking anything (strangler pattern)
1. Golden snapshots of every light at 20 fixed points; every later step must reproduce them exactly.
2. Phase 0: S1 on every scan; S2; value guards on all units.
3. Phase 1: results store + one runner.
4. Phase 2: declared pure functions; graph replaces field.wire; content-hash cache.
5. Phase 3: batch spin (NumPy → JAX; Numba for solvers).
6. Phase 4: surrogate + Bayesian steering on top of STEER, confirmed by real spins.
7. Phase 5: the pattern engine (PATTERN_ENGINE_PLAN) on the results store.
Each phase ends with the teeth, the snapshots and a timing table.

## 5. Targets
- Board scan: from about 4 spins/s per core to over 100/s (S1), then over 1 000/s batched (S3).
- A full joint grab (26 650 points) in under a minute.
- No run can hang. Same lights, same verdicts at every phase.

## 6. Added 3 Dec (afternoon): what the day's steering taught the engine
| # | Lesson (measured today) | Build into the simplified engine |
|---|---|---|
| L1 | Scoring only IN/OUT flips missed fixes that need two moves (sfermion channel + p 0.57 cleared dark radiation; neither alone did) | **Touch-based steering**: watch the numbers under each light; pair moves that touch the same light, including **conditional touches** (a dial that only acts with a rail on: 3 261 found) |
| L2 | Every rail that cleared a light broke another (fermion model 2/4, hidden balance, blow-up inflation) | report trade-off pairs automatically (Pareto front, plan C4) |
| L3 | Spin baselines must come from one function (a 38-vs-26 OUT mismatch voided a run) | one scoring function for every stage; golden snapshot test on the baseline count |
| L4 | Hidden dial overrides (string-role dials; dark_mismatch overwrote the dark dials) | explicit graph: a dial is an input or a computed node, never both (principle 1) |
| L5 | A failed solver wiped 11 unrelated lights (U4 wall); garbage n_s scored as real | value guards and per-light failure (principle 6), done today for U4 |
| L6 | The vacuum side and the dark side were fully separable on the board (residual 0) until the physical ties were wired | a separability check after every batch flags missing couplings |
| L7 | Rails / dials / knobs must be kept apart in every report | three move classes in the stage declaration; knobs never counted as derived |
| L8 | Equal OUT counts hid a chi^2 of 162 vs 30 | every steering result is pressed (chi^2, n_s, eta_B, uplift) before it is reported |

## 7. Vortex math where it counts (Danny 12:13: "use it where we can")
- **Residue number system (D2593, MAPS-EXACTLY):** the + / − residue engines with the CRT gatherer are real fast parallel arithmetic. Use it for exact integer work: flux counting and tadpole sums in the vacuum search, Lucas–Lehmer prime tests on the PC card, and the Santa elf programs. Not for the floating-point physics board.
- **Funnel lens (H-D2592, VFUNNEL):** run on every cascade as a regression lens with its Dirichlet null and trials factor. Today: family NULL (best p 0.042 × 5 = 0.21) — the search narrows by physics cuts, not a fixed ratio, so the steering keeps reading the real cuts.
- **Reverse direction = compression:** the pruning rules (skip flat regions, keep sentinels) are the backward read of the funnel; the formal compression lens goes in phase 5.
- **Never** a digit rule as a physics score (D2004 null; base-10 digits carry no physical meaning).

## 8. Steering stack in the simplified engine (in order, per batch)
1. Vacuum axis (one spin per vacuum; physics dedup).
2. Dark axis: up/down bisection in r, sideways in content, diagonal tilt along the g_s–dark-mass tie.
3. Target pass: every rail and dial, touch-based pairs, conditional touches, ascent with no new OUT.
4. Press the best (chi^2, n_s, eta_B, uplift).
5. Landscape report: separability, cliffs, co-flip blocks, flat axes, funnel lens.
6. Vacuum steering seeds for the next batch.
All with WHEEL_NORECORD on scans, sentinels on every pruned region, locks before each stage.

## Sources
- [QuantEcon: NumPy vs Numba vs JAX](https://python-programming.quantecon.org/numpy_vs_numba_vs_jax.html)
- [Python 3.14 free-threading (The Register)](https://theregister.com/software/2025/10/08/python-314-released-with-cautious-free-threaded-support/349336)
- [Ax adaptive experimentation platform (Meta engineering)](https://engineering.fb.com/2025/11/18/open-source/efficient-optimization-ax-open-platform-adaptive-experimentation/)
- [Mandala: memoization with code versioning](https://amakelov.github.io/blog/pl)
- [Hamilton dataflow vs Dagster](https://hamilton.apache.org/code-comparisons/dagster/)
- [Fast symbolic regression benchmarking (PySR results)](https://arxiv.org/pdf/2508.14481)
- [CosmoPower emulator](https://arxiv.org/pdf/2106.03846)
- [Hypothesis property-based testing for scientific code](https://proceedings.scipy.org/articles/Majora-342d178e-016)
- [DuckDB vs SQLite benchmark](https://kdnuggets.com/we-benchmarked-duckdb-sqlite-and-pandas-on-1m-rows)
- [SQLite forum: fast row inserts](https://sqlite.org/forum/forumpost/3694675536?t=h)
- [Pixi for scientists](https://prefix.dev/blog/pixi_for_scientists)
- [Sequestered LVS dark radiation (the sfermion-channel fix)](https://arxiv.org/pdf/1511.05447)
