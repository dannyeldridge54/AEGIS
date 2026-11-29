# DEVIATIONS for PREREG_D2559_HOLD_ENGINE (written before any rerun)
D1 (run 1 crashed with an OverflowError at huge tau_b during Nelder-Mead, before any output): guard — V returns "outside" for tau_b > 1e12 or tau_s > 1e4 (Vol > ~1e17, far beyond the 1e7 cap already in the lock). Nothing else changed.
