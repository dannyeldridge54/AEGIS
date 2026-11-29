# PREREG D2612 — speed-up by the pattern (Danny 12:45: "zoom out ... increase the speed ... simplify it or integrate it"): the release residual is a universal response curve r(delta), computed once
Locked 29 Nov 2026 before computing. Supersedes D2611 (stopped after 3.5 min, no complete point; its goalposts are carried here).
Observation from D2605 (already in the record): the phase-1 residual r depends on the misalignment delta and NOT on m3/2 or the hand-over k while mu = m_vol/H_inf << 1
 (r = 2.868e-6 at 1%, 8.03e-4 at 10%, 0.196 at 50% for both 5e12 and 8.5e13 GeV, k = 1 and 3); only at the heavy end (mu ~ 0.94) does mu enter.
Plan (one lock):
 S1 response curve: phase 1 (D2605 engine with the uplift fix; beta 1.5, k 1; start at N = -1 at rest at phi_inf — the field is static during inflation, checked in S4) on a grid of 16 delta values
  (0.005 ... 0.6, log-spaced) at mu in {0.0566 (reference), 0.3, 0.94}; run in parallel (2 processes).
 S2 invariance check (the speed-up's precondition): mu = 0.00333 at delta in {0.01, 0.1, 0.3} must reproduce the reference curve to 1%.
 S3 everything else from the curve: for m3/2 in {5e12, 2e13, 8.5e13, 3.5e14, 1.41e15} interpolate r(delta, mu) (log-log in delta, linear in log mu), then phase 2 (D2610 fluids: inflaton decay at
  T_rh = 5e8 GeV, modulus decay (Z^2 + 1) m^3/(48 pi M_P^2), Z = 1) on a 200-point delta grid -> Delta N_eff(delta), D(delta); delta_max(m3/2) = largest delta with G2 (V windows) and G6 (D <= 1e3).
 S4 start check: one run per mu from N = -5 (as D2605) vs N = -1 must agree to 1% in r.
 GC compass (COMPASS_STANDARD): at delta in {0.01, 0.1, 0.3} and mu = 0.0566: V1 = S1 engine, V2 = analytic (sqrt(2/3) delta)^2/6, V3 = rotation over the 7 integrators (stop at 7 nulls); also fit r = A delta^n.
 G3 (frequency, same-time definition of D2610) on the reference runs.
Verdict: FAST-VALID (S2 and S4 pass; then the delta_max table and Delta N_eff(delta) are the result) / FAST-INVALID (fall back to per-mass runs).
Integration: the curve is saved as field_tests/results/d2612_response.json and exposed as tools/bridge/response_d2612.py:r_of(delta, mu) for the ladder scripts; indexed under hold/response.
