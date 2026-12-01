# PREREG C294: the full CMB power spectra (G35), the UFE against Planck 2018 TT/TE/EE (locked 2026-12-01, before running)

## Likelihood and spectra
- **Likelihood:** Planck 2018 plik-lite, high-ℓ TT/TE/EE plus the two low-ℓ TT bins. The Python port is planck-lite-py (H. Prince, GitHub), and it reproduces the official plik-lite.
- **Optical depth:** plik-lite without lowE cannot pin the optical depth, so both models get the same Gaussian prior τ = 0.0544 ± 0.0073 (registry tau_reio).
- **Spectra:** CAMB 2.0.5, lensed C_ℓ, lmax 2600, with the PPF dark energy for (w0, wa).

## Models
- **ΛCDM reference:** n_s free, N_eff = 3.044, Σm_ν = 0.06 eV, r = 0, w = −1, no running.
- **UFE (lead, state of record):** the field's own numbers, all fixed:

| Parameter | Value | Source |
|---|---|---|
| n_s | 0.97621 | U4 |
| running | −2.83e-4 | U4 |
| r | 1.83e-5 | U4 |
| Σm_ν | 0.06357 eV | U40/U42 |
| N_eff | 3.044 + 0.0347 + 0.0109 + 0.0077 = 3.097 | dN_axion + dNeff_coupled + dN_mod_all, the extra-radiation entries the lead scores |
| (w0, wa) | (−0.794, −0.792) | the thread, still knob-held |

- **Nuisances, free in both models:** ω_b, ω_c, H0, A_s and τ (with the prior above). Each model is minimised with Nelder–Mead from the Planck 2018 best fit.

## Statistic and verdict
- **Statistic:** Δχ² = χ²_min(UFE) − χ²_min(ΛCDM).
- **Light:** IN if Δχ² ≤ 4, EDGE if ≤ 9, OUT above that.
- **Robustness reads (not the verdict):**
  - the UFE with w = −1 (shows n_s alone);
  - the UFE with dN_dark = 0.37 added to N_eff.
- **Wiring:** unit U76 reads the cached result keyed by the inputs. When the inputs move, the light shows EDGE ("stale") until the script reruns.

## Prediction (written before running)
**EDGE.** The field's n_s = 0.976 sits about 2.7σ above the Planck-only value (0.965 ± 0.004). The free nuisances and the small extra N_eff absorb part of this, but not all.
