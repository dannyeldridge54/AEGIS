# PREREG D2382 — pp: a finer-grained look for a log-periodic ripple: the high COSEBI modes of KiDS-Legacy (28 Nov 2026, evening)
Written and pushed before the run. One run. Only the file's STRUCTURE was inspected beforehand (20 modes x 21 bin pairs, E and B, 840 x 840 covariance);
no values were read.
**Why these data.** D2380: eight band powers cannot resolve ratios below 1.97. COSEBI mode n is a pattern with about n oscillations in ln(angle) across the
survey's range, so a ripple of ratio q in ln(scale) shows up near mode n ~ 2 ln(theta_max/theta_min)/ln(q): about n = 15 for q = 1.93, 18 for sqrt(3),
19 for 1.68; ratios below ~1.65 need n > 20 and stay unresolved [estimate from the mode count; the exact mapping needs the filter functions, not computed].
A smooth spectrum puts its signal in the first few modes; the survey itself uses the low modes only.
**Test (model-free, no theory curve):** chi-square against ZERO of the E-modes with n = 7..20 (all 21 pairs, 294 numbers, their covariance block);
the same for the B-modes (control); and the same per mode n (21 numbers each).
ASSUMPTION: covariance ordered E then B, modes in file order (as D2380).
**Verdict rules.** "RIPPLE-LIKE EXCESS" only if the E-mode block has p < 0.001 AND the B-mode block has p > 0.01 AND the excess is concentrated in a
window of at most 4 adjacent modes (those modes' summed chi-square >= half of the block's excess over its degrees of freedom). Otherwise "NO EXCESS SEEN".
**Stated limits.** A smooth cosmology is not exactly zero at n >= 7, so an excess spread over many modes is NOT a ripple; a null here bounds nothing
quantitatively without the filter functions. Nothing here can be a detection.
