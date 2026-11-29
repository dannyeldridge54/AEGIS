# DEVIATIONS D2605 (also applies to the D2603 and D2604 scripts)
D1 (after 12 of 18 runs, which are VOID): the "uplift to zero" used u = -V0(x_AdS) x_AdS^p, i.e. V(x_AdS) = 0 at the AdS point — but the uplift moves the minimum, so the uplifted potential still had a
 NEGATIVE (AdS) minimum near 1.1 x_AdS; the volume rolled into it, H^2 -> 0 and every run crashed (r_end < 0, no oscillation). The same wrong uplift sits in D2603 and D2604 (their m^2 was taken at a point
 with non-zero slope). Fix: proper Minkowski uplift — solve V0(x) + x V0'(x)/p = 0 for the uplifted minimum x_up, u = x_up^{p+1} V0'(x_up)/p, so V(x_up) = V'(x_up) = 0.
 Result: x_up = 1.728 x_AdS = 1.920e4 (p = 2) and 1.260 x_AdS = 1.400e4 (p = 4/3). x_min := x_up everywhere. m_vol = 0.348 m3/2/sqrt(1.11e4) kept as locked (flagged). No goalpost changed.
 D2603 and D2604 are re-run with the fix (as D2603b/D2604b), D2605 re-run in full.
