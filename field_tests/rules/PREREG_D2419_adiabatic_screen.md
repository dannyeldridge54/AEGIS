# PREREG D2419 — fast screen of the D2418 two-object container (adiabatic tracking), locked 29 Nov 2026 ~04:45Z,
# BEFORE D2418 has reported its k = 3, k = 10 and soft-racetrack cases (only k = 0 and k = 1 are seen; they are calibration, not tests)

**Purpose (Danny 22:38 CST: use the engine way while the cloud run goes).** The engines need a fast evaluator for knob searches. D2418's
direct solve takes 30+ minutes per case. This screen replaces the time integration by the tracking (adiabatic) approximation and is judged
BLIND against D2418's remaining cases. Only if it passes may it drive a knob search (a later, separately locked D2420).

**Model.** Identical potential, path, units and cases as PREREG_D2418 (same file tools/bridge/two_object_handover.py supplies F_S(N), F_T(s), s*, K_rt):
V(s, N) = F_S(N) s^-3 + h F_T(s) + r_k(N) K_rt (s - s*)^2; canonical phi = sqrt(3/2) ln s.
**Method (no time integration).** On a grid of N (60 -> 0 e-folds before the end, step 0.01): s_min(N) = the minimum of V in s (bounded 1.01-40, warm-started);
m^2/H^2 = (s^2/1.5) V_ss(s_min) / (V_tot/3); tracking lag (over-damped) dphi = 3 (dphi_min/dN) / (m^2/H^2).
At the end of inflation F_S is removed in one step (as in D2418): the minimum jumps from s_min(0+) to s_min(after) = the minimum of h F_T + K_rt (s - s*)^2.
Predicted end size = s_min(after). Predicted leftover energy (inflation-height units) = (1/2) V_phiphi(after) (dphi_end + jump in phi)^2, with dphi_end the lag at N = 0+.
Non-adiabatic flag: if max over N of |d ln(m^2/H^2)/dN| > 1 or min m^2/H^2 < 9 while the ramp is on, the case is flagged NOT-TRACKING and no number is predicted.
**Predictions** for (h, k, K) = (0.1, 3, K0), (0.1, 10, K0), (0.1, 3, 0.01 K0) are written to field_tests/results/d2419_adiabatic_screen.json and
committed BEFORE D2418 reports those cases. (0.1, 0) and (0.1, 1) are computed too, as calibration (D2418 values already seen: k=1 miss -0.024%, leftover 0.10).
**Verdict (fixed now).** The screen PASSES as an evaluator if, for every blind case D2418 completes with solver status 0:
|predicted miss_pct - D2418 miss_pct| <= 0.1 percentage points AND predicted leftover within a factor 3 of D2418's (or both below 0.01).
FAIL otherwise; a FAIL means no knob search on this screen. Cases D2418 does not finish are not scored.
**One run.** tools/bridge/adiabatic_screen.py.
