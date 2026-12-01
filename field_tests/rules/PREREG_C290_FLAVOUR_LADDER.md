# PREREG C290: do the flavour numbers ride the matter-generation ladder? (locked 2026-12-01, before running)

Danny 09:50: "matter generation scaling … connect it through that … the lens of the scalar field unfolding from a single point."

## The lens, in the engine's terms
- The single point is the dP3 singularity that hosts the visible quiver; the volume Vol is how far the field has unfolded from it.
- The matter-generation ladder (C192/C195) puts each generated scale on a power of Vol below the gravitino:
  - M_s ~ M_P Vol^(-1/2);
  - m32 ~ M_P Vol^(-1);
  - the sequestered soft scale m32 Vol^(-3/4) (seq_power 0.735);
  - the dark wall m32 Vol^(-p_D), with p_D tested on 1/2, 3/4, 1, 3/2, 2.
- The ladder step is 1/4 in the power of Vol. Thirds and halves of the KK ladder give a 1/6 step.
- **Hypothesis H.** The flavour hierarchy is the same unfolding: every flavour ratio is Vol^(-p) with p on the ladder lattice.
  - If it holds, the 14 flavour knobs collapse to integers and the flavour gap (G48) closes through the ladder.

## Data
Nine ratios, from data_registry.json at M_Z (SM MS-bar, 2510.01312, and the registry CKM):

| Sector | Ratios |
|---|---|
| up | y_u/y_t, y_c/y_t |
| down | y_d/y_b, y_s/y_b |
| lepton | y_e/y_tau, y_mu/y_tau |
| CKM | θ12, θ23, θ13 |

## Rule
- **Exponent and hit.** For each ratio x, p = -ln x / ln Vol. A ratio is a HIT on lattice s when |p - s·round(p/s)|·ln Vol ≤ 0.15 (the C212 tolerance, in ln).
- **H1 (Vol fixed).** Vol = the lbu state of record, 41491.4 (sieve evaluate, 2026-12-01).
  - Count the hits for s = 1/4 and for s = 1/6.
  - p-value by Monte Carlo: 20,000 random sets of 9 ratios, log-uniform on [1e-6, 1], scored the same way.
- **H2 (Vol free: the point unfolds to whatever volume fits best).**
  - Scan ln Vol over [ln 1e3, ln 1e6] in 4000 steps and take the maximum hit count. Do this for each lattice.
  - p-value from 2,000 random sets run through the same scan.
- **Look-elsewhere.** Two lattices are tested, so each p-value is multiplied by 2.
- **PASS** needs at least 7/9 hits and a corrected p < 0.01, in H1 or H2.
- **Verdict.**
  - **HIT (H1):** flavour rides the ladder at the derived volume. A rail follows under its own lock.
  - **LEAD (H2 only):** a volume that fits the flavour exists, but it is not the engine's. Reported only; it needs a lock against the other Vol-held lights.
  - **MISS:** both fail. Flavour does not ride the matter ladder with a single Vol, and the knobs stay.
- **Running caveat (written before running).** Between M_Z and the string scale the quark ratios and CKM θ23/θ13 shift by up to about 0.2 in ln. The analysis is repeated at tolerance 0.30 as a robustness read. The verdict uses 0.15.

## Exploratory, not scored
- **Generation-to-generation step per sector:** k = ln(m1/m2) / ln(m2/m3). A single spiral from one point would give one k for all three sectors.
- **Heavy neutrino partners on the ladder:** M_N3/m32 and M_N2/m32 as powers of Vol.

## Prediction (written before running)
MISS. C190 (knob patterns), C195 (spiral pitch) and C212 (simple-fraction powers) all found no pattern, and the fitted q values (1.113, 0.655, 0.770) sit off the 1/4 lattice.
