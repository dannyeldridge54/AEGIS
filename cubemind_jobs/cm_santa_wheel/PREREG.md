# PREREG cm_santa_wheel (locked 30 Nov 2026, AEGIS cloud session)
Question: starting from the best program per puzzle (public frontier 125,293, or this job's own out/best_wheel.csv), does the wheel engine
(pulsing COOL/WARM local search; compass V1 plain rebuild, V2 relation lens, V3 factor lens; UCB on token memory) find shorter valid programs?
Pass checks (fixed before any run):
 c1_ok: every program in out/best_wheel.csv is valid under src/scorer.py (0 invalid).
 c2_ok: end total <= start total (the best file never gets worse).
 c3_ok: the catalogue recorded > 0 attempts.
Saved instructions are reported as measured; no target is promised. Re-running the job is the intended use (it resumes); each run appends to
out/history.jsonl. Nothing is ever submitted to Kaggle by this job — Danny uploads by hand.
