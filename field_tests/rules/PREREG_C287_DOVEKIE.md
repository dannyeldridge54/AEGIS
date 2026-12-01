# PREREG C287: DES-SN5YR replaced by the collaboration's recalibration, DES-Dovekie, in U18 and U62 (locked 2026-12-01 09:22 CT, before code or scoring)

## Data
- **DES-Dovekie** (arXiv:2511.07517, abstract, read today). Flat w0waCDM with CMB and DESI DR2 BAO gives w0 = −0.803 ± 0.054 and wa = −0.72 ± 0.21. The evolving-DE preference is 3.2σ, down from 4.2σ for DES-SN5YR.
- **Correlation, an assumption.** The abstract gives no ρ. The DES-SN5YR calibration value is kept: ρ = −0.59 (D1627). wa errors are taken as symmetric (±0.21) in U18's asymmetric slot.
- **Context, recorded only and not scored.** arXiv:2605.13546 (Dinda, Maartens, Saito) finds no global Bayesian evidence for phantom crossing.
- The registry key DESI_w0wa_DESY5 is kept, marked superseded. The new key is DESI_w0wa_DESDovekie. U18 and U62 read the new key in the DES slot.

## Predictions (written before scoring; at the fitted thread ≈ ΛCDM, w0 −1.000, wa 0.000)
| Unit | Before | After | Light |
|---|---|---|---|
| U18 DES-slot Δχ² | 21.0 | about 15.8 | stays OUT (> 6.18) |
| U62 DES σ | 4.31 | about 3.6 | U62 stays OUT (worst = Union3, 3.90σ) |

No light flips. Every other unit is unchanged.

## Check
- A hand computation of the DES-slot Δχ² at (−1, 0) matches the unit to 1e-9.
- **Hand values:**
  - z0 = (−1 + 0.803)/0.054 = −3.6481;
  - za = 0.72/0.21 = 3.4286;
  - Δχ² = (z0² − 2ρ z0 za + za²)/(1 − ρ²).
