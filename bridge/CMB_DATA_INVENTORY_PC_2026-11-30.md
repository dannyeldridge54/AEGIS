# CMB data on Danny's PC (syndyr) — inventory, 30 Nov 2026 19:40 CT

Root: `C:\Users\Danny\ufe_data\packages\data` (Cobaya-style packages tree; code in `...\packages\code\planck` = clipy).

## Planck PR3 (2018), full baseline — `planck_2018\baseline\plc_3.0` (89 MB)
| Piece | File | Size |
|---|---|---|
| High-ℓ TT | `hi_l\plik\plik_rd12_HM_v22_TT.clik` | (plik 72 MB total) |
| High-ℓ TTTEEE | `hi_l\plik\plik_rd12_HM_v22b_TTTEEE.clik` | |
| High-ℓ lite | `hi_l\plik_lite\plik_lite_v22_TT.clik`, `plik_lite_v22_TTTEEE.clik` | 6.8 MB |
| Low-ℓ TT | `low_l\commander\commander_dx12_v3_2_29.clik` | 6.3 MB |
| Low-ℓ EE/BB | `low_l\simall\simall_100x143_offlike5_{EE,BB,EEBB}_Aplanck_B.clik` | 2.3 MB |
| Lensing | `lensing\smicadx12_Dec5_ftl_mv2_ndclpp_p_teb_consext8(.CMBmarged).clik_lensing` | 1.4 MB |
| Priors | `hi_l\plik\plik_recommended_priors.txt` | |
Native (no clik) low-ℓ: `planck_2018_lowT_native` (14 MB), `planck_2018_lowE_native` (2.1 MB).

## Planck PR4 (NPIPE)
- `planck_2020\hillipop` + `planck_2020\lollipop` (199 MB): Hillipop TTTEEE + Lollipop low-ℓ EE/EB, with PR4 foreground templates.
- `planck_NPIPE_CamSpec\CamSpec_NPIPE` (863 MB): CamSpec NPIPE 12.6 dataset + inverse covariance.
- `planck_supp_data_and_covmats` (14 MB): proposal covmats.

## ACT DR6
- `ACTDR6MFLike\v1.0\dr6_data.fits` (856 MB): multifrequency spectra (full foreground likelihood).
- `ACTDR6CMBonly\v1.0\dr6_data_cmbonly.fits` (9.2 MB): CMB-only foreground-marginalised.
- `ACT_dr6_likelihood\v1.2` (2.8 GB): DR6 lensing (ACT, ACT+Planck, CIB-deprojected, pol-only covmats; N1/N0 corrections).
- Archives also in `C:\Users\Danny\Downloads`: `ACT_dr6_likelihood_v1.2.tgz` (361 MB), `dr6_data.tar.gz` (413 MB).

## Non-CMB, same tree
`bao_data` (58 MB), `sn_data` (158 MB).

## NOT found on the PC (searched ufe_data, ufe lifes work, AEGIS_vault, Downloads, repos, CubeMind folders)
- SPT-3G (D1 / SPA / candl) — note: the cloud has `/home/claude/builds/spt_candl_data` (562 MB).
- BICEP/Keck BK18 (r constraint).
- Planck PR3 maps (only likelihoods/spectra are present, no sky maps).

## Verdict
Full CMB likelihood coverage for Planck 2018 + PR4 + ACT DR6 is local. For the CMB-SPA combination (F3 filter: n_s = 0.9684 ± 0.0030) the missing piece on the PC is SPT-3G; for r, BK18.
