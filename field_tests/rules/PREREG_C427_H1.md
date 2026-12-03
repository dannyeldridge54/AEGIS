# PREREG C427 H1 - pulls and chi^2 of the Gaussian lights (written 2 Dec 2026 23:55 CST, before the run)
Every board light that is a Gaussian pull goes through live_board.gl(z) or breath's pl(z). H1 records each z (with the calling unit) during one
spin of the lead at the solved vacuum. Statistic: chi^2 = sum z^2 over the recorded pulls, dof = number of pulls (no parameter is fitted to
these data: the vacuum was chosen by light counts, a selection effect that Q measures; reported, not corrected here), p-value from chi^2(dof).
Lights decided by inline thresholds (most of the board) are not pulls and are listed only as a count. Status: PASS if p > 0.05, EDGE if
p > 0.003, else FAIL. Also reported: the three largest |z|.
