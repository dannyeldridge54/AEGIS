# Source audit supporting the layered-scalar completion work

## Official KiDS public release inspected

Source page: https://kids.strw.leidenuniv.nl/sciencedata.php

Downloaded archive: https://kids.strw.leidenuniv.nl/DR4/data_files/KiDS1000_cosmic_shear_data_release.tgz

The archive README identifies three statistic families (COSEBIs, two-point functions, band powers), FITS files for their data and covariance, and CosmoSIS/KCAP configurations. Its `bp` FITS file is labeled `BlindC...`, has a `COVMAT` HDU of shape 200×200, a `PneE` table of 80 entries, and a `PeeE` table of 120 entries. `PeeE` rows contain tomographic BIN1/BIN2, ANGBIN, VALUE, and effective ANG; the multipole centers run from about 118.44 to 1266.44. The included KiDS `bp` configuration calls for the released band-power response, cuts 100≤ℓ≤1500, redshift-shift nuisance parameters, intrinsic alignments, CAMB/HMcode nonlinear power, and a likelihood module. The corresponding CosmoSIS/KCAP stack is not installed in this environment. A hand fit at band centers would omit the bandpower windows and would not be a survey-likelihood fit.

## Technical foundations used in the completion report

- Extra-dimensional/orbifold mode conditions and Newton-constant reduction: https://arxiv.org/html/hep-ph/0404096 and https://arxiv.org/html/hep-ph/9905221
- Discretized extra dimension, nearest-neighbor mass matrix, sine-squared spectrum for the periodic uniform case: https://arxiv.org/html/hep-th/0104005
- Weak-lensing kernel, Limber projection, and matter spectrum conventions: https://www.aanda.org/articles/aa/full_html/2022/09/aa42481-21/aa42481-21.html
- Weyl potential and distinction between lensing response and growth: https://www.nature.com/articles/s41467-024-53363-6
- Log-periodicity under an actual discrete-scale-invariance condition: https://www.sciencedirect.com/science/article/pii/S0370157397000768
- Scalar coupling and linear Yukawa screening: https://arxiv.org/html/1103.4215v2
- Dark-photon mass completions: https://arxiv.org/html/2405.08534v1
- The form A'∧F∧F is a 5-form: https://arxiv.org/html/1612.09503v1
- Codimension-two deficit/tension under specified stress and Einstein conventions: https://arxiv.org/abs/hep-th/0406141

These sources support standard conditional relations; none validates the proposed layered-scalar theory as a whole or supplies fit values for it.
