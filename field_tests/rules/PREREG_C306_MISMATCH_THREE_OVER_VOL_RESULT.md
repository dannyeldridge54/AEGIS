# C306 result: ADOPT (post-hoc postulate, on board survival only)
- **The rule:** Δ = 3/Vol = 7.230e-5. The fitted value was 7.533e-5, so this is a shift of −4.0%.
- **Board:** score 16 → 16. No light is worse and none is better.
- **Changes:** the dark proton goes from 5276 to 5169 GeV, and dwarf-core σ/m from 1.49 to 1.59 cm²/g (still IN).
- **Wiring:** added as the master rail `dark_seed_3vol` in field.py, wheel_config and sieve.rails. When the rail is on, dark_mismatch = 3/Vol and the dark wall still counts in the charge budget.
- **Record:** switching the state of record is held until the C296 MCMC reports the dark_mismatch posterior. If 3/Vol sits inside its 68% band, the record switches and dark_mismatch leaves the fitted list (27 → 26 knob-type numbers).
- **Label:** post-hoc. The coincidence Δ·Vol = 3.125 was noticed before the lock, so this is a postulate that survives, not a prediction.
