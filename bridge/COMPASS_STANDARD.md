# Compass standard — triangulation with rotation, on every engine result (Danny, 29 Nov 2026 12:35: "do the compassing effect on all of them, the triangulation ... make that part of our standard going")
Applies to every locked engine run from D2611 on. Written into each PREREG as goalpost GC.
1. Three vectors for every reported quantity Q:
   V1 = the engine (full dynamics, as locked);
   V2 = the analytic route (closed-form estimate from the record's formulas);
   V3 = an independent numerical route (a different integrator / step / the reverse run from the endpoint).
2. Compass reading: centre = median(V1, V2, V3); spread = max |Vi - centre| / |centre|; direction arrows: up/down for V2 and V3 relative to V1 (which way the correction points).
3. Rotation: each round re-computes V3 with the next integrator in the cycle (Radau -> BDF -> LSODA -> DOP853 -> Radau at rtol/10 -> BDF at rtol/10 -> LSODA at rtol/10). A round is NULL if the centre moves by < 1% of itself.
   Stop after 7 consecutive NULL rounds (Loom rule) or when the cycle is exhausted (then report "rotation exhausted, last centre move = x%").
4. Verdict per quantity: TRIANGULATED (spread <= the locked tolerance, default 10%) / SPLIT (spread larger — name the outlier vector and its direction; the outlier is the next thing to fix).
5. Every compass reading is hashed (first 12 hex of sha256 of its sorted JSON) and filed with the run in the catalogue, category "<run category>/compass".
6. A failed analytic vector (V2 far from V1 and V3) is a finding about the estimate, not about the engine — it is recorded as a correction (D###a) to the estimate's note.
