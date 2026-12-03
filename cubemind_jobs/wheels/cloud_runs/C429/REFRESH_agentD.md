# Data registry refresh audit, 2026-12-03

Registry: /home/claude/wheels_repo/cubemind_jobs/wheels/data_registry.json (not edited).
Rule: only values I read in a source I opened. Shift is measured in registry sigma.

## Changes found

| entry | registry | newest | source | date | >0.5 sigma? |
|---|---|---|---|---|---|
| dm21 | 7.50e-5 +- 0.12e-5 (JUNO 59 d) | 7.388e-5 +- 0.078e-5 | JUNO 207.2 d, arXiv:2609.37895 | 2026-09 | YES (0.93 sigma) |
| dm3l (NO) | 2.534e-3 +- 0.025e-3 (NuFIT 6.0) | 2.509e-3 +0.027/-0.025 (Dm31, JUNO alone) | arXiv:2609.37895 | 2026-09 | YES (1.0 sigma). Single experiment, not a global fit |
| omega_b | 0.02250 +- 0.00011 (P-ACT) | 0.022381 +- 0.000093 | CMB-SPA (SPT-3G D1+Planck+ACT), arXiv:2506.20707 Table 1 | 2025-06 | YES (1.1 sigma). The combination differs: SPA adds SPT |
| eta_B (derived = 273.9e-10 omega_b) | 6.163e-10 +- 0.030e-10 | 6.130e-10 +- 0.025e-10 | follows omega_b above | 2025-06 | YES (1.1 sigma) |
| s2th13 | 0.02195 +- 0.00058 (NuFIT 6.0 IC19) | 0.02248 +0.00055/-0.00059 | NuFIT 6.1 (Nov-2025 data, IC24+SK), read in arXiv:2608.19691 (could not open nu-fit.org) | 2025-11 | YES (0.91 sigma). A different data variant |
| s2th23 | 0.561 +- 0.05 | 0.470 +0.017/-0.014 | NuFIT 6.1 IC24+SK, arXiv:2608.19691 | 2025-11 | YES (1.8 sigma). The registry note already allows for the octant |
| delta_CP (NuFIT for reference) | -85 +- 49.5 deg (T2K+NOvA) | 212 (+26/-36) deg = -148 deg | NuFIT 6.1, arXiv:2608.19691 | 2025-11 | 1.3 sigma, but this is a different source (global fit vs T2K+NOvA). Informational only |
| sin2w_MZ | 0.23129 +- 0.00004 (PDG 2024) | 0.23122 +- 0.00006 | PDG RPP 2026 EW review, Table 10.2 | 2026 | YES (1.75 sigma). alpha2_inv_MZ moves to about 29.585, which is 0.25 sigma (no) |
| IGMF_lower_G | 7.1e-16 G | about 2e-17 G (conservative) | arXiv:2506.22285v2 (revised 2026-03-19). The bound weakens about 35x | 2026-03 | The bound changes (a limit, not a sigma value) |

## Confirmed unchanged (source opened)

- theta12: 0.3036 +- 0.0064, matches arXiv:2609.37895
- n_s: 0.9728 +- 0.0029 and r_95 < 0.034, match arXiv:2512.10613. CMB-only n_s is 0.9682 +- 0.0032
- Y_p: 0.2458 +- 0.0013, matches arXiv:2601.22239 (Yeh+ 2026). That paper also gives N_nu = 2.925 +- 0.082
- N_eff: 2.990 +- 0.070, matches arXiv:2603.13226
- S8_DESY6: 0.789 +- 0.012, matches arXiv:2601.14559
- beta_birefringence: 0.277 +- 0.057, matches arXiv:2608.06480. It is still not absolutely calibrated, so the BIREF-NULL rule still applies
- alpha_s: 0.1180 +- 0.0009. The PDG 2026 QCD review still quotes the 2025 average. FLAG 2024 gives 0.1183 +- 0.0007
- omega_c: CMB-SPA gives 0.12009 +- 0.00086, a 0.1 sigma shift
- tau_reio: CMB-SPA gives 0.0559 +- 0.0055, a 0.2 sigma shift
- m_t, M_H: consistent with the PDG 2026 EW inputs (172.60, 125.1)

## Not found or not confirmed (left as is)

DESI DR3 (no release found; DR2 is still the latest), KATRIN newer than 0.45 eV (the NuMass2026 talk would not load), neutron lifetime, Li7 plateau (2026 A&A papers give no new plateau value), running, D/H.
