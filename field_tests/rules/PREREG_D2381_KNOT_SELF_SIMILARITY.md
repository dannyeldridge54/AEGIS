# PREREG D2381 — pp: is there a discrete scale ratio built into the lattice of strings itself? (28 Nov 2026, evening)
Written and pushed before the run. One run. DISCLOSURE: this is a known property of these two special lattices (expected to pass); the comparison with the
KiDS controls at the end uses numbers from D2380 that I have ALREADY SEEN, so that part is post hoc and carries no evidential weight.
**Statement.** The lattice of strings {m + n S} (D2378) is carried into itself by a rotation-plus-rescaling only at special values of S. At the knot i,
multiplying every point by (1 + i) rescales all tensions by sqrt(2); at the knot rho, multiplying by (1 - rho) rescales them by sqrt(3). At a generic
S no rescaling other than by whole numbers does this.
**Computed:** for S = i, rho and a generic S = 0.3 + 1.3 i: take all lattice points with |m|, |n| <= 6, multiply by the stated factor, and test whether
every image is again a lattice point (integer coordinates to 1e-9); report the fraction that are, the scale factor, and the shell radii
(distinct tensions) with their multiplicities up to radius-squared 13.
**PASS:** fraction 1 at i (factor sqrt 2) and at rho (factor sqrt 3); fraction < 1 for the generic S with both factors.
