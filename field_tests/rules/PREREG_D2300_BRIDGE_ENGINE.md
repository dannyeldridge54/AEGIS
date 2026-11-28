# PREREG D2300 — Bridge Engine v1: all rows in one registry, every computable check run in one pass (locked 28 Nov 2026, before any run)
Asked by Danny 10:42: put the rows into an engine like the rings and test everything at once. Frame: D2297 (bridge / span / X), D2298, D2299.
Tool: tools/bridge/bridge.py + tools/bridge/rows.json (rows 1-100, each with bin SPAN / SUPPORT / BREAKER / X, status from the D-notes, optional check id).
Rows without a computable check keep their note status and are listed as "no engine test yet". The engine never upgrades a status by itself.
## Checks and pass rules (fixed now)
- K1 scoreboard_base: thresholds.evaluate(0,0). PASS if lnL reproduces -9.80 within 0.02 (D2284). Report terms within 1 and 2 sigma.
- K2 scoreboard_Btilde: evaluate(-3.54, 0). PASS if lnL reproduces -0.88 within 0.02. (Exploratory input; no evidence credit.)
- K3 number_field_lock: enumerate integer (r,s,u,v), |entry| <= 6, det != 0; S = (rU+s)/(uU+v) with Im S > 0, reduced to the SL(2,Z) fundamental domain
  (tolerance 1e-9). (a) U = i: count S equivalent to rho. Prediction 0. Verdict "lock i->rho IMPOSSIBLE" if 0, "POSSIBLE" otherwise (then D2299 is wrong and
  gets a correction note). (b) U = rho: count S equivalent to rho, by |det|; report only. (c) U = i: count S equivalent to i; report only.
- K4 chain_reproduce: rebuild the 8-site benchmark exactly as benchmark_model.py defines it (N=8, q=1.6, a0=1, m5=0.2); PASS if max |mass - csv| < 1e-9
  and max |endpoint_weight - csv| < 1e-9.
- K5 chain_is_clockwork: physical site profile of the lowest mode, phi_j = O_j0/sqrt(cell_j). PASS if every adjacent ratio phi_{j+1}/phi_j is within 5% of
  1/q = 0.625 (clockwork localisation, D2298's identification); FAIL otherwise. If FAIL, D2298's "exactly this class" is corrected in a note D2298a.
  Also report max |phi_j/phi_0 - 1| (flatness).
- K6 conv_params: Q_inst(rho) = exp(-2 pi sqrt3/2), Q_inst(i) = exp(-2 pi), Q_gauge = (1/28)/(4 pi), Q_tilt = C = 8.0e-7, Q_string = g_s = 2/sqrt3.
  Each PASSes if < 0.1. Report count.
- K7 E32_series: instanton terms t_N = 16 pi sqrt(y) N sigma_{-2}(N) K_1(2 pi N y) cos(2 pi N x), N = 1..4, at rho (x = 1/2, y = sqrt3/2) and i (0, 1).
  Validation first: E(tau) = E(-1/tau) at tau = 0.3 + 1.1i to 1e-8 with 12 terms (if this fails the check is INVALID, not rerun without DEVIATIONS).
  PASS if |t_{N+1}/t_N| < 0.1 for N = 1, 2, 3 at both points. Also report (sum of instanton terms)/(zero-mode part).
- K8 fair_score (descriptive, no pass rule): n1 = scoreboard terms with |pull| <= 1 at base; dials_min = sum of fitted_knobs n in bloom_data.json;
  dials_max = dials_min + 7 (edge numbers not in that list: C, Btilde, W0 prefactor/k, dark-photon eps, thread start, D, V_Lambda). Report n1/dials_min and
  n1/dials_max, and the same with the 2-sigma count.
## Output
field_tests/results/d2300_bridge_engine.json and a printed board: counts by bin and status, the breaker list, check verdicts, rows with no engine test.
## Rules
One run. Any fix goes in PREREG_D2300_DEVIATIONS.md before a rerun. A FAIL stays a FAIL. Row texts in rows.json are short labels copied from D2289, D2291,
D2293, D2295, D2296, D2299; if a label is wrong it is corrected by note, not silently.
