# PREREG D2533 — Set 1 of the v6 run plan: V2 (one Delta N_eff number) + V8 (second-order fitter)
Locked 29 Nov 2026 before any computation.

## Part A — V2
Reading fixed before computing: v6's visible gauge kinetic function f_vis = T_vis + 9 tau sits on ONE Kaehler modulus of a toroidal
orientifold, K = -ln(T + Tbar) for that modulus -> n = 1 in D2519's table; the size modulus is heavier than 30 TeV (H7) and the gauginos are
~TeV (wino 0.687 TeV), so the gaugino channel is OPEN. D2519 row n = 1, open: Delta N_eff = 0.08-0.09.
Compute: the layered engine evaluator (tools/rings/layered_d2516.py ev) at the geometric threshold (alpha_s = 0.1175, Delta3 = 1/0.11446 - 1/0.1175)
with Delta N_eff = 0.080, 0.085, 0.090.
PASS: for all three, no goal unmet (every pull |p| <= 2, no FAIL). FAIL otherwise. Report pulls; no re-tuning.

## Part B — V8
Fitter2 = the D2510 fitter's potential, but (i) Hubble epsilon at second order, eps_H = eps_V - (4/3) eps_V^2 + (2/3) eps_V eta_V
(Liddle-Parsons-Barrow 1994), (ii) e-folds dN = dphi / sqrt(2 eps_H), (iii) end of inflation where eps_H = 1, (iv) n_s = 1 - 2 e1 - e2 and r = 16 e1
with e1 = eps_H and e2 = d ln e1 / dN (same definitions as the D2510 tester). Tester = D2510's tester unchanged (exact background).
Branches a, b, c, d, untilted, N* = 50 and 55.
PASS: |r_fit2/r_test - 1| < 0.05 AND |n_s,fit2 - n_s,test| < 1e-3 for all 8 cases (the D2510 R1 rule, unchanged). FAIL otherwise.
If FAIL: the fitter cannot be fixed by the next order; lesson recorded (the engine must use the exact background, as rings.pattern already does).
One run. Fixes only via a DEVIATIONS file written before any rerun.
