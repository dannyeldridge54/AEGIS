# R2 engine — one system, four parts, one ledger (plan, 2 Dec 2026, Danny 10:36: "plan it exactly, gates, implement, all in tandem, shares information, sorted properly")

## The shape
```
 CLOUD (has CYTools)                     PC (all cores)                                   
 ┌──────────────┐  task files   ┌──────────────────────────────────────────────────────┐
 │ FEEDER       │ ───────────▶  │ SYNC  ─▶  LEDGER (one SQLite file, WAL)  ◀─ PREDICTOR │
 │ makes tasks  │  (inbox/      │           tasks · results · cache · events  (reorders) │
 │ geometry,    │   queue/in)   │              ▲            │                            │
 │ periods      │ ◀───────────  │              │ claim      ▼ write                       │
 └──────────────┘  result files │           RUNNER: N workers (1 thread each)            │
                  (queue/out)   └──────────────────────────────────────────────────────┘
```
- **One source of truth: the ledger.** Every part reads and writes only through `r2sys/ledger.py`. Nothing passes results by memory between parts,
  so nothing gets confused: a task has exactly one state, a result has exactly one row, and both carry the task id.
- **Task states:** `queued -> claimed(worker, time) -> done | failed | rejected`. A claim is one SQL transaction (`UPDATE ... WHERE state='queued'`
  then check rowcount), so two workers can never take the same task. A claim older than its timeout returns to `queued` (crash recovery).
- **Sorting:** workers always take the highest `priority`, then the oldest. The predictor is the only part that changes `priority`.

## Parts
| Part | File | What it does |
|---|---|---|
| Ledger | `r2sys/ledger.py` | tables `tasks(id, kind, params, lock, priority, state, worker, t_claim, tries)`, `results(task_id, kind, ok, gate, data, seconds, t)`, `cache(key, blob)`, `events(t, who, what)`; WAL mode, busy timeout, atomic claim, stale-claim release |
| Kinds | `r2sys/kinds.py` | registry `kind -> (run, teeth, validate)`; today: `point_scan` (mass rank at an invertible point + every O3/O7 involution) |
| Algebra | `r2sys/algebra.py` | Milnor-ring blocks, Yukawas, characters (from r2_interior), with the RAM + disk cache; ranks by exact arithmetic mod p = 2^61 - 1 (fast; replaces sympy complex rank) |
| Runner | `r2sys/runner.py` | N = cores - 2 worker processes, OMP/MKL/OPENBLAS = 1 each; loop: claim -> gates -> run -> validate -> write |
| Predictor | `r2sys/predictor.py` | every 20 s: reads results, scores pending tasks (UCB on kind and point features: learned value + exploration), writes priorities |
| Sync | `r2sys/sync.py` | imports `queue/in/*.json` (from the cloud feeder) into the ledger; exports every new result to `queue/out/<task>.json` for the cloud |
| Feeder | `r2sys/feeder.py` (cloud) | writes task files: all invertible points (brute-force enumerated), later periods / Lefschetz / flux samples |
| Entry | `run.py` | starts sync + predictor (threads) + runner pool for `minutes`; prints one JSON line for CubeMind |

## Gates (a task's result is written only after all four pass)
1. **Lock gate:** the task names a PREREG file; its sha256 must match `locks.json`. No lock, no run.
2. **Teeth gate:** each kind's teeth run once per process at start (point_scan: Fermat quintic 101 / 1 invariant / Yukawa != 0; lead host
   |G| = 6000, dim R_30 = 43 = Poincare, Milnor 2484). A kind whose teeth fail is disabled; its tasks go to `rejected` with the reason.
3. **Cross-check gate:** the mod-p rank is computed with two independent random draws and must agree; P1 must reproduce C380/C381
   (35/43, 27/29, 32/36) - a golden task that runs first and halts the kind if it disagrees.
4. **Validate gate:** schema (required keys, integer ranks, rank <= dimension) before the row is written; failures are `failed` with the message.

## Cache (the RAM part)
- Two layers: per-process RAM (`functools.lru_cache` on block normal forms, residues, group elements) and the ledger's `cache` table on disk,
  so a block computed once (e.g. the x3^2x4 + x4^5 ring) is never recomputed by any worker or any later run.
- Keys are content hashes (polynomial string + weights + degree), so identical sub-problems are shared across points automatically.

## Predictor (the predictive part)
- Features per task: kind, point (h_inv, |G_SL/J|, block shape), involution. Target: progress score (rank / dimension; later: tadpole fit).
- Score = mean observed value for similar tasks + c * sqrt(log N / n) (UCB). Exploration keeps rare kinds alive; the score only orders work, never
  writes a verdict.

## Speed choices
- Exact rank mod a 61-bit prime instead of symbolic complex rank (the C382 P2 run took > 30 min in sympy; mod p is milliseconds).
- One BLAS thread per process; as many processes as cores - 2; work is independent per task.
- Ledger in WAL mode so readers never block writers; results are small JSON.

## Order of work
1. Build ledger, algebra (+cache, mod-p), kinds (point_scan), runner, predictor, sync, feeder, run.py. Teeth + golden task.
2. Test in the cloud: all 4 invertible points; P1, P3, P4 must equal the sympy results already recorded; P2 is new.
3. Deliver to the PC job folder (cm_r2_flux), replacing the old task list. Lock PREREG_C383.
4. Next kinds (each: lock -> teeth -> golden -> deliver): `periods` (LG-point Gamma series, hep-th/9308005) -> `flux_fit` (N_flux, g_s, W0 at
   the passing point P3) -> `higher_order` (cubic/quartic for leftover moduli) -> `lefschetz` (cloud, CYTools: h21_- of the twisted 6, Q_D3).
