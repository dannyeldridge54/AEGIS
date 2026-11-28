# PREREG D2380 — the handed package's log-periodic template on the newer KiDS-Legacy band powers, at fixed ratios (28 Nov 2026)
Written and pushed before the run. One run. Nothing below was computed beforehand; the file's structure (168 E-mode and 168 B-mode band powers, 21 bin
pairs x 8 bands, a 336 x 336 covariance, no window functions) was inspected, its values were not fitted.
**Data.** KiDS_Legacy_bandpowers.fits from the public KiDS-Legacy release, staged read-only from Danny's PC (ufe_data/kids_legacy). ASSUMPTION: the
covariance is ordered E-modes then B-modes (the order of the file's extensions), as the package assumed for KiDS-1000.
**Model (the package's own, kids_blind_bandpower_fit.py):** (A_pair + B_pair ln(l/300)) x [1 + eps cos(2 pi ln(l/300)/ln q + phase)], |eps| <= 0.1,
generalised least squares with the matching covariance block. Smooth null: eps = 0.
**Ratios tested (no free q):** the lattice's 1.933, 1.676, 1.578, 1.549 (D2354); the package's 1.6; the KiDS-1000 exploratory best 2.915.
**Stated limit, fixed now:** with eight band centres the data cannot resolve ratios below about exp(2 x median spacing in ln l) (the package's own
"Nyquist" number, 1.97 for KiDS-1000). Ratios below that limit are reported but marked UNRESOLVED and carry no weight either way.
**Controls:** (i) the same fits on the B-modes (expected: nothing); (ii) 20 control ratios evenly spaced in ln q between the resolution limit and 3.3.
**Verdict rules.** SUPPORT for a resolved ratio: E-mode improvement >= 9.0 AND larger than every control ratio AND B-mode improvement at that ratio < 4.0.
PERSISTENCE of the package's KiDS-1000 hint: improvement at q = 2.915 >= 6.0 on E-modes. Otherwise: NO SUPPORT / NOT PERSISTENT. Nothing here can be a
detection: effective band centres only, no survey pipeline (the package's own caveats apply unchanged).
