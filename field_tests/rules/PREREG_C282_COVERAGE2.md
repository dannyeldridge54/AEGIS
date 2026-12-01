# PREREG C282: second coverage batch - FCNC (b -> s gamma) and Higgs couplings (locked 2026-12-01 08:27 CT, before any code or scoring)
Continues C279. Data are only values read in the source today (fetched 2026-12-01).

## Data (registry keys, with sources)
- **bsg_exp** = (3.49 ± 0.19)e-4, E_gamma > 1.6 GeV: HFLAV 2023 / PDG, as quoted in arXiv:2609.01005 Eq. 1.
- **bsg_SM** = (3.54 ± 0.14)e-4: arXiv:2609.01005 Eq. 16 (updated SM prediction).
- **kappa_*** (ATLAS Run-2 combination, arXiv:2608.07332 Sec. 6.2 / Table 5; SM decays only; effective kappa_g, kappa_gamma):
  - kW 1.02 +0.09/-0.07
  - kZ 0.98 +0.09/-0.07
  - kt 0.87 +0.11/-0.09
  - kb 0.95 +0.13/-0.12
  - ktau 0.96 +0.10/-0.08
  - kmu 1.08 +0.28/-0.32
  - kg 1.00 +0.11/-0.09
  - kgamma 1.00 +0.10/-0.08
- **tau_reion** = 0.054 ± 0.007 (Planck 2018 via PDG 2026): recorded as a LCDM nuisance only (not scored; C279 pending reason stands).
- **pann_planck** < 3.2e-28 cm^3 s^-1 GeV^-1 (Planck 2018, quoted in arXiv:2109.02696): recorded for O4. Not scored until the residual symmetric dark-baryon fraction is computed (pending reason below).

## New units
**U67 FCNC (b -> s gamma).**
- Model: every new coloured / charged state sits at or above M_S. The new-physics shift is δ = (M_W/M_S)² (O(1) coefficient taken as 1). The prediction is BR = bsg_SM · (1 + δ).
- Pull = (BR − exp)/√(σ_exp² + σ_SM²).
- Light: IN if |pull| < 2 and δ < 1e-2; EDGE if |pull| < 3; else OUT.

**U75 Higgs couplings.**
- Model: in high-scale SUSY the heavy Higgs doublet sits at about M_S, so κ_i = 1 + (m_h/M_S)² for all i (sign immaterial at this size).
- χ² = Σ over the 8 κ of (κ_pred − κ_meas)²/σ², where σ is the side of the asymmetric error that faces the prediction. Correlations are not available in the text, so they are ignored; this is noted as a limitation.
- Light: IN if the χ² p-value (8 dof) > 0.05; EDGE if > 0.003; else OUT.

## Predictions for every candidate (written before scoring)
- **U67 IN.** δ ~ 1e-12; pull = (3.54 − 3.49)/0.237 = 0.21.
- **U75 IN.** χ² ≈ 1.9 (dominated by κ_t, pull ≈ 1.2), p ≈ 0.98.
- No other light changes.

## Controls (c_coverage2)
- **b → sγ.** The pull computed by the unit equals a hand computation, 0.05/√(0.19² + 0.14²) = 0.2108.
- **κ.** The χ² at κ = 1 is computed two ways (unit loop; numpy vector form); they agree to 1e-12. The p-value from scipy.stats.chi2.sf equals the series form for even dof, e^{-x/2} Σ_{k<4} (x/2)^k/k!, to 1e-12.

## Still pending (reasons)
- **O2 Bs → μμ:** the SM number was not verified (the 1908.07011 abstract gives none). **ε_K:** no single SM number.
- **O3 direct detection:** needs the dark-baryon portal cross-section.
- **O4 indirect detection:** needs the residual symmetric fraction of the asymmetric dark baryons (and f_eff into SM states through the kinetic mixing).
- **O7 Lyman-α:** needs the dark-acoustic → WDM-equivalent mapping.
- **O1 M_W:** the SM M_W prediction was not verified (S and T already cover heavy states).
