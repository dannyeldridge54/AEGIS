# PREREG C329: every remaining knob on one 0-to-infinity ladder (Danny 15:17)
Locked 2026-12-01 15:20, before computing.

**Map.** For each live knob with a positive value, take p = ln(x) / ln 𝒱, where 𝒱 = 41491 is the engine's volume.
- The knobs are taken at their record values.
- Dimensionful knobs (MN2, MN3, in GeV) are first divided by M_P.
- On this map, 0 → −∞, 1 → 0 and ∞ → +∞.

**Hit.** |p − k/6| × ln 𝒱 ≤ 0.15 for some integer k, i.e. within 15% of a sixth-power of 𝒱. Sixths cover halves, thirds and sixths.

**Chance.** 20,000 draws, each knob's value drawn log-uniform within its own measured window (CONTAINERS / C316) and scored the same way. The chance draws use the same windows as the real values, so the test checks whether the fitted points pick out simple fractions more often than their windows would by accident.

**Pass.** p < 0.01. If it passes, the knobs share one ladder. Otherwise MISS.
