# D2288 DEVIATIONS (written before the rerun, 28 Nov 2026)
1. The first run crashed before producing any output: the Nelder-Mead search stepped to y <= 0, where E is undefined (math domain error).
   Fix: the search objective returns a large penalty (1e6) when y <= 0.05 or |x| > 0.6. No result had been seen; predictions and pass criteria unchanged.
