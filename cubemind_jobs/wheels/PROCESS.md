# UFE working process (Danny 11:16–11:18, 2026-12-01). The Docs version is "UFE Working Process": https://claude.ai/artifact/C3qCxvpPHWghVJwoChXmUo
**Every loop covers the ENTIRE field, never one piece at a time.** It reviews it all, researches it all, lenses it all and fits it all, then plans how to program it all efficiently and fast, then wires it all up. Every phase ends with its teething step (it is tested and shown to work). Each phase repeats until a full pass finds nothing new (null). This file is re-read at the start of every loop and at every hourly check.

## 1. Review and research it all, until null
- Take stock: the board, GAP_PLAN.md, the inventory's loose ends, the plan sheet and Danny's words.
- Check our own record first: the D-notes, the derivation log and the locks.
- Research the literature and the newest data, opening the actual sources.
- Repeat the review pass until it finds nothing new. **Output:** the complete gap list.

## 2. Lens it all
- Run `sieve.lens`: every lens over every layer of the field, each with its chance check corrected for how many places were looked at.
- New lenses go into the registry the same session.
- A test lens that beats chance becomes a hypothesis, locked before it is scored.
- Repeat until no lens finds anything new.

## 3. Fit it all
- Run `sieve.fit` over all dials of every candidate at once; a result never goes backward.
- Read off the whole field: stiff, solid and flat dials; what each knob holds; where the pulls sit.
- Run the knob census to retire knobs the derived physics no longer needs.
- Refit every adopted rail together with everything else.
- Repeat until nothing changes.

## 4. Plan how to program it all, until null
- For each item write down:
  - the method (exact and fastest first);
  - its inputs and outputs;
  - the test (a lock if it predicts anything);
  - its control;
  - where it lives in the engine (a unit, a rail, a lens or a job);
  - its cost in time.
- Order the items by lights freed per unit of effort, and cast the biggest net.
- Review the plan against the gap list and Danny's words until null, then save it in SIEVE_MASTER_PLAN.md.

## 5. Wire it all up: fast, efficient, accurate
- Lock first.
- Wire it into the engine with an input key and a cache.
- Anything slower than about 5 s runs as a background job; stale jobs start every runner tick, at most one per core, in priority order (sieve.jobs; Danny 12:06 "all at once", balanced C345).
- Every long run writes its progress to a file as it goes (cloud_runs/<C>_progress.json), and its output is never piped through `tail` - so it can be checked at any moment (Danny 17:55).
- Never edit a line by appending a comment into the middle of it; comments go at the end of the finished line or on their own line (T24 compiles every file).
- Use the fastest exact method.
- The control, parity, tests and teeth must pass, and a result never goes backward.
- Commit and push with the log; the docs refresh from the engine.
- Then loop back to 1.

## Teething and full testing: the last step of EVERY phase (Danny 11:29)
A phase is not done until its own work is shown to run right.
- **1. Review and research:** every source opened and quoted; every number traced to its file and entry; the gap list regenerates from the board without errors.
- **2. Lens it all:** the planted control is caught, pure noise gives no hit (T11), and the Holm correction covers every cell.
- **3. Fit it all:** the toy fit control (error 1e-9) and parity between the old and new engines pass; the fit never goes backward; the census reproduces the record when nothing is off.
- **4. Plan the programming:** every item names its test, its control and its expected runtime before any code is written.
- **5. Wire it all up:** the new piece's control reproduces a known answer, and controls, sieve tests (T1–T12), teeth (wiring, finite numbers, repo mirror) and the drift check all pass. Each background result passes its own check before the board reads it; a failed result is withheld (renamed .failed) and reported.
- **After every change to the engine:** a reset (stop the runner and jobs, sync to the repo, teeth green, restart) before the next loop. Any FAIL holds the verdicts until it is fixed.

## Rules so it gets done, and done quickly
- **One batch per phase over the whole field:** one fit, one lens run, one lock commit for all new tests.
- **All at once, never idle:** every stale job starts together on each runner tick and the work on the next items goes on alongside. Research and planning for the next item go on while a job runs.
- **Time every step,** and fix any step that got slower before the next loop.
- **Cheapest exact answer first:** a closed form, then a cache or table, then vectorised code, then a search.
- **Never wait on a slow job:** work the next item and read the result when it lands.
- **Never stop:** report at the end of a full loop or at a real wall ("calculated but can't explain" is fine).
- **Hourly self-check:** re-read this file and the plan, fix any drift, and re-arm.
- **Honest labels:** derived, postulated, knob or declared. Numerical evidence is not proof.
- **Keep it cheap:** low cost, high integrity.
- **Safety lines:** never press Zenodo Publish, never type passwords, and the O3 count waits for Danny's go.

## Finish line: the UFE fully derived and ready to present (Danny 13:54, 2026-12-01)
This is a standing step of the plan. The loop does not end until every number in the equation is derived (no knob) and the write-up is presentable.

**Done means:**
- every knob is replaced by a derivation from the geometry;
- each derivation is locked first and lands inside the window the data measure (C316/C317);
- the board stays all IN;
- the Status Paper and the Equation doc are regenerated from the engine.

**The eight roots, in order of how much each one frees** (gaps freed, then the build that closes it):

1. **R1 flavour (8 gaps):** compute the quartic dP3 couplings. Build a dimer/brane-tiling module for the 18-field phase, then add the quartic F-term coefficients from the local geometry. Acceptance: q_up, eps_up and pmns12 land inside their windows (±1–20%).
2. **R4 dark energy + volume-field decay (4 gaps):**
   - Z: derive the Giudice–Masiero coupling from the Higgs Kähler metric at the dP3 point. It must give Z ≳ 3.
   - w0/wa: a late-time mechanism, acting at z < 2.
3. **R2 W0 (2 gaps):** a flux-vacuum search on a723 (periods over h21 = 49, then a flux scan). Acceptance: W0 = 10 ± 1 at g_s = 0.12. This is also the hub: re-derive every window afterwards.
4. **R3 hypercharge cycle (2 gaps):** loop (α′ and g_s) stabilisation of the spare Kähler moduli on the toric data (sieve.toric). Acceptance: τ_Y between 80.8 and 85.4.
5. **R5 dark photon / hidden condensate (2 gaps):** a Stückelberg mass for the dark U(1) from a closed-string axion on the host. Acceptance: 2.5e-6 eV < m < 0.1 GeV.
6. **R6 the cosmological constant (1 gap):** no derivation exists in physics. Present it as a declared input, labelled.
7. **R7 data tensions (4 gaps):** not derivable. Present them as data tensions with both measurements shown, and rescore when new data arrive.
8. **R8 (2 gaps):**
   - G19 waits on the next K_L → μe search;
   - G52 needs the explicit D7 placement per divisor from the R2/R3 builds, then the probe-brane parity check.

**Presentation step (after each root closes):** regenerate the Equation doc and the Status Paper from the engine, republish the Field Explorer, and run the full teething.
