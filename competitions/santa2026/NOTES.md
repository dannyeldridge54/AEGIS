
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
