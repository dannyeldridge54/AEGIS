# PREREG D2614 — the D2612 plan run on the aegis_engine package, with the converged residual r_osc (volume + the bond's oscillating part, D2613) at m/H = 200
Locked 29 Nov 2026 before computing. Goalposts and verdict as PREREG_D2612_FAST_RESPONSE (S1 curve 16 delta x mu {0.0566, 0.3, 0.94}; S2 mu = 0.00333 invariance to 2% (was 1%: r_osc converges to ~2%, D2613);
 S4 start N0 = -5 vs -1 to 2%; S3 per mass {5e12, 2e13, 8.5e13, 3.5e14, 1.41e15} from the curve: Delta N_eff(delta), D(delta), delta_max (G2 V windows, G6 D <= 1e3); GC compass at delta {0.01, 0.1, 0.3}, mu 0.0566:
 V1 engine, V2 analytic (sqrt(2/3) delta)^2/6, V3 rotation over 7 integrators, 7-null rule; fit r_osc = A delta^n).
Also R-check: the package with r1 at m/H = 100 reproduces D2605 (done in D2613 diagnosis: 8.0349e-4 vs 8.034e-4) — counts as engine validation; field tree volume/volume_release/reheating -> 'validated' if S2 and S4 pass.
Every run stored in geometry/aegis_runs.sqlite (cache-first) under category hold/response.
Verdict: FAST-VALID / FAST-INVALID (as D2612).
