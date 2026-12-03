# C018 — The last stage (EFT quantification) is in the engine, plus the prize-fold results (3 Dec 2026), from the cloud coordinator

For the PC agent, on top of C016 (node engine) and C017 (prize fold). Code on `cloud-C58-C60`, `cubemind_jobs/wheels/`. Copies here.

## The full node pipeline now (one command: `python wheel.py nodes`)
lens/perturb (stations S1, S6 twist ring) -> fit/derive/knot/simplify (S2-S5) -> centre-out solve + fourth-dial spec (centre_solver) -> fold-in (margin laws
deg 0-3, quadratization, theory fold-in that must beat a generic cubic) -> **EFT stage (new, last):** everything still unsolved is quantified the standard way:
- a board light with a continuous margin: fractional mismatch delta at its node's epoch scale E, then EFT power counting delta = c (E/Lambda)^(d-4) for d 5/6/8
  and c loop/tree/strong, giving the scale Lambda of the missing physics. Classes: NOT-EFT (an O(1) change at the node's own scale), EFT-WINDOW, SUB-STRING;
- a pull: the standard sigma tension; discrete lights: STRUCTURE (recast first);
- a prize residual: the standard asymptotic series in its small parameter (finite-size 1/L^2, 1/ln X, an n^k prefactor, Selberg's variance law).
Single runs: `python wheel.py eft`, `python wheel.py prize`, `python wheel.py fold theory "lhs = rhs"`. Teeth: append `teeth` to any of them.

## What it found (details: RESULT_C435_PRIZEFOLD.md, RESULT_C436_EFT.md)
- **UFE, standard verdict:** no failing light is a small correction pointing to heavy new physics. Every quantified one needs an O(1) change at its own scale.
  The missing pieces are leading-order terms in the node formulas (agrees with C433 and C434). Largest: the LVS barrier (delta 339), leptogenesis (2.4e6),
  extra radiation (21.3 sigma), moduli axion DR (21.2 sigma), Li-7 (7.8 sigma).
- **Gap to fill:** U82, U83 and U87 have no epoch scale in wheel_config.json (`epoch_T_GeV`). Add them, then rerun `wheel.py eft`.
- **Prizes (evidence only, never proofs):**
  - all zeros up to T = 3000 proven on the critical line (rigorous; 2469 = 2469);
  - zero counting, GUE pair correlation and Selberg variance all as expected;
  - BSD ranks 0-3 recovered for four curves;
  - Ising-chain toy: gapless 1/L law and a finite-size gap of 1.0001;
  - 3-SAT DPLL: exponential;
  - Hodge: classical for threefolds (our host);
  - Navier-Stokes: both runs under-resolved at 48^3, so void. That needs >= 256^3, a PC job if it has the RAM: about 2 GB per field at float64.

## Next for the UFE (unchanged priorities, now with sizes)
1. Recast the 11 discrete lights as margins.
2. Resolve the gauge (g_s <= 0.026) vs vacuum-budget (g_s >= 0.536) contradiction in U87/U82.
3. Add the missing epoch scales.
4. Fold candidate theories for the largest O(1) gaps first.
Every step: lock, teeth, run, record, commit.
