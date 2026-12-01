# UFE working process (Danny 11:16–11:17, 2026-12-01). The Docs version is "UFE Working Process": https://claude.ai/artifact/C3qCxvpPHWghVJwoChXmUo
Every piece of UFE work runs three phases in order. Each phase repeats until a full pass finds nothing new (null).

## 1. Research and review until null
- Take stock: the board, GAP_PLAN.md, the inventory's loose ends, the plan sheet and Danny's words.
- Check our own record first: the D-notes, the derivation log and the locks.
- Research the literature and the newest data, opening the actual sources.
- Run a review pass, and repeat it until it finds nothing new.
- **Output:** the complete gap list.

## 2. Plan the build until null
- For each item write down:
  - the method (exact and fastest first);
  - its inputs and outputs;
  - the test (a lock first if it predicts anything);
  - its control (a known answer it must reproduce);
  - where it lives in the engine (a unit, a rail, a lens or a background job);
  - its cost in time.
- Order the items by lights freed per unit of effort, and cast the biggest net.
- Review the plan against the gap list and Danny's words until null, then save it in SIEVE_MASTER_PLAN.md before building.

## 3. Wire it up fast, efficient and accurate
- Lock first.
- Wire it into the engine, with an input key and a cache.
- Anything slower than about 5 s runs as a background job, one at a time (sieve.jobs).
- Use the fastest exact method.
- The control, parity, tests and teeth must pass, and a result never goes backward.
- Commit and push with the log entry; the docs refresh from the engine.
- Then loop back to Phase 1.

## Standing
- **Never stop.** Report at the end of a loop or at a real wall; "calculated but can't explain" is an acceptable report.
- **Hourly self-check.** Re-read this file and the plan sheet, confirm the work is on track, and re-arm the next check.
- **Honest labels.** derived, postulated, knob or declared.
- **Keep it cheap.** Low cost, high integrity.
- **Safety lines.** Never press Zenodo Publish, never type passwords, and the O3 count waits for Danny's go.
