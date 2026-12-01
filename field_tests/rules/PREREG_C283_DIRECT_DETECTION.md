# PREREG C283: U68 dark-ion direct detection through the photon lace (locked 2026-12-01 08:40 CT, before any code or scoring)

## Why
The coverage audit listed O3 (direct detection) as pending. The dark sector is not an exact mirror. At the fitted points, dD_p ~ 1e5–6e5 and dD_e ~ 1e7–7e7, so the dark proton is about 1e5–6e5 GeV. The exact-mirror bound, ε < 2e-10 from CDEX-10 for 10–56 GeV mirror nuclei (arXiv:2409.01486), does not apply at these masses. The scattering channel is the photon lace eps_D (kinetic mixing; massless dark photon is assumed, which is conservative because it gives the largest low-q rate). The Higgs lace is negligible: m_hD = dD_h · 125 GeV ~ 1e9–8e9 GeV gives a mixing angle ~1e-13.

## Data
- LZ 2024 (arXiv:2410.17036; PDG 2026 Table 27.1): σ_SI < 2.2e-48 cm² at 40 GeV (90%). Already verified in coverage_data.json.
- At high mass, σ_lim(m) = 2.2e-48 cm² · (m/40 GeV). The scaling is the number-density factor n ∝ 1/m at fixed local ρ, once the recoil kinematics saturate (m ≫ m_Xe). It is applied as a scaling, not as a read-off point, with a declared factor ×10 in the light thresholds.

## Model (U68)
- **Charged species:** the dark proton (m_pD = dD_p · 0.93827 GeV) and the dark electron (m_eD = dD_e · 0.000511 GeV). Each carries charge ε e toward ordinary matter.
- **Conservative choice:** the halo is taken as fully ionized (ion fraction 1), and both species are counted with n_i = ρ/(m_pD + m_eD).
- **Rutherford momentum-transfer cross-section on xenon** at the threshold momentum q = √(2 m_Xe E_R), with E_R = 5 keV and m_Xe = 122.3 GeV (A = 131, Z = 54), for DM much heavier than xenon (μ ≈ m_Xe):
  - σ_Xe = 16π α² ε² Z² μ²/q⁴ (natural units → cm² with 0.3894e-27).
  - Per-nucleon SI-equivalent: σ_n = σ_Xe (μ_n/μ_Xe)²/A², with μ_n ≈ 0.9383 GeV.
- **Rate ratio:**
  - R = 2 σ_n/σ_lim(m_H), where m_H = m_pD + m_eD is the mass per atom. The factor 2 counts both charged species at the same number density.
  - σ_lim is the LZ limit scaled to that mass.
- **Light:** IN if R < 0.1; EDGE if 0.1 ≤ R ≤ 10; OUT if R > 10. This is the same ×10 band convention as U64 (C205).
- **Inputs:** eps_D, dD_p, dD_e. No other unit changes.

## Prediction (before scoring)
U68 is IN on all four candidates. Hand estimate at ε = 1e-12, m_H ~ 6e5 GeV: σ_n ≈ 2.7e-50 cm² and σ_lim ≈ 3.3e-44, so R ~ 2e-6. The implied ceiling, the ε at which R = 0.1, is reported: ε_max ≈ 1e-12 · √(0.1/R) ~ 2e-10 at lbu.

## Control (c_dd)
1. **Rutherford σ_Xe**, computed by the unit, equals the hand number at ε = 1e-12: 16π α² ε² 54² 122.3²/(2 · 122.3 · 5e-6)² · 0.3894e-27, to 1e-12 relative.
2. **Exact-mirror cross-check, recorded and not gating.** Feed m_pD = 15 GeV (dD_p = 16) and ε = 2e-10. Report R. The CDEX/LZ-class limit would put this near or over the line. The model ignores the light-DM kinematics, so this only checks the order of magnitude (expect R within 1e-2–1e2).

## Limitations, stated
- The q⁻⁴ recoil spectrum is not the contact SI spectrum. Using the threshold q is the conservative choice, because it maximises σ.
- A real halo of neutral dark atoms scatters far less, so the ion fraction 1 is an upper bound.
- The dark-plasma shielding and deflection effects found in 1908.03479 are ignored.
