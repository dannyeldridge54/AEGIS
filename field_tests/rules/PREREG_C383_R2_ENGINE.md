# PREREG C383 — the R2 engine (ledger + runner + predictor + sync + feeder), locked 2 Dec 2026 before delivery to the PC
Design: cubemind_jobs/wheels/R2_ENGINE_PLAN.md. Code: cubemind_jobs/wheels/r2engine/.
Gates for every task: lock (sha256 in locks.json), teeth per kind per worker (quintic 101/1/Yukawa; lead host 6000/43/2484; mod-p rank
self-test), golden task (P1 -> 35, [27, 32]) before a kind is enabled, validate (schema, ranges, two random draws agree).
Job pass: c1 every worker passed teeth + golden; c2 no task left claimed or failed; c3 queue empty at the end.
The predictor only orders the queue; no verdict is written by it.
