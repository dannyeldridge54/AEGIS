# PREREG D2369 — Danny 16:24: attach to ONE torus, not three directions at once; start from there (28 Nov 2026)
Written and pushed before the run. One run. DISCLOSURE: by a known uniqueness theorem the full one-torus answer must be the exact function, so part (b)'s
target (7.2983) is expected; part (a) (the two-knot minimal version) was NOT computed beforehand.
**Setup.** D2368 ran the chain along one DIRECTION (y) only and landed 9.6% high. Danny's correction: the unit is one whole torus — both of its
directions (x and y) — and nothing from any other torus. So: start at the source with y^(3/2); allow only what one torus allows (patterns periodic in x that
die away toward the source: sqrt(y) K_1(2 pi n y) cos(2 pi n x)); and require only the torus's own symmetry at its knots. No zeta values, no other input.
    f(x, y) = y^(3/2) + R y^(-1/2) + sum_{n=1..M} a_n sqrt(y) K_1(2 pi n y) cos(2 pi n x)
(a) Minimal, two knots: M = 1; conditions: f stationary in y at i (0, 1) and at rho (1/2, sqrt(3)/2). Solve for R and a_1.
(b) Whole torus: M = 6; condition f(z) = f(-1/z) at 12 points z = x + 0.6 i, x = 0 ... 0.5 (least squares). Solve for R, a_1..a_6.
Output: R and the plateau coefficient (8/3) R; exact lattice values R = 2.7369, coefficient 7.2983; exact a_1/(norm) for reference = 16 pi/(2 zeta(3)) = 20.908.
**PASS:** (b) within 0.1% of 7.2983. Reported: (a)'s value and its distance — how much of the 9.6% the two knots alone recover.
