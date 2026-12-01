# PREREG C288: U69, indirect detection of the dark baryons (CMB energy injection), O4 (locked 2026-12-01 09:56 CT, before code or scoring)

## Data
Planck 2018: p_ann = f_eff ⟨σv⟩/m < 3.2e-28 cm³ s⁻¹ GeV⁻¹ (registry pann_planck; read in arXiv:2109.02696).

## Model (conservative at every step)
1. **Dark matter** is the asymmetric dark baryon, with mass m = dD_p · 0.93827 GeV.
2. **Annihilation** of the symmetric part runs through the dark strong force, ⟨σv⟩ = 4π/m², the unitarity-scale s-wave value.
3. **Residual symmetric fraction** after asymmetric freeze-out (Graesser, Shoemaker & Vecchi 1103.2771; Iminniyaz, Drees & Chen 1104.5548):
   - r∞ = exp(−2 λ ⟨σv⟩ ΔY / x_F);
   - λ = 1.32 m M_P √g*, with g* = 100 and x_F = 20;
   - ΔY = (Ω_DM/Ω_b)(m_p/m) Y_B, with Y_B = 8.7e-11 and Ω_DM/Ω_b from the registry ω_c/ω_b;
   - r∞ is capped at 1.
4. **Energy deposited into SM states:** f_eff = 1, the worst case (any dark photon reaching the SM).
5. **Annihilation parameter:** p_ann = f_eff · r∞ · ⟨σv⟩/m, converted to cm³ s⁻¹ GeV⁻¹ with ⟨σv⟩ [GeV⁻²] × 0.3894e-27 cm² GeV² × 2.998e10 cm/s.
6. **Light:**
   - IN if p_ann < 3.2e-28 · 0.1;
   - EDGE if below 3.2e-28 · 10;
   - otherwise OUT.

   This is the same ×10 band as U64 and U68.
7. **Inputs:** dD_p. The margin is emitted as margin_indirect_detection = log(p_ann/3.2e-28).

## Prediction (before scoring)
U69 is IN on all four candidates. At lbu's fitted dark proton (about 5.3e3 GeV), the exponent is about 65, so r∞ is about 1e-28 and p_ann is about 1e-55. The symmetric part is gone.

## Control
- At m = 10 GeV with ΔY forced to 0 (fully symmetric), p_ann = ⟨σv⟩/m, which a hand computation gives as 1.47e-16/m³ cm³ s⁻¹ GeV⁻¹ (within 1e-6 relative).
- r∞ at an exponent of 65 equals exp(−65).
