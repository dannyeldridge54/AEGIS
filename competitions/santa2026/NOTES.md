
## 30 Nov 2026 — layer stepping (what each layer needs)
- Cloud wheel 110 min stopped early at ~316k turns: 0 saved (public 125,293 unchanged).
- Ledger of the public programs: 26,898 landing steps (1 per target, irreducible) + 65,263 bridge steps whose value is handed on to later layers + 33,132 pure bridge steps used only inside their own layer.
- Fan-out: most bridge values are read 2–6 times later; the programs are a shared lattice, not independent per-target chains.
- lns/layer_step.py: exact MITM resynthesis of any window (2–5 steps) ending anywhere, keeping every handed-on register unchanged; searches 1/2/3-op replacements. Planted tests pass (6 -> 2). On public puzzles 1–15: 0 savings.
- Verdict: with hand-offs held fixed, every local layer is already tight. The gap to the leaders (~1,900) has to come from changing WHAT layers hand on (the shared base lattice), i.e. a global re-plan, not local steps.

## 30 Nov 2026 — bypass-and-delete filter (hand-off level)
- lns/bypass.py: delete a bridge step by rerouting every reader to a 1-op alternative with the same value; cascades; warm turns = equal-value rewrites. Control: saves 12 on 4 of our own puzzles. Public file: 0 on 18 puzzles.
- Instrumented (puzzles 101–106, 675 bridges with readers): readers that can be rerouted in one op ≈ 0 — only 5 of 675 bridges had all-but-one reader reroutable; 0 fully.
- Why: public values are ~50-bit numbers; an exact 1-op coincidence that reproduces a reader's value without the bridge essentially never exists. Any reroute costs ≥1 extra op, cancelling the deletion. Run stopped (near-zero firing rate).
- Verdict: exact-value-preserving filters (window, swap, bypass) cannot move the public file. Gains need changing values themselves (new generator chains per puzzle) = a global re-search.

## 30 Nov 2026 — public frontier 125,288 + field scan (connection points)
- Public dataset "Santa 2026 Elf Calculator: Programs + Experiments" (Asterios Panoras, Apache-2.0): best_programs.csv verified locally 125,288 / 0 invalid; delivered to dropbox. Includes elf_tools (C++ reverse-beam rebuilder elf_pair/elf_suffix, exact depth-4/5 DAG searches, resynth, jointcut) and an experiment log E01–E17 (most local ideas: no gain; helper-group joint rebuild E16: −1).
- elfwheel/elf_wheel.py: elf_pair under compass dials (V1 beam, V2 dense cuts+pairs, V3 helper groups), per-puzzle dial memory, catalogue. Control: −14 on two of our own programs. On 125,288: 0 gains in ~5.6k tries so far (first run had a pick bug that starved V2/V3; fixed, rerunning).
- field/field_scan.py — targets laid flat; axes X1 common factor (gcd ≥ 2^10), X2 near-multiple b = k·a + r (k ≤ 4096, |r| ≤ 4096), X3 common step, X4 exact divisor. Practice families: multiplicative ≈ 42 X2 edges/puzzle (affine chains), shared ≈ 6.5 X2 + 5.1 X1 (common-factor hubs), mixed ≈ 2, independent ≈ 0.
- field/edge_use.py — scored set: 12,041 X2 edges; 3,174 used by the 125,288 programs, 8,859 unused; 622 looked cheaper via a than b's private cone (optimistic).
- field/splice.py — exact test (drop what only b needs, splice b = a·k ± r where a, k, r are available, replay): 0 gains. Reason (300 edges): dropping a target frees only 0–3 steps (0: 129, 1: 102, 2: 65, 3: 4) because targets are themselves helpers for later targets; the a→b chain costs ≥ 2. The frontier's sharing web already harvests the field's connections.

## 30 Nov 2026 — whole-sheet lens with null controls (correction to the field scan above)
- Practice lower_bound = number of targets in 200/200 puzzles: trivial, carries no hidden-construction information.
- Factor lens vs same-size random control: smooth-target share multiplicative 0.72 (ctrl 0.60), shared 0.36 (0.24), mixed 0.17 (0.14), independent 0.05 (0.05) — mostly a size effect. Large primes shared between targets: shared family 23 vs 3 control (real), multiplicative 7 vs 2.
- CORRECTION: near-multiple 'split' edges (X2) in the multiplicative family are mostly chance: 42.0 real vs 35.5 control. Real signals after control: common factors X1 — multiplicative 4.1 vs 0.1, shared 5.1 vs 0.2, mixed 0.9 vs 0.2; X2 in shared 6.5 vs 1.6.
- Hub test (field/hub_splice.py): 1,822 unbuilt common-factor hubs (gcd ≥ 1024 of ≥ 2 targets, value never computed by the 125,288 programs). Exact routing (drop what only those targets need, build g in ≤ 3 ops, each t = g·m with m ≤ 1 op, replay): 0 gains. Hubs are large and not cheaply reachable; freed steps rarely exceed the cost.
- No sheet-wide pattern beyond per-family common factors was found; targets otherwise behave like same-size random integers.
