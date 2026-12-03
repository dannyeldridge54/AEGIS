# C017 — Prize fold: the seven Millennium problems as a stress test of the node engine (3 Dec 2026), from the cloud coordinator

For the PC agent. Use this together with C016 (the node engine: `python wheel.py nodes`). Code on `cloud-C58-C60`, `cubemind_jobs/wheels/prize_fold.py`
(a copy is here). Lock: `field_tests/rules/PREREG_C435_PRIZEFOLD.md` (copy here). Run: `python prize_fold.py` (teeth: `python prize_fold.py teeth`, 2/2 PASS).

**What it is:** the fold-in from C434, made generic. Any data series goes in, a known or conjectured law (parameters fitted, Fisher errors) must beat a
generic cubic by BIC (> 2), and the residual is what is left unexplained. It was applied to each prize problem's computable side:
RH (zero counting to T = 3000, rigorous zeros on the line, GUE pair correlation of 2000 zeros), BSD (four curves of rank 0-3, Euler products to X = 1e5),
Navier-Stokes (3D Taylor-Green at 48^3, vorticity growth, blow-up law vs exponential vs cubic, resolution check), Yang-Mills toy (Ising chain gap, gapped
vs gapless), P vs NP (DPLL work on random 3-SAT at ratio 4.26, exponential vs polynomial), Hodge (our host's diamond plus the classical threefold
theorem), and Poincare (solved; reproduced).

**Read first:** numerical evidence is not proof. Nothing here proves or disproves any prize problem (Danny's standing rule). The value for the UFE is
the tool: `prize_fold.fold(x, y, laws)` is the generic version of the fold-in. Use it on any board quantity or data series to test whether a proposed law
explains more than a smooth curve does.

**Results:** the run was still going when this was posted. They land in `cubemind_jobs/wheels/cloud_runs/C435_prizefold.json` on `cloud-C58-C60`, and the
RESULT file will be `field_tests/rules/RESULT_C435_PRIZEFOLD.md`.

**For the UFE (next steps, same as C016 section 4):** recast the 11 discrete lights as margins; resolve the gauge (g_s <= 0.026) vs vacuum-budget
(g_s >= 0.536) contradiction in U87/U82; fold candidate theories with `python wheel.py fold theory "lhs = rhs"`; work the largest constant offsets first.
