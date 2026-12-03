# Cube fold (C445): the failing set as a 9-cell cube, split, folded, folded back

Teeth {'T1': True, 'T2': True, 'T3': True}; 175.3 s. Requirement state only.

Lead failing 38 -> merged cells 30 -> after the joint fold-back 26 (global pair press: 26).

## Cube before
| epoch \ sector | VISIBLE | DARK | VACUUM |
|---|---|---|---|
| HIGH | 2 | 0 | 7 |
| MID | 10 | 1 | 2 |
| LOW | 0 | 6 | 10 |

## Cube after
| epoch \ sector | VISIBLE | DARK | VACUUM |
|---|---|---|---|
| HIGH | 1 | 0 | 4 |
| MID | 9 | 1 | 2 |
| LOW | 0 | 4 | 5 |

## Cells
- **HIGH/VISIBLE** (2 lights):
  - U53:hypercharge_D7, U53:sin2w: moves {'hyperD7_dev': 0.1808550212082248} -> still failing ['U53:sin2w']
- **HIGH/VACUUM** (7 lights, split by unit into 4):
  - U36:O3_poles, U36:asymmetry_tuning, U36:birefringence, U36:matter_asymmetry: moves {'rotation_mechanism': 1.0, 'beta_dtheta': 3.0, 'beta_calibrated': 1.0} -> still failing ['U36:O3_poles', 'U36:asymmetry_tuning']
  - U39:lvs_barrier: moves {'vol_stab_inf': 1.0} -> still failing none
  - U41:leptogenesis: moves none -> still failing ['U41:leptogenesis']
  - U87:gauge_abs: moves none -> still failing ['U87:gauge_abs']
- **MID/VISIBLE** (10 lights, split by unit into 3):
  - U42:CKM, U42:PMNS, U42:down_masses, U42:lepton_masses, U42:nu_split, U42:up_masses: moves none -> still failing ['U42:CKM', 'U42:PMNS', 'U42:down_masses', 'U42:lepton_masses', 'U42:nu_split', 'U42:up_masses']
  - U43:neutron_lifetime_beam: moves none -> still failing ['U43:neutron_lifetime_beam']
  - U55:knob_down, U55:knob_lepton, U55:knob_up: moves {'lepton_circulant': 1.0} -> still failing ['U55:knob_down', 'U55:knob_up']
- **MID/DARK** (1 lights):
  - U60:moduli_axionDR: moves none -> still failing ['U60:moduli_axionDR']
- **MID/VACUUM** (2 lights):
  - U84:nu_osc_scale, U86:proton: moves none -> still failing ['U84:nu_osc_scale', 'U86:proton']
- **LOW/DARK** (6 lights):
  - U48:extra_radiation, U48:lensing_S8_DES, U56:alpha_MZ, U83:pi0_BBN, U83:relic, U83:relic_pion: moves {'xi_D': 0.0002, 'LamD_ratio': 0.20550290308915492} -> still failing ['U48:extra_radiation', 'U48:lensing_S8_DES', 'U56:alpha_MZ', 'U83:relic']
- **LOW/VACUUM** (10 lights, split by unit into 8):
  - U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda: moves none -> still failing ['U44:BBN_elements_Li7H', 'U44:dark_energy_Omega_Lambda']
  - U50:sound: moves {'wa_thread': -0.1} -> still failing none
  - U58:drift: moves {'wa_thread': -0.3} -> still failing none
  - U59:coupled: moves {'wa_thread': -0.3} -> still failing none
  - U61:IGMF: moves none -> still failing ['U61:IGMF']
  - U62:desi_dark_energy: moves none -> still failing ['U62:desi_dark_energy']
  - U63:scalar_axion, U63:scalar_dark_energy: moves {'w0_thread': -0.9009507673093053} -> still failing none
  - U76:cmb_spectra: moves none -> still failing ['U76:cmb_spectra']

## Cross-cell conflicts (same input, different values): {'wa_thread': [-0.3, -0.1]}

## Joint state after fold-back
- hyperD7_dev: 0.1809
- rotation_mechanism: 1
- beta_dtheta: 3
- beta_calibrated: 1
- vol_stab_inf: 1
- lepton_circulant: 1
- xi_D: 0.0002
- LamD_ratio: 0.2055
- wa_thread: -0.3915
- w0_thread: -0.901
- coupled_dphi: 1

## Residue (26): U36:O3_poles, U36:asymmetry_tuning, U41:leptogenesis, U42:CKM, U42:PMNS, U42:down_masses, U42:lepton_masses, U42:nu_split, U42:up_masses, U43:neutron_lifetime_beam, U44:BBN_elements_Li7H, U44:dark_energy_Omega_Lambda, U48:extra_radiation, U48:lensing_S8_DES, U53:sin2w, U55:knob_down, U55:knob_up, U56:alpha_MZ, U60:moduli_axionDR, U61:IGMF, U62:desi_dark_energy, U76:cmb_spectra, U83:relic, U84:nu_osc_scale, U86:proton, U87:gauge_abs
