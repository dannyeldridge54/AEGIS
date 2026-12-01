# PREREG C285: M_W in U66 and B_s → μμ in U67 (locked 2026-12-01 08:58 CT, before code or scoring)
Closes the last two O1/O2 items that were pending for want of a verified SM number (C279/C282). Both values were read today.

## Data
- **M_W, measured:** 80.3625 ± 0.0077 GeV (LHC-TeV MW WG, May 2026; PDG RPP 2026 W-mass review). CDF 2022 is excluded from the average, as PDG does; the CDF tension is noted, not scored.
- **M_W, SM:** 80.357 ± 0.006 GeV (PDG 2026 EW review, de Blas, Dittmaier & Kogler; fit excluding m_W and Γ_W).
- **BR(B_s → μμ), measured:** (3.34 ± 0.27)e-9 (PDG RPP 2026 CKM review; already in coverage_data.json, VERIFIED).
- **BR(B_s → μμ), SM:** (3.64 ± 0.12)e-9 (arXiv:2407.03810 abstract).

## Model
Same decoupling as C279/C282. Each new light uses the same thresholds as U67: IN if |pull| < 2; EDGE if |pull| < 3; else OUT.
- **U66 gains light_MW.** M_W,pred = M_W,SM · (1 + (M_Z/M_S)²/π).
  - Pull = (pred − meas)/√(σ_SM² + σ_meas²).
- **U67 gains light_Bsmumu.** BR_pred = BR_SM · (1 + (M_W/M_S)²).
  - Pull = (pred − meas)/√(σ_SM² + σ_meas²).

## Predictions (all candidates)
- **M_W:** pull = −0.0055/0.00976 = −0.56. IN.
- **B_s → μμ:** pull = 0.30/0.2955 = +1.02. IN.
- No other light changes.

## Control (c_coverage3)
Each pull computed by the unit code equals its closed form to 1e-12. The values are checked against −0.5635 and +1.0152 to 1e-3. Those were computed by hand:
- √(0.006² + 0.0077²) = 0.009762;
- √(0.12² + 0.27²) = 0.29547.
