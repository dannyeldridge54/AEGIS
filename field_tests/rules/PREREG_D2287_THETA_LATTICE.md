# PREREG D2287 — Lattice (theta) energy over the shape plane: hexagonal minimum, square saddle (locked 28 Nov 2026)
**Quantity.** theta(tau; a) = sum over (m,n) != (0,0) of exp(-pi a |m tau + n|^2 / y), tau = x + i y (unit-area 2D lattice with Gaussian pair
interaction; Montgomery's theorem: minimised by the hexagonal lattice for every a > 0).
**Hypotheses (before computing).** For a in {0.5, 1, 2}: H1 gradient zero at rho and at i (< 1e-10 relative); H2 Hessian at rho positive and isotropic
(y^2 f_xx = y^2 f_yy, f_xy = 0); H3 at i the Hessian has one negative and one positive eigenvalue (saddle), f_xy = 0; H4 theta(rho) < theta(i);
H5 mirror symmetry theta(x,y) = theta(-x,y) exactly (CP fold), checked at 3 random points.
**Method.** mpmath dps 30, sum |m|,|n| <= 12, derivatives by mp.diff. Run once. Output field_tests/results/d2287_theta_lattice.json.
**Pass.** All five hold for all three a.
