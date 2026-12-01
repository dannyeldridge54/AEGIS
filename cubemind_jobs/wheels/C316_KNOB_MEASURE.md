# C316 - every knob-held gap broken down (measurement)

| Knob | Fitted value | Window the data allow | Span | Gaps it holds | Main lights it moves |
|---|---|---|---|---|---|
| eps_up | 0.003681 | 0.00318 - 0.004262 | x1.34 (sharp target) | G10, G21, G28, G32, G41, G48, G49 |  |
| pmns12 | 0.3036 | 0.2452 - 0.362 | x1.48 (sharp target) | G10, G21, G28, G32, G41, G48, G49 |  |
| q_up | 1.113 | 1.096 - 1.104 | x1.01 (sharp target) | G10, G21, G28, G32, G41, G48, G49 | U56:np, U55:knob_up |
| zGM | 6.419 | 5.071 - 10 | x1.97 (sharp target) | G16, G30, G54, G62 | U60:moduli_axionDR, U60:moduli_last |
| w0 | -0.7943 | -0.8417 - -0.7333 | -0.842 .. -0.733 (-) | G16, G30, G62 | U50:sound, U51:growth, U62:desi_dark_energy |
| W0flux | 0.75 | None | no window measured (-) | G13, G26 |  |
| Li7 | 4 | 2.408 - 5.547 | x2.3 (loose) | G23, G58 | U44:BBN_elements_Li7H |
| tauY | 83.07 | 80.78 - 85.42 | x1.06 (sharp target) | G31, G33 | U53:sin2w |
| MN2 | 2.037e+13 | 1.894e+13 - 2.189e+13 | x1.16 (sharp target) | G09 | U42:nu_split |
| MN3 | 8.705e+12 | 8.08e+12 - 8.87e+12 | x1.1 (sharp target) | G09 | U40:nu_osc_scale, U42:nu_split, U40:nu_inverse |
| S8 | 0.02671 | 0.02299 - 0.03103 | x1.35 (sharp target) | G22 | U48:lensing_S8_DES, U48:lensing_S8_Planck |
| mgD | 1.847e-08 | 2.469e-15 - 0.1 | x4.05e+13 (loose) | G39 | U57:cores |
| OmegaL | 0.6847 | 0.6722 - 0.6972 | x1.04 (sharp target) | G45 | U44:dark_energy_Omega_Lambda |
| zD | 0.009026 | 0.001 - 0.08146 | x81.5 (loose) | G54 | U60:moduli_last |
| hid | 0.008876 | 0.001 - 0.07878 | x78.8 (loose) | G61 |  |

**Direct board scans (13:45):**
- **q_up:** the board allows about 1.100–1.113. The record (1.1126) sits on the upper edge, and the stored window (1.096–1.104) was stale. Outside the window the up-quark masses, the up knob-window and the neutron–proton split all fail.
- **W0flux:** no light changes anywhere from 0.05 to 20. This knob is a placeholder ("an explicit flux exists"), not a fitted number. G13/G26 close only when the flux is actually solved on the host.

**Breakdown by kind:**
- **Sharp targets** (the data pin them within ×1.5): eps_up, pmns12, q_up, zGM, tauY, MN2, MN3, S8, OmegaL, and w0 (±0.05). A derivation must land inside these windows.
- **Loose:** Li7 (×2.3), zD (×80), hid (×80), and mgD (×4e13, almost unconstrained). The data barely see these.
- **Placeholder:** W0flux.
