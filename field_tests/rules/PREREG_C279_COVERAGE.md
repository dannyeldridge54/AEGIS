# PREREG C279: observables the field did not test, added as units (locked 2026-12-01 08:50 CT, before scoring)
Data come only from values read in the source (coverage_data.json, VERIFIED items). Unverified items wait.

## New units
**U66 electroweak precision.**
- Data: S = 0.008 ± 0.071, T = 0.021 ± 0.055, corr(S, T) = +0.92 (U = 0 fit; PDG RPP 2026 SM review, Table 10.8).
- Model: every new state sits at or above the soft scale M_S, so the oblique corrections decouple, S, T ≲ (M_Z/M_S)²/π. The model point is (S, T) = (0, 0) up to that size.
- Light: IN if the 2D χ² of the model point is < 6.18 (2σ, 2 dof) and (M_Z/M_S)² < 1e-2; EDGE if χ² < 11.8; else OUT.

**U70 stellar cooling / SN1987A (closed-string QCD axion, f_a = M_s_in as in U41).**
- Data: f_a > 4e8 GeV (m_a < 16 meV); |g_aγ| < 4.7e-11 GeV⁻¹ (R2, 95%). Source: PDG RPP 2026 axions review, Eqs. 89.16–17.
- Model:
  - m_a = 5.69e-6 eV · (1e12 GeV/f_a);
  - g_aγ = (α/(2π f_a)) · |E/N − 1.92|, taking the conservative |E/N − 1.92| ≤ 10 (E/N is not derived on the host).
- Light: IN if f_a > 4e8 GeV and g_aγ < 4.7e-11; else OUT.

**U73 black-hole superradiance.**
- Data: stellar-mass BH spins exclude 3e17 < f_a < 1e19 GeV (original analysis). The revised analysis excludes only m_a ≲ 6e-12 eV, i.e. f_a ≳ 9.5e17 GeV. Source: PDG RPP 2026 axions review.
- Light (the conservative original band): IN if f_a is outside [3e17, 1e19]; EDGE if it is inside only the original band and outside the revised one; OUT if inside both.

**U74 KATRIN.**
- Data: m_ν < 0.45 eV (90%; KATRIN 2406.13516).
- Model: m_β ≤ Σm_ν (U40 sum_mnu_eV).
- Light: IN if Σm_ν < 0.45 eV (sufficient); otherwise EDGE, pending the exact m_β from the PMNS row.

## Predictions for quiver_onehost_lbu at its island (written before scoring)
- **U66 IN.** The model point (0, 0) gives χ² ≈ 0.17 against the data; M_S ~ 1e8 GeV, so (M_Z/M_S)² ~ 1e-12.
- **U70 IN.** f_a = M_s ~ 1.7e15 GeV gives m_a ~ 3.3e-9 eV and g_aγ ~ 7e-18 GeV⁻¹.
- **U73 IN.** f_a 1.7e15 is about 175× below the excluded band.
- **U74 IN.** Σm_ν ~ 0.06 eV.

These are honest consistency tests that a high-scale model is expected to pass. They widen coverage; they are not claimed as predictions.

## Pending, with reasons (not scored here)
- **O2 FCNC** (B_s→μμ SM value, b→sγ, ε_K SM): numbers not verified.
- **O3 direct detection:** one verified LZ point (2.2e-48 cm² at 40 GeV); a dark-baryon portal cross-section formula is needed first.
- **O4 indirect detection:** numbers not verified.
- **O6 τ_reion:** a ΛCDM nuisance, not predicted by the model unless late energy is injected. Record it, do not score it.
- **O7 Lyman-α** (WDM > 5.7 keV, verified): needs the map from the dark-acoustic scale to a WDM-equivalent mass.
- **O10 Higgs κ:** the values are only in figures.

## Controls
- **c_coverage, U70 conversion.** m_a at f_a = 4e8 GeV is about 14 meV, matching PDG's 16 meV within 15%.
- **c_coverage, U66 χ².** The 2D χ² with the stated correlation equals a hand computation at (0, 0) and at (0.1, 0.1).
