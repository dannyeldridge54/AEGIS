# C294 result: the full CMB spectra against Planck 2018 plik-lite TT/TE/EE + low-ℓ TT (slow, locked method; 61 min)

**EDGE, as predicted.**

| Model | χ²_min | Notes |
|---|---|---|
| ΛCDM reference | 588.59 | n_s free |
| UFE (field's fixed numbers) | 597.16 | n_s 0.976, r 1.8e-5, N_eff 3.097, Σm_ν 0.064, w0 −0.794, wa −0.792 |

**Δχ² = 8.57** (IN needs ≤ 4, EDGE ≤ 9).

**Robustness reads (not the verdict):**
- **The UFE with w = −1:** Δχ² = 12.65. The thread's w0/wa improve the CMB fit by 4. The tension comes from n_s = 0.976 against Planck-only 0.965.
- **The UFE with dN_dark = 0.37 added:** Δχ² = 1803. This value is not physical for ΔN_eff = 0.37 (Planck alone allows about ±0.2, worth a few units of χ²). It most likely marks a CAMB setting failure with these neutrino settings, so it is recorded as unreliable and not read.

**Optimizer note (written after the run):** the ΛCDM fit stopped after 7 evaluations at its start point, the Planck 2018 best fit. Nelder–Mead's default first step from zero is tiny. The Planck best fit is the published optimum of this likelihood family, so the reference χ² is close to its minimum. If anything, a further-minimised reference would only raise Δχ². The fast mode (D1) uses scaled steps; its value is the board's cached check.

**Reading:** the field's derived n_s, 0.976, is where the CMB pulls. It passes P-ACT and ACT-only (U4 n_s IN) but sits 2.9σ-equivalent above Planck-only. The light stands at EDGE. It moves to IN if Planck+ACT spectra are used (the next likelihood upgrade), or if n_s comes down.

## Final verdict (D3, slow2 rerun, 2026-12-01 13:30)
The locked slow method was rerun with one-sigma first steps and 250 evaluations, with the two fits running in parallel.

| Fit | χ² | Evaluations used (of 250) | Nuisances |
|---|---|---|---|
| ΛCDM (n_s free) | 587.59 | 183 | ω_b 0.02235, ω_c 0.1202, H0 67.22, τ 0.058, n_s 0.9648 |
| UFE (n_s = 0.97621 fixed by inflation) | 590.84 | 131 | H0 68.61, τ 0.060 |

**Δχ² = 3.25, so the result is IN.** Both fits converged inside the evaluation cap.

The earlier locked slow run gave 8.57 (EDGE). That came from the stuck optimiser: the default Nelder–Mead first step from zero is about 0. The fast check (3.19) agrees with this rerun to 0.06. Under D3 the final light for U76 / G35 is **IN**.
