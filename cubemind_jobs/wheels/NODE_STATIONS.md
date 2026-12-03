# Node stations (C432) - every board unit as a filtration station

Lead at the C429 vacuum. OUT 25, EDGE 15. Stations: 93 units.

## Verdict per failing light
- RIGID (no single input flips it - needs structure): 32
- KNOT (flips only by breaking an IN neighbour): 3
- FREE (a single input flips it without breaking a neighbour, locally): 5

| light | state | verdict | best input | factor | role | free inputs |
|---|---|---|---|---|---|---|
| U36:O3_poles | EDGE | RIGID | | | | |
| U36:asymmetry_tuning | OUT | RIGID | | | | |
| U36:birefringence | EDGE | RIGID | | | | |
| U36:matter_asymmetry | OUT | RIGID | | | | |
| U39:lvs_barrier | OUT | KNOT | m32 | 48.6 | string |  |
| U41:leptogenesis | EDGE | RIGID | | | | |
| U42:CKM | EDGE | RIGID | | | | |
| U42:PMNS | OUT | RIGID | | | | |
| U42:down_masses | OUT | RIGID | | | | |
| U42:lepton_masses | OUT | RIGID | | | | |
| U42:nu_split | OUT | RIGID | | | | |
| U42:up_masses | OUT | RIGID | | | | |
| U43:neutron_lifetime_beam | EDGE | RIGID | | | | |
| U44:BBN_elements_Li7H | OUT | RIGID | | | | |
| U44:dark_energy_Omega_Lambda | EDGE | RIGID | | | | |
| U48:extra_radiation | OUT | FREE | dN_axion | 0.0533 | string | dN_axion |
| U48:lensing_S8_DES | OUT | RIGID | | | | |
| U50:sound | EDGE | RIGID | | | | |
| U53:hypercharge_D7 | EDGE | FREE | hyperD7_dev | 0.517 | string | hyperD7_dev |
| U53:sin2w | OUT | RIGID | | | | |
| U55:knob_down | EDGE | RIGID | | | | |
| U55:knob_lepton | EDGE | RIGID | | | | |
| U55:knob_up | EDGE | RIGID | | | | |
| U56:alpha_MZ | OUT | RIGID | | | | |
| U58:drift | OUT | RIGID | | | | |
| U59:coupled | OUT | RIGID | | | | |
| U60:moduli_axionDR | OUT | RIGID | | | | |
| U61:IGMF | OUT | RIGID | | | | |
| U62:desi_dark_energy | OUT | RIGID | | | | |
| U63:scalar_axion | OUT | FREE | w0_thread | 0.996 | string | w0_thread |
| U63:scalar_dark_energy | OUT | FREE | w0_thread | 0.996 | string | w0_thread |
| U76:cmb_spectra | EDGE | RIGID | | | | |
| U82:vac_budget | OUT | FREE | gs_m | 5.03 | string | room_left, vac_N_gs |
| U82:vac_point | EDGE | RIGID | | | | |
| U83:pi0_BBN | OUT | RIGID | | | | |
| U83:relic | EDGE | RIGID | | | | |
| U83:relic_pion | OUT | RIGID | | | | |
| U84:nu_osc_scale | OUT | RIGID | | | | |
| U86:proton | EDGE | KNOT | gs_m | 0.662 | string |  |
| U87:gauge_abs | OUT | KNOT | gs_m | 0.241 | string |  |

## Knot table (each input seen from every consumer)
| input | role | consumers | band keeping its IN consumers IN (factor) | OUT lights wanting it |
|---|---|---|---|---|
| gs_m | string | 17 | [1.0, 1.0] | proton x0.66; gauge_abs x0.24; vac_budget x5 |
| m32 | string | 26 | [0.001, 10.0] | lvs_barrier x49; proton x1.5e+02 |
| w0_thread | string | 10 | [0.7498942093324558, 1.0] | scalar_axion x1; scalar_dark_energy x1 |
| Vol | string | 39 | [0.1, 1.0] | proton x0.0013 |
| dN_axion | string | 2 | [0.001, 1000.0] | extra_radiation x0.053 |
| hyperD7_dev | string | 1 | [0.001, 1000.0] | hypercharge_D7 x0.52 |
| room_left | string | 2 | [0.1333521432163324, 1000.0] | vac_budget x5 |
| seq_power | string | 12 | [0.7498942093324558, 1.7782794100389228] | proton x0.4 |
| vac_N_gs | geometry | 1 | [0.001, 1000.0] | vac_budget x0.2 |

## Simplify lens (vortex / small numbers; LENS only, never evidence)
0 of 13 want factors beat the null at p < 0.01 (expected by chance ~0.1).

## Fragility (lights that flip at +-10% of one input): 19 input-unit pairs
- U31 higgs_genus -10%: {'U31:higgs_count': 'IN->OUT'}
- U31 higgs_parity +10%: {'U31:higgs_count': 'IN->EDGE'}
- U31 higgs_parity -10%: {'U31:higgs_count': 'IN->EDGE'}
- U34 yukawa_points +10%: {'U34:light_generation': 'IN->EDGE'}
- U39 Vol +10%: {'U39:r_prediction': 'IN->EDGE'}
- U39 visible_p +10%: {'U39:r_prediction': 'IN->EDGE'}
- U48 dD_p +10%: {'U48:dark_amount': 'IN->OUT', 'U48:gravity_omega_m': 'IN->OUT'}
- U48 dD_p -10%: {'U48:dark_amount': 'IN->OUT', 'U48:gravity_omega_m': 'IN->OUT'}
- U48 kappa_D +10%: {'U48:dark_amount': 'IN->OUT', 'U48:gravity_omega_m': 'IN->OUT'}
- U48 kappa_D -10%: {'U48:dark_amount': 'IN->OUT', 'U48:gravity_omega_m': 'IN->OUT'}
- U50 w0_thread +10%: {'U50:sound': 'EDGE->IN'}
- U50 w0_thread -10%: {'U50:sound': 'EDGE->OUT'}
- U58 w0_thread +10%: {'U58:drift': 'OUT->IN'}
- U59 w0_thread +10%: {'U59:coupled': 'OUT->IN'}
- U63 w0_thread +10%: {'U63:scalar_axion': 'OUT->EDGE', 'U63:scalar_dark_energy': 'OUT->EDGE'}
- U63 w0_thread -10%: {'U63:scalar_axion': 'OUT->IN', 'U63:scalar_dark_energy': 'OUT->IN'}
- U56 alphaEM_inv_MZ +10%: {'U56:alpha_MZ': 'OUT->EDGE'}
- U53 sin2w_pred -10%: {'U53:sin2w': 'OUT->IN'}
- U53 a23_split +10%: {'U53:a2_a3_meet': 'IN->EDGE'}
- U13 m_t +10%: {'U13:stability': 'IN->OUT'}
- U13 m_h -10%: {'U13:stability': 'IN->OUT'}
- U13 alpha_s_in -10%: {'U13:stability': 'IN->OUT'}
- U20 alpha_s +10%: {'U20:mp': 'IN->OUT'}
- U20 alpha_s -10%: {'U20:mp': 'IN->OUT'}
- U20 mp_scale +10%: {'U20:mp': 'IN->OUT'}
- U20 mp_scale -10%: {'U20:mp': 'IN->OUT'}

## Twist rings (S6; first-order link propagation, LENS only)
| node | reach units | reach lights | drive | reversed share | loops (runaway) |
|---|---|---|---|---|---|
| U13 | 7 | 13 | 70.6 | 0.667 | 0 (0) |
| U12t | 1 | 1 | 22.5 | 0.5 | 0 (0) |
| U13s | 2 | 2 | 10.7 | 0.4 | 0 (0) |
| U10b | 4 | 5 | 10.5 | 0.583 | 0 (0) |
| U59 | 1 | 1 | 8.93 | 1.0 | 0 (0) |
| U10c | 4 | 5 | 6.57 | 0.0 | 0 (0) |
| U10 | 3 | 5 | 6 | 0.333 | 0 (0) |
| U60 | 3 | 4 | 4.5 | 0.5 | 0 (0) |
| U9 | 3 | 1 | 4 | 0.5 | 0 (0) |
| U3 | 1 | 11 | 2 | 0.5 | 0 (0) |
| U1 | 0 | 0 | 0 | None | 0 (0) |
| U30 | 0 | 0 | 0 | None | 0 (0) |
| U31 | 0 | 0 | 0 | None | 0 (0) |
| U32 | 0 | 0 | 0 | None | 0 (0) |
| U33 | 0 | 0 | 0 | None | 0 (0) |
| U34 | 0 | 0 | 0 | None | 0 (0) |
| U35 | 0 | 0 | 0 | None | 0 (0) |
| U36 | 0 | 0 | 0 | None | 0 (0) |
| U37 | 0 | 0 | 0 | None | 0 (0) |
| U38 | 0 | 0 | 0 | None | 0 (0) |
| U39 | 0 | 0 | 0 | None | 0 (0) |
| U40 | 0 | 0 | 0 | None | 0 (0) |
| U43 | 0 | 0 | 0 | None | 0 (0) |
| U44 | 0 | 0 | 0 | None | 0 (0) |
| U45 | 0 | 0 | 0 | None | 0 (0) |

Closed loops: 0 (restoring 0, reinforcing 0, runaway 0)

## Centre gears (master -> string dial elasticity; |e| = gear ratio, sign = sense)
- W0: Vol +1, W0_m +1, W0 +1, dD_p -0.75, dD_e -0.75, kappa_D +0.75, dD_h -0.75, T_d_moduli -0.75, mnu1_pred_eV +0.515, M_PS -0.5, M_s_in -0.5, LamD_ratio -0.273
- g_s: T_d_moduli +28, dD_p +21.7, dD_e +21.7, kappa_D -21.7, dD_h +21.7, m32 +12.6, Vol -12.1, LamD_ratio +7.88, M_PS +6.3, M_s_in +6.3, mnu1_pred_eV +5.63, a23_split -2.57
- p: dD_p -8.34, dD_e -8.34, kappa_D +8.34, dD_h -8.34, LamD_ratio -3.03, seq_power +1, visible_p +1, yt_hi +0.176, alpha_G_inv -0.154, mnu1_pred_eV +0.154, a23_split -0.0667, hyperD7_dev +0.0649

## Shared-access rings (nodes carrying OUT/EDGE lights)
| node | access points | neighbours | counter-rotating share | strongest centre gear |
|---|---|---|---|---|
| U83 | 4 | 12 | 0.538 | g_s via dD_h x-108 |
| U43 | 5 | 34 | 0.908 | g_s via m32 x-50.4 |
| U86 | 4 | 32 | 0.225 | g_s via m32 x+50.4 |
| U39 | 4 | 31 | 0.5 | g_s via m32 x+37.8 |
| U56 | 5 | 8 | 0.385 | g_s via dD_e x-21.7 |
| U60 | 2 | 30 | 0.137 | g_s via m32 x+18.9 |
| U61 | 2 | 30 | 0.137 | g_s via m32 x+18.9 |
| U36 | 4 | 6 | 0.333 | g_s via M_PS x+12.6 |
| U84 | 2 | 34 | 0.75 | g_s via M_s_in x+6.84 |
| U41 | 1 | 6 | 0.833 | g_s via M_s_in x-3.68 |
| U44 | 6 | 41 | 0.171 | g_s via M_s_in x+1.13 |
| U87 | 1 | 12 | 0.667 | g_s via gs_m x-1 |
| U82 | 2 | 12 | 0.667 | g_s via gs_m x-1 |
| U53 | 1 | 0 | None | g_s via sin2w_pred x-0.801 |
| U48 | 0 | 0 | None | - |
| U50 | 1 | 7 | 0.714 | - |
| U58 | 1 | 7 | 0.714 | - |
| U59 | 1 | 7 | 0.429 | - |
| U62 | 1 | 7 | 0.429 | - |
| U76 | 0 | 0 | None | - |
| U63 | 2 | 7 | 0.714 | - |
| U55 | 0 | 0 | None | - |
| U42 | 0 | 0 | None | - |
