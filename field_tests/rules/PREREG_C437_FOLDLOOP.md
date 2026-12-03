# PREREG C437 FOLDLOOP - fold in, lens, fit, derive, perturb, fold back; built into the engine (written 3 Dec 2026 ~21:10Z, before any code or run)
Danny 15:03 CT: plan exactly how to fold each failure in; lens it, fit it, derive it, perturb it; every failure folds back in; then the engine has the capability.
Scope: every failing light on the live board at the lead (field.wire / spin_field, W0 3.789, g_s 0.1065), the 9 required failures first. Engine: new module foldloop.py + `python wheel.py foldloop [light]`.

STEP 1 FOLD (locate): node-local scan of the light's own unit (C436 S5 method, grid v0*10^e, e = -3..3 step 0.25). For every input that turns the light IN: the IN window [lo, hi]
  (bisection to 1% in ln v on each edge of the IN run nearest v0) and the requirement factor window [lo/v0, hi/v0]. Inputs ranked by |ln(factor)| (closest first).
STEP 2 LENS: factor library F = {(p/q) * pi^a * g_s^b * Vol^(c/3)}: p, q in 1..12 coprime or in the geometry integers {7, 12, 13, 36, 49, 72, 100}; a, b in -2..2; c in -3..3;
  plus instanton factors exp(-2 pi k/(n g_s)) for k = 1..3, n = 1..12 (and their inverses). Complexity = |a|+|b|+|c| + digits(p)+digits(q) (+2 for exp). Candidates = members inside the window, simplest first, max 5.
  Look-elsewhere guard: p_LE = fraction of 2000 random windows (same log width, centres log-uniform in [1e-3, 1e3], seed 437) containing >= 1 member of the SAME complexity or lower.
  LENS-HIT if p_LE < 0.05, else LENS-WEAK (a weak lens is reported, never used as evidence).
STEP 3 FIT: apply the candidate as a factor on that input, symbolic in (g_s, Vol), at 13 vacua (every 4th point of cloud_runs/C429/CURVE.json + the lead): the light must be IN at >= 90% of them -> FIT-OK, else FIT-FAIL.
STEP 4 DERIVE: never automatic. A FIT-OK lens hit emits a DERIVE TICKET: the form, its ingredients, the node formula it multiplies, and the literature question to settle it. Label CANDIDATE.
STEP 5 PERTURB: at the lead with the candidate on: g_s and W0 each +-5%, and each other input of the unit +-10% one at a time: IN at >= 80% of perturbations -> ROBUST, else FRAGILE.
  Board net: full board spin with the input forced to the candidate value (where the input is a board dial/value): change in OUT+EDGE count; > 0 = BREAKS (listed lights).
STEP 6 FOLD BACK (every failure goes back in, max 3 rounds per light):
  no single-input window -> pair scan of the two widest-swing inputs (step 0.5) -> windows from the pair -> back to STEP 2 on each;
  LENS-WEAK or FIT-FAIL or FRAGILE -> next candidate; candidates exhausted -> if the input is produced by an upstream unit, recurse into that unit with the window as its target (depth <= 3);
  BREAKS -> the broken lights join the same loop as a joint constraint; if no candidate satisfies both -> CONFLICT (recorded, like the g_s ladder);
  nothing flips anywhere -> STRUCTURAL, with a NEW-MECHANISM ticket listing the discrete switches that do flip it (if any).
Final status per light: CANDIDATE-FIX (lens hit, fit ok, robust, board net <= 0) / CANDIDATE-WEAK / CONFLICT / STRUCTURAL / UPSTREAM-<unit>.
TEETH (must pass before results are read): T1 planted: an IN light with a continuous input that flips OUT when that input is divided by 2 pi: the loop on the sabotaged unit must return 2 pi (or 1/(2 pi) form) as a LENS-HIT candidate.
  T2 negative: sabotage by a factor whose window holds no library member of complexity <= 3 -> the loop must NOT return a LENS-HIT of complexity <= 3. T3 p_LE for a window of zero width -> 0.
Labels: nothing here is DERIVED; CANDIDATE-FIX is a target with a simple form. No master value is refit. Outputs: cloud_runs/C437_foldloop.json, FOLD_LOOP.md; engine mode `wheel.py foldloop`.
