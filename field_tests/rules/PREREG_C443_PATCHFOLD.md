# PREREG C443 PATCHFOLD - fold a derived term into a unit and score it on the whole board (written 3 Dec 2026 ~22:00Z CT 15:50, before code or run)
Purpose: the ingredients from C442 need leading-order terms; literature agents return candidate terms. PATCHFOLD is the engine step that folds a candidate in.
A patch module declares: PATCH = {unit: wrap} (wrap(fn) -> new fn with the same inputs/outputs), LABEL (DERIVED / CONDITIONAL / ESTIMATE), SOURCE (arXiv + eq), KNOBS (free numbers, listed),
and SELFCHECK() -> bool (reproduces a published number).
F1 gate: SELFCHECK must pass, else the patch is refused.
F2 score at the lead: full board with the patch: lights fixed, broken (lead-IN lights that break), net; H1b chi^2 not recomputed here (reported if the board exposes it).
F3 across vacua: the patched unit's lights at the 13 C437 vacua - fraction IN.
F4 perturb: g_s and W0 +-5% - patched lights stay IN at >= 80%.
F5 fold-back: if a patch breaks lead-IN lights, those go through the C437 fold loop on the patched board (reported).
Verdict per patch: ACCEPT-<LABEL> (fixes >= 1, breaks 0, F3 >= 0.9, F4 robust, no KNOB) / ACCEPT-WITH-KNOB / PARTIAL / REJECT. Nothing enters live_board.py without a separate lock naming the patch.
TEETH: T1 identity patch (wrap = identity) -> net 0; T2 a planted breaking patch (forces one IN light of a unit to OUT) -> reported as broken, verdict REJECT; T3 a patch with a failing SELFCHECK is refused.
Engine: patchfold.py, `python wheel.py foldpatch <patch.py> [...]`. Outputs: cloud_runs/C443_patchfold_<name>.json, PATCH_FOLD.md (appended).
