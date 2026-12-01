# PREREG C265: U10 dark radiation takes the axion branching ratio of the volume-modulus decay (locked 2026-12-01 07:35 CT, before any change)

## Finding (C264 wall map, group 2)
The blow-up's walls U24 N_eff, U19 DH19 and U19 Yp19 all read dN_mod from U10.
- U10 gives dN_mod = 1.65 r_mod sqrt(Γ_inf/Γ_φ). This is the residual volume-modulus oscillation left after inflation (the D2616 S1 release residual).
- The formula converts **all** of that energy into dark radiation, as if the modulus decayed only to its axion.
- U60 (C186) already models the same modulus's decay with the literature channels:
  - Γ_a = Γ_0 (its own axion);
  - Γ_v = 2 Z² n_H Γ_0 (Giudice–Masiero Higgs pair);
  - Γ_d = 2 (z_D Z)² n_HD Γ_0 (dark Higgs);
  - Γ_0 = m³/(48π M_P²).
  - Sources: Cicoli, Conlon & Quevedo 1208.3562; Cicoli & Muia 1511.05447.
- At the fitted points:

| Candidate | dN_mod (U10) | U60 dN_axion | Z |
|---|---|---|---|
| blow-up | 5.81 | 0.035 | 6.40 |
| one-host | 0.025 | 0.035 | 6.41 |

## Rule (locked)
- dN_mod (U10) is multiplied by the axion branching ratio of the same decay: B_a = Γ_a/(Γ_a + Γ_v + Γ_d) = 1/(1 + 2Z² n_H + 2(z_D Z)² n_HD).
- B_a uses the same Z, z_D and doublet counts that U60 reads.
- Only the axion share is dark radiation. The visible and dark-Higgs shares thermalise.
- **Unchanged.** The r_mod and Γ_φ formulas, U60 itself, and every other unit.
- **Self-check (two ways).**
  - B_a computed from moduli_dr.calc's own rates (Ga/(Ga+Gv+Gd)) must equal the closed form to 1e-12.
  - At Z = 1, n_H = 1 and z_D = 0, B_a = 1/3.

## Predictions (written before computing)
- **P1.** Blow-up: dN_mod drops from 5.81 to ≈ 5.81/(1 + 2·6.40²) ≈ 0.070. U24 N_eff, U19 DH19 and U19 Yp19 go to IN, or at worst EDGE.
- **P2.** One-host: no light gets worse. Its dN_mod drops from 0.025 to ≈ 3e-4.

## Procedure
1. Switch at the fitted dials. Report the flips.
2. Refit.

If P1 fails, C265 is reported as not closing the blow-up's BBN walls. No other dial is turned to rescue it.
