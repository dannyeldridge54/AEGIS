## S1 (29 Nov 2026) — shared hidden values: PASS (locked PREREG_S1_hidden_X.md)
Share of puzzles with one hidden X carrying >= 3 targets as t = k*X + r (k <= 4096, |r| < X/4096):
shared 70.6% (max 8 targets) | mixed 29.2% | multiplicative 5% | independent 0.0% (null) | scored 25.5% (max 11, mean 2.17).
Method refs: Howgrave-Graham approximate common divisors; Cohn-Heninger arXiv 1108.2714; Galbraith-Gebregiyorgis-Murphy LMS JCM 2016.
Next spoke (v8): build X once into a kept register; each cluster target = ACC from X*k + r (2-4 instructions instead of ~9).
## Map of the full scored set (29 Nov 2026) — patterns/map_summary.json (per-puzzle map kept local, not committed)
Type classifier (kNN on 9 markers, trained on labelled practice): leave-one-out accuracy 0.80. Predicted scored mix and cost of the current net:
independent 232 puzzles, 11.6 instr/target, 77.2k total (31% of score, no hidden structure: the hard floor)
mixed 210, 10.2/target, 61.5k | multiplicative 336, 7.0/target, 57.2k | shared 206, 8.9/target, 52.3k (83% carry a hidden X >= 3) | tiny 16
## v8 (29 Nov 2026) — hidden-X spoke: -0.2% vs v7 on practice sample (shared -0.6%)
Why small: the recovered X is usually ~ one of the targets (k = 1, residual 2-16 bits), so v7's target-to-target relation
edges already captured most of it. Hidden-X is real but not the lever. Kept in code, default on.
Wall: chain programs (ACC = ACC op register) carry at most ~7.6 bits/instruction (log2 of 4 ops x 48 registers); we run at
~4.1 bits/instruction on independent puzzles (47.5 bits at 11.6 instr/target). 123,456 total needs ~9.5 bits/instruction,
above the chain ceiling, so it needs tree-shaped expressions (both operands free registers) plus dynamic registers.
## Compass over the scored set + split check (29 Nov 2026)
Compass: V1 kNN type, V2 relation geometry, V3 factor geometry. Triangulated shared 86, triangulated independent 63, majority 595, split 240.
(Flaw: V2 has no multiplicative vote, so multiplicative never triangulates.)
Split vs controls (mean per puzzle):            primes obs/exp   2-adic zeros  longest relation chain  chain>=3
 triangulated independent (null)                 0.028/0.027       1.02          1.1                     0%
 split                                           0.033/0.044       1.43          2.4                     35%
 triangulated shared                             0.021/0.040       1.69          5.0                     99%
Divisible-by-a-seed is mostly chance (1.3-1.4x, from small seeds); no seed >= 50 divides targets above chance.
Reading: split puzzles are built (fewer primes, extra factors of 2) and a third carry relation strings; independent = truly random.
## Unravel probe: deeper (multi-step) links (29 Nov 2026) — NULL, plus an artifact caught
Raising the ratio search from q <= 2^12 to 2^20 first showed multiplicative 7.8% -> 66% of pairs linked. ARTIFACT: multiplicative
targets are small (11-36 bits), so q ~ a gives X = 1 trivially. With the hidden base forced >= 2^20:
 q <= 2^12: indep 0.3% | mixed 2.1% | multi 0.5% | shared 6.6%;  q <= 2^20: 0.5% | 2.1% | 0.5% | 6.7%.
So links are one-step only (no deeper hidden ratios), and the multiplicative share in the earlier pair scan (7.9%) was mostly
this artifact; shared (~6.7%) and mixed (~2.1%) are robust. Solution-pattern scan: our programs spend ~4.7-5.3 bits per
instruction on every kind of target (string, smooth, rough) and 44 setup instructions per puzzle (18% of the score).
## Number / multiplier / variable lens (29 Nov 2026)
Divisor enrichment over chance (targets divisible by d vs 1/d): built types carry highly composite divisors at 7-18x chance
(practice shared 864 18x, 756/840/672/900 ~14x; multiplicative 720/960/1008/840 ~15x; scored shared 720/792/960/1008/840 ~10x);
independent control: none. Mod 32 residue 16 at 1.5-2.2x (exactly four factors of 2). No other additive residue above chance.
Coverage is small: targets divisible by one of our HC multipliers >= 240: shared 7.5%, multiplicative 7.3%, mixed 5.2%, control 1.6%.
Reading: the generator multiplies by highly composite numbers (why the HC wheel gave -8%); several enriched ones are missing
from our list (576, 672, 756, 792, 864, 880, 896, 924, 936, 952, 960, 968, 980, 1008 partly). Seeds carry nothing above chance.
## S2 (30 Nov 2026, loop tick 4) — two hidden values t = h_a*h_b + z: FAIL as locked (PREREG_S2_two_hidden.md)
Pairs sharing a factor >= 2^20 after offsets |z| <= 16: independent 0.106% (= predicted chance 0.1%, null calibrates),
mixed 0.22%, multiplicative 0.26%, shared 0.89% (8.4x chance), scored sample 0.36%.
Rule needed >= 5x the null AND >= 1% absolute: shared passes the ratio but not the 1% floor -> FAIL.
FLAG: a real but thin pool structure in shared puzzles (< 1% of pairs); not a route to a 2x score.
## Solution-pattern rescan on the 226,493 net (30 Nov, loop tick 5)
Scanner fix: setup = instructions before the first target appears (v11 anchors write into registers 44-46, which the old d < 46 rule miscounted; first rescan showed a false 108 setup).
Instructions per target, old net (248,224) -> new net (226,493):
 split:  string 7.00 -> 5.39 (-23%), smooth 6.67 -> 6.30, rough 8.57 -> 8.05; setup 44 -> 44
 shared: string 7.39 -> 5.36 (-27%), smooth 7.70 -> 7.17, rough 8.54 -> 8.04; setup 44 -> 46
 independent: rough 11.41 -> 10.34 (-9%); setup 44 -> 50
String targets now run at 6.6-7.1 bits/instruction (structure used); rough targets still ~5.0 bits/instruction (the ceiling problem).
## Wheel + stairs over the 223,453 net (30 Nov 2026)
Overall 995,267 target bits / 223,453 instructions = 4.45 bits/instruction (setup included). 123,456 needs 8.06 — above the 7.6 chain ceiling.
Bits/instruction by type (median / p90 / best): independent 4.47/4.64/4.86, mixed 4.41/4.79/5.41, multiplicative 4.03/4.35/4.67, shared 4.80/5.73/6.74.
Tight spread inside each type -> the limit is the solver's program shape, not the puzzles.
Stairs (each puzzle lifted to a percentile of its own type): p50 218k, p75 213k, p90 206k, p99 194k. Tuning the current shape tops out near 190-195k;
123,456 needs a different program class (tree-shaped, two free registers on most instructions).
## Register redesign step 2: exact tree search (30 Nov 2026) — mitm.py
Levels of single-register trees from the register set (k instructions): sizes ~[45, 1.0-1.5k, 25-50k, 0.3-0.9M] — the value limit and
dedupe keep them far below the counting estimate (184x per level), so trees cannot reach 40+ bit targets in <= 7 instructions.
Probe vs beam on the same registers (2 practice puzzles per type, 12 targets each): independent 0%, mixed -0.5%, shared -3.2%,
multiplicative -6.6%. Wired into v16 as a per-target candidate (t = X op Y, X in ACC, Y in the scratch register). A/B running.
## Public frontier (30 Nov 2026)
Kaggle public notebooks sit at LB 125,293 (several tied). Downloaded the submission.csv output of goodpjw2008 "Santa 2026 | Triwalk Live
Annealing | LB 125,293" (public notebook output; file kept locally, not committed). Our scorer: 125,293, 0 invalid. Net with our 223,453:
public wins all 1,000 puzzles (our programs are 1.00-2.61x longer, median 1.82x). Our dead-code pass saves 0 on it.
Shape of the public programs: value-DAG, not accumulator chains — ops / 3,184, + 42,816, - 38,768, * 40,525; ~38 registers written per
puzzle; squares and products of intermediates (x*x, x*y), differences of built values; ~7.9 bits/instruction overall.
Correction: my earlier claims that the current approach tops out ~194k and that 123,456 needs an unreachable 8+ bits/instruction were
too pessimistic for value-DAG programs; public programs already run at 7.9. 123,456 = 1.5% below the public frontier.
## Local search on the public 125,293 programs (30 Nov 2026) — nothing found
- rewire.py (full DAG rebuild): invalid — public programs recompute values on purpose to stay within 48 registers; merging them overflows.
- swap.py in-place moves (registers untouched, dead code removed, scorer-verified): one-instruction rebuild of any value from the current
  register snapshot (~14 alternatives per program) and two-instruction rebuilds: 0 savings on 50 and 15 puzzles respectively.
- The public frontier notebooks ("Verified Frontier") already take the per-puzzle minimum across public outputs, so netting more public
  files is expected to give ~0.
Reading: the public programs sit at a local optimum for cheap moves; going below 125,293 needs heavy search (large-window exact
re-synthesis, CP-SAT recombination, long annealing in compiled code) — what the top teams are spending compute on.
## Wheel engine (30 Nov 2026) — continuous pulsing search with compass, catalogue and token memory (wheel_engine.py)
Turns over all puzzles; each visit pulses COOL (accept shorter/equal) / WARM (also +1 at T = 0.6); compass picks V1 plain rebuild,
V2 relation lens (v = (a*p + e)/q), V3 factor lens (v = s*r) by UCB on per-type token memory; every attempt logged to SQLite;
PATTERNS.md auto-written; best-per-puzzle only replaced by valid, strictly shorter programs.
Lens-guided single pass (lens_lns.py) over the public 125,293: 5,524 relation rebuilds on 30 puzzles, 0 shorter (mean +0.18).
4-minute wheel test: 0 new bests; found and fixed a flaw — V2 counted identical re-writes (p = q = 1) as sideways moves (330k), biasing
the compass. Launched 2 shards x 110 min from the public 125,293 start.
