# C290 result: flavour on the matter-generation ladder (run 2026-12-01, after lock 9efe166)

**Verdict: MISS, as predicted.** The flavour numbers do not ride the matter-generation ladder with one volume.

## Exponents
Each ratio written as Vol^(-p) at the derived Vol = 41491:

| Ratio | p |
|---|---|
| u/t | 1.113 |
| c/t | 0.527 |
| d/b | 0.655 |
| s/b | 0.374 |
| e/τ | 0.770 |
| μ/τ | 0.266 |
| θ12 | 0.140 |
| θ23 | 0.298 |
| θ13 | 0.527 |

## Scored tests (tolerance 0.15 in ln)

| Test | Lattice 1/4 | Lattice 1/6 |
|---|---|---|
| H1 (Vol fixed) | 0 of 9 hits | 1 of 9 (d/b) |
| H2 (Vol free) | best 4 of 9 at Vol = 5.5e4 (random sets average 3.8; corrected p = 1) | best 7 of 9 at Vol = 3.6e3 (random sets average 4.9; corrected p = 0.085) |

- H2 on the 1/6 lattice is the closest call, but it does not pass p < 0.01.
- Its volume (3.6e3) is also 12× below the derived one, so it could not be adopted without breaking the Vol-held lights.

## Robustness read (tolerance 0.30)
- H1 gets 4 of 9 on each lattice (corrected p = 0.30 on 1/4).
- H2 does not pass either.
- The verdict does not change.

## Exploratory (not scored)
- **Generation step k = ln(m1/m2)/ln(m2/m3):** up 1.11, down 0.75, lepton 1.89. There is no single spiral pitch across the sectors.
- **Heavy neutrino partners:** M_N3 = m32·Vol^(-0.145) and M_N2 = m32·Vol^(-0.065). These are not ladder rungs; the "m32/5, m32/2" pattern stays a pattern only.
- **Coincidence:** c/t and θ13 share p = 0.527, i.e. |V_ub| ≈ m_c/m_t at M_Z. This is a known numerical near-equality, recorded and not claimed.

## Reading through the unfolding lens
- The single point's unfolding (Vol) generates the SCALES: M_s, m32, the soft scale, the dark wall and the reheat temperature all sit on Vol powers.
- It does not generate the HIERARCHY inside a family. That needs a second ingredient, the lock that picks which modes couple at the point (U24's lock-and-key). Three ways of reading it have now failed:
  - one Vol power (C290);
  - single theta steps at ρ (D1824);
  - the T⁶ product ladder, which is vacuous (D1825).
- **What is left:** the explicit dP3 quiver Yukawas, i.e. the intersection and flux numbers at the singularity. These fix the labels (n1, n2, n3) independently and can be computed rather than fitted. That is the next flavour step (G48), and it needs its own lock.
- The flavour knobs stay. The flavour count is unchanged: 14 knobs hold 11 lights.
