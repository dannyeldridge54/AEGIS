# UFE best fit — the whole scoreboard fitted at once (28 Nov 2026, D2314)

One likelihood over every scored number, locked before running (PREREG_D2314), one run. Tool: `tools/bridge/global_fit.py`.

## Best-fit point
| Dial | Value | Note |
|---|---|---|
| Tilt C | 1.1e-6 | fitted (grid 0.8-1.4e-6; flat between 1.0 and 1.2) |
| Force threshold B̃ | -3.54 (same thing as Δ₃ = +0.044) | fitted — NOT derived |
| Everything else | as adopted in v4 / the rings engine | T_R = 8.94e8 GeV, gravitino lever = 1 |

## Fit card at the best point
| Quantity | Ours | Measured | Pull |
|---|---|---|---|
| α_s(M_Z) | 0.11800 | 0.1180 ± 0.0009 | 0.00 (with B̃; -4.22 without) |
| n_s | 0.97286 | 0.9728 ± 0.0029 | +0.02 |
| running | -0.00096 | -0.0045 ± 0.0067 | +0.53 |
| ΔN_eff | 0 | -0.054 ± 0.17 | +0.32 |
| sin²θ₁₂ | 0.3182 | 0.3092 ± 0.0087 | +1.03 |
| δ_CP | -86° | -85° ± 49.5° | -0.02 |
| m_τ (Koide) | 1776.969 MeV | 1776.93 ± 0.09 | +0.43 |
| Dark energy | evolving field, 1 extra parameter | full likelihoods, see below | see table below (the earlier w₀/w_a estimate is withdrawn, D2314a) |
| r | 4.6e-4 | < 0.036 | inside limit |
| wino | 0.687 TeV | band | inside |
| gluino | 4.93 TeV | lower limit | inside |
| proton lifetime | 1.6e35 yr | > 2.4e34 | inside |
| α drift | 3.8e-10 | upper limit | inside |
| Σm_ν | 0.0588 eV | < 0.064 | inside |
| m_ββ | 3.8 meV | < 28 meV | inside |

**Totals.** ln L = -1.69. Nine two-sided measurements: χ² = 3.37, seven within 1σ, all nine within 2σ. Seven one-sided limits: all satisfied.
Without the threshold number: ln L = -10.60, χ² = 21.2 (α_s alone is 17.8 of it).

## What this fit is and is not
- It IS the best the present structure can do: with one fitted threshold number, every scored quantity sits within about one sigma.
- It uses 12 dials (8 listed inputs + tilt + threshold + 2 for the dark-energy field) for 9 two-sided numbers. A model with more dials than measurements
  is not yet being tested by them; the fit is a consistency statement, not evidence.
- Predictions that could still fail on new data are locked separately (D2268): θ₁₂, mass ordering, Σm_ν, m_ββ, r, the birefringence ratio, the wino window.
- Structural items the fit cannot see (each a yes/no, all still open): the assumed form of the potential; holding the volume during inflation; control at
  coupling 1.155; the tadpole; exotics; a carrier for the dark-energy field; the threshold number's origin.

## After batches A-E (same day)
The fit numbers above are unchanged. What changed is the structural list:
- Dark-matter mass 12.8 GeV confirmed with superpartners present. Twelve previously untested rows closed.
- alpha_s: the fitted threshold can be a whole-number count (one or three extra doublet pairs) instead of a dial.
- Holding the volume and control at rho: a literature fold (Z6 at constant coupling rho, gauge groups E8 x E6 x SO(8)) supplies a stabiliser of 5e15 GeV —
  but only on the branch where the coupling is frozen, which leaves inflation without its derived form and needs the visible sector rebuilt.
- No route gives a single superpotential that both makes the plateau and vanishes at rho (proved).
- Still open: where the inflation potential comes from; the exotics target; a dark photon; 30 untested rows that need data tables or a spectrum computation.

## Barrage run 1 (D2323) — measured with the full likelihoods already on Danny's PC
Seven two-sided terms: chi2 = 1.62 with the fitted threshold, 1.74 with the whole-number option (one extra doublet pair), 19.45 with no threshold. All seven limits satisfied. Tau mass now against PDG 2026 (1776.932 ± 0.086): +0.42σ.

| Cosmology data set | Our field vs constant dark energy (Δχ²) | Free two-parameter fit vs constant | Our field vs free fit |
|---|---|---|---|
| PR4 CamSpec + DESI DR2 + DES-Dovekie | +0.13 | −10.96 | +11.09 |
| PR4 CamSpec + DESI DR2 + Pantheon+ | −3.38 | −12.18 | +8.80 |
| PR4 CamSpec + DESI DR2 + Union3 | −0.82 | −11.10 | +10.28 |
| SPT-3G + DESI DR2 + DES-Dovekie | −6.61 | — | — |
| ACT DR6 lensing + DESI DR2 + DES-Dovekie | −5.21 | — | — |

Reading: the dark-energy field beats a constant on the SPT and ACT sets, but on the full PR4 CamSpec data it gains little and the free fit is ahead by 9-11. This is the weakest measured part of the model.
Dark matter at 12.8 GeV: below the strongest current limit (LZ 2024, 1.32e-47 cm²); dark-photon window unchanged.

## Both branches at once (D2339, 28 Nov)
| Model | Dials | Tilt C | Threshold | χ² (7 two-sided rows) | Score |
|---|---|---|---|---|---|
| A (threshold fitted) | 12 | 9.0e-7 | −3.54 | 1.63 | −16.65 |
| A then B (threshold from geometry) | 11 | 9.0e-7 | −3.10 | 1.93 | −15.48 |
| No threshold | 11 | 9.0e-7 | 0 | 19.46 | −24.2 |

Best point: n_s 0.9708, r 4.4e-4, running −9.1e-4, α_s 0.1175. The n_s width used for the full-likelihood row (0.0040) is assumed. Forward lock for this point: D2343.

## Structural standing at the end of 28 Nov (D2379)
- **Solid today:** run backwards on one whole torus, the plateau coefficient 7.298308147311 and both threshold weights come out with no input; the function is a sum over single strings (three tie at ρ, two at i); r does not depend on the one remaining founding choice; the two cycle sizes follow from one ratio with E6/E7 under E8 (unique among 36, end state only).
- **Failed today (kept):** a sudden stabiliser hand-over; barriers during inflation (visible 0.69 of the inflation energy, dark 6e-7); every modulus of the fold as the thread's carrier; the brane-field origin of the potential.
- **Not fixed by the pattern:** the two heights, the threshold constant, the thread's position.
- **Real gaps:** the container during the first use; a home for the second use; the layers as 4D physics.
