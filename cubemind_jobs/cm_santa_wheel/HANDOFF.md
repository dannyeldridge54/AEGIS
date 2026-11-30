# CubeMind handoff — Santa 2026 wheel (30 Nov 2026)
Danny's ask: keep the Santa solver running on this PC, with the lensing, compassing and cataloguing, and have CubeMind run it.
What it does: improves the best known program for each of the 1,000 Kaggle Santa 2026 puzzles (fewer instructions = better score). It starts
from the public frontier (125,293 instructions, 0 invalid, verified) and runs the wheel engine on CPU count - 2 workers.
How to run: run.py (job runner) or START_SANTA_WHEEL.bat (stand-alone). Length per run: config.json "minutes" (default 600). Re-run as often as
you like: it resumes from out/best_wheel.csv and the token memory, and appends a line to out/history.jsonl.
What CubeMind files after each run:
 - the JSON line under category search/santa-wheel;
 - out/summary.json (totals, new bests, attempts by compass direction);
 - out/tokens_merged.json = the move memory (which move shapes pay, per puzzle type) — this is the tokenised memory; keep it, it steers later runs
   if copied back as lns/tokens_shard*.json (the engine reads tokens per shard);
 - lns/PATTERNS.md / catalogue_shard*.sqlite = every attempt with compass markers (V1 type, V2 relation, V3 factor, compass state).
Compass markers per puzzle come from map_scored.jsonl (type classifier, link share, hidden-X cluster, smoothness) and compass_groups.json.
Rules:
 1. Never upload to Kaggle; never touch Danny's Kaggle account. New bests are copied to Desktop\AEGIS_dropbox\santa2026_wheel_best_<total>.csv.
 2. Never replace out/best_wheel.csv with anything longer or invalid (run.py enforces this).
 3. Keep the catalogue and history; do not delete raw rows.
 4. If CPU is needed for other work, stop with STOP_CUBEMIND.bat; the next run resumes.
Status at handoff: cloud tests (4 min and 110 min on 2 cores) — 0 new bests so far; the public programs are tight. This is a long-running lottery
ticket plus a catalogue of where they are tight.
