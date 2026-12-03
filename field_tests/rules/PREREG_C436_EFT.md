# PREREG C436 EFT - the last stage: quantify what is still unsolved the standard way, and put it in the engine (written 3 Dec 2026 ~21:10Z, before computing)
Danny 15:04 CT: whatever cannot be solved: fold it back in, lens, fit, derive, perturb, then as the last step use the standard ways of quantifying unknown
physics; then put that into the engine.
A UFE (failing board lights, from C434): for each failing light with a continuous margin m at the lead:
  kind bound/condition: fractional mismatch delta = e^|m| - 1 (the sieve margin is a log ratio when both sides are positive; labelled as that assumption);
  EFT power counting delta = c (E/Lambda)^(d-4) -> Lambda = E (c/delta)^(1/(d-4)), E = the node's epoch scale (wheel_config epoch_T_GeV), d in {5, 6, 8},
  c in {1/(16 pi^2) loop, 1 tree, (4 pi)^2 strong}. Class at d = 6, c = 1: NOT-EFT if Lambda <= E (an O(1) change at the node's own scale: a missing state
  or structure, not a small correction); EFT-WINDOW if E < Lambda < M_s (new physics between the node and the string scale can close it); SUB-STRING if
  Lambda >= M_s. kind pull: standard tension in sigma only (no Lambda: the datum's relative error is not carried in the margin). discrete: structure.
B PRIZE residuals (C435): the best law's residual is expanded in the problem's standard small parameter, order chosen by BIC (orders 1-4):
  YM toy: gap(L) = g + sum a_k / L^(2k) (finite-size scaling; PASS-evidence if the refitted g is within 2 sigma of the exact 2|1-h| = 1 at h = 0.5);
  BSD: ln P = ln C + r ln ln X + sum b_k / (ln X)^k (rank re-read); PNP: ln W = lc + b n + k ln n (prefactor); RH: S(T) = N(T) - smooth law: mean and the Selberg
  variance law Var S ~ (1/(2 pi^2)) ln ln T checked in 4 windows (evidence of statistics only).
TEETH: planted delta = (E/Lambda0)^2 with E 100, Lambda0 1000 -> Lambda = 1000 (1e-12); Weinberg seesaw: m_nu = v^2/Lambda (d = 5) with v 246 GeV, m_nu 0.05 eV
  -> Lambda 1.21e15 GeV (1 %); planted residual a/L^2 + b/L^4 -> order 2 found. Labels: Lambda values are the standard size estimate of missing physics, not derived.
Engine: eft_stage.py, wheel mode `python wheel.py eft`, appended to `python wheel.py nodes`. Outputs cloud_runs/C436_eft.json, EFT_STAGE.md.
