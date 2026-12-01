# PREREG C227 — engine upgrade loop (Danny 04:08 "Now upgrade system" / "Loop upgrading")

Locked 2026-12-01.

## Upgrades (one per step; each with a control and a teeth check)
1. Inflation branch 'blowup' in field.py. r, n_s and A_s/A_obs come from blowup.observables at the field's own Vol, W0, g_s, χ_geom and N_e (default 55). H_INF follows from r.
2. U4 is branch-aware. When the inflation thread carries its own n_s (infl_ns > 0), U4's n_s, r and running lights use it:
   - n_s: Planck 0.9649 ± 0.0042.
   - r: the registry r_95.
   - running: −(1 − n_s)²/2 against ACT 0.0062 ± 0.0052.
   - New light: light_cobe, from \|ln(A_s/A_obs)\| ≤ ln 3 IN, ≤ ln 10 EDGE.
   The other U4 terms (BBN, θ12, ...) are unchanged.
3. The SERAPIS N* math-domain error becomes a recorded wall: N* returns the sentinel 0.0, and the caller marks its lights OUT instead of crashing.
4. The U36 matter_asymmetry light goes OUT when the AD route is invalid (rotation_mechanism 0 and AD_tuning_P < 0.01). This replaces the C102 rule, which could only give IN or EDGE.

## Control
- Branch 'blowup' at the C224 point (one-host, g_s 0.084) must reproduce U65's numbers exactly.
- U4 with infl_ns = 0 must return exactly what it returned before.
