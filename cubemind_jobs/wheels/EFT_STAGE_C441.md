# EFT stage (C436): what is still unsolved, quantified the standard way

Teeth: {'planted_Lambda': True, 'seesaw': {'ok': True, 'Lambda': 1210319999999999.8}, 'planted_order': {'ok': True, 'order': 3}}. 33 s.

## A. UFE failing lights (string scale M_s = 1.51e+15 GeV)
- EFT-WINDOW: 7
- NOT-EFT: 12
- STRUCTURE: 11
- SUB-STRING: 1
- TENSION: 5

| light | class | node scale E (GeV) | mismatch delta | Lambda (d6, tree) | Lambda range d6 loop..strong | sigma |
|---|---|---|---|---|---|---|
| U42:CKM | EFT-WINDOW | 100 | 0.213 | 217 | 17 .. 2.7e+03 | |
| U42:down_masses | EFT-WINDOW | 100 | 0.505 | 141 | 11 .. 1.8e+03 | |
| U42:nu_split | EFT-WINDOW | 100 | 0.745 | 116 | 9.2 .. 1.5e+03 | |
| U50:sound | EFT-WINDOW | 1e-12 | 0.233 | 2.07e-12 | 1.6e-13 .. 2.6e-11 | |
| U58:drift | EFT-WINDOW | 1e-13 | 0.823 | 1.1e-13 | 8.8e-15 .. 1.4e-12 | |
| U59:coupled | EFT-WINDOW | 1e-13 | 0.795 | 1.12e-13 | 8.9e-15 .. 1.4e-12 | |
| U62:desi_dark_energy | EFT-WINDOW | 1e-13 | 0.948 | 1.03e-13 | 8.2e-15 .. 1.3e-12 | |
| U36:O3_poles | NOT-EFT | 1e+12 | 1.72 | 7.63e+11 | 6.1e+10 .. 9.6e+12 | |
| U39:lvs_barrier | NOT-EFT | 1e+16 | 339 | 5.44e+14 | 4.3e+13 .. 6.8e+15 | |
| U41:leptogenesis | NOT-EFT | 1e+11 | 2.36e+06 | 6.51e+07 | 5.2e+06 .. 8.2e+08 | |
| U42:PMNS | NOT-EFT | 100 | 3.08 | 57 | 4.5 .. 7.2e+02 | |
| U42:lepton_masses | NOT-EFT | 100 | 1.41 | 84.1 | 6.7 .. 1.1e+03 | |
| U42:up_masses | NOT-EFT | 100 | 1.29 | 88 | 7 .. 1.1e+03 | |
| U53:sin2w | NOT-EFT | 1e+16 | 2.95 | 5.82e+15 | 4.6e+14 .. 7.3e+16 | |
| U61:IGMF | NOT-EFT | 1e-13 | 1.72 | 7.63e-14 | 6.1e-15 .. 9.6e-13 | |
| U82:vac_budget | NOT-EFT | 1e+15 | 4.03 | 4.98e+14 | 4e+13 .. 6.3e+15 | |
| U82:vac_point | NOT-EFT | 1e+15 | 1.72 | 7.63e+14 | 6.1e+13 .. 9.6e+15 | |
| U83:relic_pion | NOT-EFT | 0.001 | 2.13e+10 | 6.85e-09 | 5.5e-10 .. 8.6e-08 | |
| U87:gauge_abs | NOT-EFT | 1e+15 | 3.15 | 5.63e+14 | 4.5e+13 .. 7.1e+15 | |
| U36:birefringence | STRUCTURE | | | | | |
| U44:dark_energy_Omega_Lambda | STRUCTURE | | | | | |
| U55:knob_down | STRUCTURE | | | | | |
| U55:knob_lepton | STRUCTURE | | | | | |
| U55:knob_up | STRUCTURE | | | | | |
| U63:scalar_axion | STRUCTURE | | | | | |
| U76:cmb_spectra | STRUCTURE | | | | | |
| U83:pi0_BBN | STRUCTURE | | | | | |
| U83:relic | STRUCTURE | | | | | |
| U84:nu_osc_scale | STRUCTURE | | | | | |
| U86:proton | STRUCTURE | | | | | |
| U53:hypercharge_D7 | SUB-STRING | 1e+16 | 0.935 | 1.03e+16 | 8.2e+14 .. 1.3e+17 | |
| U43:neutron_lifetime_beam | TENSION | 0.1 | | | | 2.62 |
| U44:BBN_elements_Li7H | TENSION | 0.001 | | | | 7.8 |
| U48:extra_radiation | TENSION | 1e-09 | | | | 21.3 |
| U48:lensing_S8_DES | TENSION | 1e-09 | | | | 3.58 |
| U60:moduli_axionDR | TENSION | 2000000.0 | | | | 21.2 |

## B. Prize residuals
- YM toy (h = 0.5): finite-size series order 4: g_inf = 1.00011 +- 2e-05 vs exact 1.0 -> FAIL (toy)
- BSD 32a2 (rank 0): y^2 = x^3 - x: rank 0, re-read r = -4.610 +- 1.4 (series order 4)
- BSD 37a1 (rank 1): y^2 + y = x^3 - x: rank 1, re-read r = 1.050 +- 0.018 (series order 2)
- BSD 389a1 (rank 2): y^2 + y = x^3 + x^2 - 2x: rank 2, re-read r = 1.072 +- 0.23 (series order 3)
- BSD 5077a1 (rank 3): y^2 + y = x^3 - 7x + 6: rank 3, re-read r = 7.926 +- 2.2 (series order 4)
- PNP: ln W = lc + b n + k ln n, best order 2: coef [1.3246, 0.0625] +- [0.083, 0.003]
- RH S(T) window T~327: mean -0.000, var 0.139 vs Selberg leading 0.089
- RH S(T) window T~952: mean -0.002, var 0.154 vs Selberg leading 0.098
- RH S(T) window T~1577: mean +0.003, var 0.159 vs Selberg leading 0.101
- RH S(T) window T~2202: mean +0.002, var 0.163 vs Selberg leading 0.103
