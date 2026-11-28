# PREREG D2354 — junction test 1: the layered tower's critical strength IS the lattice's spectral edge 1/4 (28 Nov 2026)
Written and pushed before the run. One run. Uses K10's operator unchanged (tools/bridge/k10_warped.py, function lam).
**Identity being tested (ours):** the lattice's equation toward the point at infinity for a mode of Laplace eigenvalue L, -y^2 f'' = L f, is the zero-energy
equation of K10's inverse-square well with strength c = -L. So a tower should switch on exactly at L = 1/4 (c = -1/4), the edge of the lattice's continuous
spectrum. In a finite box of log-length T with fixed ends the first negative state appears at c* = -1/4 - (pi/T)^2 (prediction written now).
**Run:** for T = ln(1e6) and T = ln(1e12), n = 4000 grid points: bisect on c in [-0.6, -0.2] for the onset of the first negative eigenvalue.
**PASS:** both onsets within 0.005 of -1/4 - (pi/T)^2 (i.e. -0.3017 and -0.2629), so the onset tends to -1/4 as T grows.
**Reported, not scored:** layer ratios q = exp(2 pi / R) for the lattice's first allowed frequencies R (LMFDB level 1: 9.53369526 odd, 12.1730083 odd,
13.7797513 even, 14.3585095 odd): these are literature inputs, and the handed package's q = 1.6 was labelled illustrative — agreement or not is NOT evidence.
**Not tested:** that the 4D physics of the layered model IS field-space quantum mechanics on the lattice (the identity is between equations); the sign of
mass-squared (junction test 3).
