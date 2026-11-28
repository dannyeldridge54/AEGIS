# PREREG D2368 — Danny 16:19: "take the equation I gave you and run it backwards, from the starting point and the starting geometric sequence" (28 Nov 2026)
Written and pushed before the run. One run. DISCLOSURE: the continuum answer was worked out by hand before this lock (reflection number 3, plateau
coefficient 8.0, i.e. 9.6% above the exact 7.2983); what is NOT known beforehand is how Danny's geometric chain at his ratio reproduces it.
**Setup.** Danny's layered chain = sites on a geometric sequence y_j = q^j. On the lattice's own geometry, the chain equation toward the point at infinity
for our function (s = 3/2) is  -y^2 f'' + (3/4) f = 0  (the same operator as K10 with strength +3/4).
"Run it backwards": start at the SOURCE end (large y) with the pure growing profile f = y^(3/2) (the starting point), step inward along the geometric
sequence (ratio 1/q) down to the knot i at y = 1, and require what the lattice requires there: the profile is stationary at the knot (f'(1) = 0; term 1).
No other input. Output: the reflected amplitude R in f = y^(3/2) + R y^(-1/2), and the plateau coefficient (8/3) R, to compare with the exact lattice
values R = 4 zeta(2) / (2 zeta(3)) = 2.7369 and 7.2983 (term 3).
**Grid:** y from 1 to q^n >= 1e3; ratios q in {1.933, 1.6 (the package's), 1.578, 1.2, 1.05}; second-order finite differences on the non-uniform grid.
**PASS:** at Danny's q = 1.6 the chain's plateau coefficient is within 15% of 7.2983. Reported: every q; the continuum limit; the gap to exact (which
measures what the layers ABOVE the backbone — the x-dependent tower — contribute).
