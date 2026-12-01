# C294 deviations
- **D1 (speed, Danny 11:06; written before the slow run finished):** the board check runs in fast mode. The amplitude is profiled in closed form: χ² is exactly a parabola in A_s, read from three likelihood calls on one CAMB run. τ is held at its prior centre (at high ℓ only A_s e^{−2τ} is seen). That leaves 3–4 free nuisances and roughly 5× fewer CAMB calls.
- The locked verdict is still the slow run (C294_cmb.json). The fast run (C294_cmb_fast.json) is the cached check that U76 reads. It refits by itself in the background when the state of record changes. A stale cache shows EDGE, as the lock said.
- **D2:** the Nelder–Mead budget is 120 evaluations per fit. The lock did not state a number.
