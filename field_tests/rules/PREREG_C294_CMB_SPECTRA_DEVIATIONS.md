# C294 deviations
- **D1 (speed, Danny 11:06; written before the slow run finished):** the board check runs in fast mode. The amplitude is profiled in closed form: χ² is exactly a parabola in A_s, read from three likelihood calls on one CAMB run. τ is held at its prior centre (at high ℓ only A_s e^{−2τ} is seen). That leaves 3–4 free nuisances and roughly 5× fewer CAMB calls.
- The locked verdict is still the slow run (C294_cmb.json). The fast run (C294_cmb_fast.json) is the cached check that U76 reads. It refits by itself in the background when the state of record changes. A stale cache shows EDGE, as the lock said.
- **D2:** the Nelder–Mead budget is 120 evaluations per fit. The lock did not state a number.
- **D3 (12:06, after both runs):** the fast cached check (D1, with proper one-sigma first steps) gives Δχ² = 3.19 (IN). The slow run gave 8.57 (EDGE), but its optimiser hardly moved: Nelder–Mead's default first step from zero is about 0, so ΛCDM stopped at its start and the UFE fit ran out of budget.
  - The locked verdict is not overturned by the fast number.
  - The locked method is being rerun with one-sigma first steps and 250 evaluations (job cmb_slow, output C294_cmb_slow2.json). That rerun decides: EDGE stands unless it gives Δχ² ≤ 4.
