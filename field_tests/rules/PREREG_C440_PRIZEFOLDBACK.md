# PREREG C440 PRIZEFOLDBACK - run every prize problem and fold what stays unsolved back through the engine (written 4 Dec 2026 ~10:00Z, before computing)
Danny 03:46 CT: "Run and fold them in, I want them done." Standing label: running and folding completes the COMPUTATION; it does not prove any prize problem.
RUN: `python wheel.py prize` (7 Millennium + Beal + Collatz, C435/C439 rules unchanged), then `python wheel.py eft` (C436 fold-back of the Millennium residuals).
FOLD-BACK additions (eft_stage.prize, new):
 BEAL: number of common-factor solutions N(Amax) for Amax in {25, 50, 100, 150, 200} (x, y <= 7): law N = c Amax^k vs the generic cubic in ln Amax (BIC, > 2);
  the coprime count must stay 0 at every Amax (evidence only).
 COLLATZ: variance of the total stopping time in the C439 log-bins: random-walk law Var T = c ln n + d vs cubic in ln n (BIC, > 2); and the mean law re-read with the
  D1 convention (a vs 10.428).
TEETH: Beal N(25) found by the fold equals a direct recount; the Collatz variance of a planted Gaussian set with Var = 3 ln n recovers c = 3 within 5 %.
