# DEVIATIONS D2603
D1 (after the first run, before any rerun): code bug — the bracket-expansion loop for the critical inflation energy broke after one step ("while ...: hi *= 10; break"), so the bisection never bracketed the
 loss of the minimum and returned its upper bound (Vinf_crit = 100 V_barrier for p = 2) — the first output's Vinf_crit, m_vol_min, m32_min and verdict are INVALID. Fix: expand hi by x10 until the minimum
 is lost (cap 1e8 V_barrier), then bisect; the minimum search window is extended to [0.3, 1e5] x_min. No rule or tolerance changed; b = V_barrier/m^2 from the first run is unaffected.
