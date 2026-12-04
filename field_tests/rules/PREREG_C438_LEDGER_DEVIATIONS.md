# C438 LEDGER deviations
D1 (post-hoc, after the first full spin; disclosed): the INHERITED lights compared a prediction from declared inputs (omega_m, omega_b, Omega_L) with data using the
 data error only (plus 0.3 % on h r_d), ignoring the inputs' own errors (omega_m +- 0.0011, Omega_L +- 0.0073, omega_b +- 0.00011), which overstates every tension.
 Fix: the prediction's error is propagated from those three input errors (finite differences, uncorrelated - conservative where the real Planck correlation would
 shrink it) and added in quadrature to the data error, for H0_CMB, H0_local, H0_CCHP, Omega_m_DESI, hrd_DESI and age. First-spin states (before D1): H0_CMB EDGE,
 H0_local OUT, Omega_m_DESI EDGE, hrd_DESI OUT, age IN, H0_CCHP IN. No other light or rule changes.
