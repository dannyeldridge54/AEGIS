# PREREG C284: U72 Lyman-α reach of the dark acoustic scale (locked 2026-12-01 08:50 CT, before code or scoring)

## Why
O7 was pending in the coverage audit. The dark baryons are coupled to dark photons until, at the latest, dark recombination. Scales that enter the horizon before that point are damped (dark acoustic oscillations, DAO). If the damping scale reaches the wavenumbers the Lyman-α forest measures, the 5.7 keV thermal-WDM-equivalent bound applies (arXiv:2309.04533, verified).

## Model (U72)
1. **Dark binding:** B_D = (α dD_a)² μ_D/2, where μ_D is the reduced mass of (dD_e m_e, dD_p m_p), with α = 1/137.036. This is the same atom formula as breath.screen.
2. **Dark recombination** in the dark plasma: T_D,rec = B_D/52 (breath.screen convention). In the visible plasma: T_rec = T_D,rec/ξ_D.
3. **Kinetic decoupling** is taken at T_rec. This is the latest possible decoupling, so it is conservative: an earlier drag decoupling only shrinks the reach.
4. **Comoving horizon** in radiation domination: η = a/(H0 √Ω_r), with a = (T0/T)(3.91/g_s(T))^{1/3}, T0 = 2.348e-4 eV, Ω_r h² = 4.15e-5, and c/(100 km/s/Mpc) = 2997.9 Mpc.
   - g_s takes the standard steps: 3.91 below m_e/3, 10.75 below 100 MeV, 61.75 below 1 GeV, 86.25 below 10 GeV, and 106.75 above.
5. **Damping wavenumber:** k_D = 1/η (Mpc⁻¹).
6. **Light:**
   - **IN** if k_D > 1e3 Mpc⁻¹. That is a factor of 100 beyond the forest's reach of about 10 Mpc⁻¹.
   - **EDGE** if 10 ≤ k_D ≤ 1e3. The DAO scale lies within ×100 of the forest's reach, and a proper DAO–Lyman-α mapping to the 5.7 keV bound is needed. That mapping is not done here, so EDGE means "needs the full analysis", not a failure.
   - **OUT** if k_D < 10 Mpc⁻¹.
7. **Inputs:** dD_a, dD_e, dD_p, xi_D.

## Predictions (before scoring; hand estimate)
| Candidate | T_rec | k_D | Light |
|---|---|---|---|
| lbu | ≈ 97 MeV | ≈ 4e5 Mpc⁻¹ | IN |
| one-host | ≈ 71 MeV | | IN |
| mirror | ≈ 16 MeV | | IN |
| blow-up | ≈ 19 keV | ≈ 2.4e2 Mpc⁻¹ | EDGE |

## Control (c_lya)
- **Horizon at equality.** η at a = 1/3400 with this formula (radiation only) is within a factor of 1.5 of the textbook comoving horizon at equality, about 100–130 Mpc. The radiation-only formula overestimates the true value by √2 + 1 ≈ 2.41/... here the check is only order-of-magnitude, band [60, 200] Mpc.
- **Two-way horizon.** k_D at T = 19 keV from the function equals the hand value of 2.4e2 Mpc⁻¹ (±10%).
