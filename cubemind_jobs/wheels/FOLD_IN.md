# Fold-in (C434): unknown physics folded into every failing node

Teeth synthetic {'T1': True, 'T2': True, 'T3': True}; real {'T1': True, 'T2': True, 'T3': True, 'T4': True, 'T5': True}; lead {'IN': 107, 'EDGE': 15, 'OUT': 21}; points 101; 25 s.

Positive control 'Vol = c W0 exp(a/g_s)': {'unknown': {'a': 1.235810323568677, 'c': 0.05293798057864119}, 'err': {'a': 1.3328428221904227e-16, 'c': 6.026478290228432e-17}, 'rel_rms': 1.5254965324123109e-15, 'bic_theory': -6814.080948192303, 'bic_cubic': -1803.7318681787824}

Negative control 'Vol = c W0^k': {'unknown': {'c': 3617.338023061095, 'k': 1.292750736317977}, 'rms': 1.489435500119748, 'bic_theory': 88.88977821040375, 'bic_cubic': -1803.7318681787824}

## Classes
- CONST: 17
- LAW: 8
- RIGID-D: 11

| light | class | kind | degree | margin at lead | mean | spread | predicts IN on (of n) | turns IN at |
|---|---|---|---|---|---|---|---|---|
| U36:O3_poles | CONST | condition | 0 | 1 | 1 | 0 | 0 of 101 |  |
| U42:CKM | CONST | bound | 0 | 0.193 | 0.193 | 8.33e-17 | 0 of 101 |  |
| U42:PMNS | CONST | bound | 0 | 1.41 | 1.41 | 2.22e-16 | 0 of 101 |  |
| U42:down_masses | CONST | bound | 0 | 0.409 | 0.409 | 1.11e-16 | 0 of 101 |  |
| U42:lepton_masses | CONST | bound | 0 | 0.881 | 0.881 | 4.44e-16 | 0 of 101 |  |
| U42:nu_split | CONST | bound | 0 | 0.557 | 0.557 | 2.22e-16 | 0 of 101 |  |
| U42:up_masses | CONST | bound | 0 | 0.829 | 0.829 | 2.22e-16 | 0 of 101 |  |
| U43:neutron_lifetime_beam | CONST | pull | 0 | -2.62 | -2.62 | 1.78e-15 | 0 of 101 |  |
| U44:BBN_elements_Li7H | CONST | pull | 0 | 7.8 | 7.8 | 4.44e-15 | 0 of 101 |  |
| U48:extra_radiation | CONST | pull | 0 | 21.3 | 21.3 | 3.55e-15 | 0 of 101 |  |
| U50:sound | CONST | bound | 0 | 0.209 | 0.209 | 2.78e-17 | 0 of 101 |  |
| U58:drift | CONST | bound | 0 | 0.6 | 0.6 | 1.11e-16 | 0 of 101 |  |
| U59:coupled | CONST | bound | 0 | 0.585 | 0.585 | 0 | 0 of 101 |  |
| U60:moduli_axionDR | CONST | pull | 0 | 21.2 | 21.2 | 7.11e-15 | 0 of 101 |  |
| U61:IGMF | CONST | bound | 0 | 1 | 1 | 0 | 0 of 101 |  |
| U62:desi_dark_energy | CONST | bound | 0 | 0.667 | 0.667 | 2.22e-16 | 0 of 101 |  |
| U82:vac_point | CONST | bound | 0 | 1 | 1 | 0 | 0 of 101 |  |
| U39:lvs_barrier | LAW | condition | 3 | 5.83 | 3.96 | 2.34 | 0 of 101 | g_s* 0.153 (extrap.) |
| U41:leptogenesis | LAW | bound | 3 | 14.7 | 15.3 | 0.85 | 0 of 101 | g_s* 0.0296 (extrap.) |
| U48:lensing_S8_DES | LAW | pull | 3 | 3.58 | 3.58 | 1.83e-06 | 0 of 101 | g_s* 7.62e-09 (extrap.) |
| U53:hypercharge_D7 | LAW | bound | 2 | 0.66 | 0.5 | 0.573 | 13 of 101 | g_s* 0.087 (extrap.) |
| U53:sin2w | LAW | bound | 3 | 1.37 | 1.29 | 0.116 | 0 of 101 | g_s* 0.963 (extrap.) |
| U82:vac_budget | LAW | bound | 1 | 1.62 | 1.5 | 0.137 | 0 of 101 | g_s* 0.536 (extrap.) |
| U83:relic_pion | LAW | bound | 3 | 23.8 | 25.2 | 1.81 | 0 of 101 | g_s* 0.0377 (extrap.) |
| U87:gauge_abs | LAW | bound | 1 | 1.42 | 1.54 | 0.137 | 0 of 101 | g_s* 0.0256 (extrap.) |
| U36:birefringence | RIGID-D | discrete | | | | | | |
| U44:dark_energy_Omega_Lambda | RIGID-D | discrete | | | | | | |
| U55:knob_down | RIGID-D | discrete | | | | | | |
| U55:knob_lepton | RIGID-D | discrete | | | | | | |
| U55:knob_up | RIGID-D | discrete | | | | | | |
| U63:scalar_axion | RIGID-D | discrete | | | | | | |
| U76:cmb_spectra | RIGID-D | discrete | | | | | | |
| U83:pi0_BBN | RIGID-D | discrete | | | | | | |
| U83:relic | RIGID-D | discrete | | | | | | |
| U84:nu_osc_scale | RIGID-D | discrete | | | | | | |
| U86:proton | RIGID-D | discrete | | | | | | |

## Laws in full (coefficients +- Fisher errors; monomials z1^i z2^j, z1 = dln g_s, z2 = dln W0) and their quadratized form
- **U39:lvs_barrier** (deg 3): z1^0z2^0: +5.83+-3.1e-05, z1^1z2^0: -18.9+-0.00026, z1^0z2^1: -8.14e-05+-6.4e-05, z1^2z2^0: +8.69+-0.0027, z1^1z2^1: -0.000217+-0.00052, z1^0z2^2: -5.1e-05+-0.0001, z1^3z2^0: -2.61+-0.0075, z1^2z2^1: +0.000941+-0.0019, z1^1z2^2: +0.00146+-0.00063, z1^0z2^3: +0.00025+-0.0001; quadratized max deviation 1.8e-15; IN points: []
- **U41:leptogenesis** (deg 3): z1^0z2^0: +14.7+-1e-05, z1^1z2^0: +6.3+-8.6e-05, z1^0z2^1: -0.5+-2.1e-05, z1^2z2^0: -2.9+-0.00089, z1^1z2^1: +7.23e-05+-0.00017, z1^0z2^2: +1.7e-05+-3.3e-05, z1^3z2^0: +0.872+-0.0025, z1^2z2^1: -0.000314+-0.00063, z1^1z2^2: -0.000487+-0.00021, z1^0z2^3: -8.32e-05+-3.4e-05; quadratized max deviation 3.6e-15; IN points: []
- **U48:lensing_S8_DES** (deg 3): z1^0z2^0: +3.58+-1e-07, z1^1z2^0: +2.25e-05+-8.3e-07, z1^0z2^1: -8.4e-07+-2.1e-07, z1^2z2^0: -0.000174+-8.6e-06, z1^1z2^1: +1.68e-05+-1.7e-06, z1^0z2^2: -9.15e-08+-3.2e-07, z1^3z2^0: +0.000345+-2.4e-05, z1^2z2^1: -4.31e-05+-6.1e-06, z1^1z2^2: -2.99e-06+-2e-06, z1^0z2^3: -6.63e-07+-3.3e-07; quadratized max deviation 8.9e-16; IN points: []
- **U53:hypercharge_D7** (deg 2): z1^0z2^0: +0.676+-0.067, z1^1z2^0: +0.918+-0.74, z1^0z2^1: +0.111+-0.14, z1^2z2^0: -12+-2.8, z1^1z2^1: +0.707+-0.79, z1^0z2^2: +0.382+-0.14; quadratized max deviation 3.3e-16; IN points: [{'g_s': 0.13926042374254888, 'W0': 2.6999679552139346, 'src': 'vacuum'}, {'g_s': 0.1412334863717096, 'W0': 3.2188343197713944, 'src': 'vacuum'}]
- **U53:sin2w** (deg 3): z1^0z2^0: +1.37+-2.2e-06, z1^1z2^0: -0.801+-1.8e-05, z1^0z2^1: +0.0572+-4.6e-06, z1^2z2^0: +0.11+-0.00019, z1^1z2^1: +0.0361+-3.7e-05, z1^0z2^2: -0.00128+-7.2e-06, z1^3z2^0: -0.0136+-0.00054, z1^2z2^1: +0.0104+-0.00014, z1^1z2^2: -0.00239+-4.5e-05, z1^0z2^3: +6.59e-05+-7.3e-06; quadratized max deviation 2.2e-16; IN points: []
- **U82:vac_budget** (deg 1): z1^0z2^0: +1.62+-7.1e-17, z1^1z2^0: -1+-4e-16, z1^0z2^1: -9.41e-18+-1e-16; quadratized max deviation 4.4e-16; IN points: []
- **U83:relic_pion** (deg 3): z1^0z2^0: +23.8+-1.6e-05, z1^1z2^0: +14.2+-0.00014, z1^0z2^1: -0.491+-3.4e-05, z1^2z2^0: -6.47+-0.0014, z1^1z2^1: -0.0116+-0.00028, z1^0z2^2: +0.000234+-5.3e-05, z1^3z2^0: +1.84+-0.004, z1^2z2^1: +0.00869+-0.001, z1^1z2^2: -0.00088+-0.00033, z1^0z2^3: -0.000114+-5.4e-05; quadratized max deviation 7.1e-15; IN points: []
- **U87:gauge_abs** (deg 1): z1^0z2^0: +1.42+-1e-16, z1^1z2^0: +1+-5.7e-16, z1^0z2^1: -3.21e-18+-1.5e-16; quadratized max deviation 2.2e-16; IN points: []
