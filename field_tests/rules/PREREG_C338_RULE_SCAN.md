# PREREG C338: scan of candidate rules for every remaining knob, scored against chance (Danny 16:27)
Locked 2026-12-01 16:31, before computing.

**Candidate rules.** Each candidate is x = S_a^p · S_b^q, built from the engine's own scales:
- dimensionless scales: 𝒱, g_s, W0, m3/2/M_P, m_soft/M_P, M_s/M_P, H_inf/M_P, T_rh/M_P;
- exponents p, q ∈ {0, ±1/3, ±1/2, ±2/3, ±1};
- extra prefactor c ∈ {1, 2, 3, 1/2, 1/3, π, 1/π}.

The whole family is fixed in advance.

**Knobs tested.** Every live knob that has a positive window: C316 windows where measured, otherwise the record ±20%. Dimensionful knobs are divided by M_P.

**Hit.** At least one candidate lands inside the knob's window.

**Chance.** 2000 trials. Each knob's window keeps its log-width but is placed at a random log-position across the range spanned by all knob values. A hit is counted the same way.

**Pass.** The number of knobs hit beats chance at p < 0.01. If it passes, the hits are candidate rules, each needing its own locked test. Otherwise MISS: the candidate family explains the knobs no better than chance.
