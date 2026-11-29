# PREREG D2466 — weight 3/2 on the level-3 ring at the visible-SUSY point (locked before running)
Field: E3(tau) = E(tau, 3/2) + E(3 tau, 3/2) (shapes.E, as D2288 but s = 3/2). Our potential is F = (4/9) y^2 |d ln E3|^2, which is >= 0 and = 0 exactly
where E3 is critical, so a critical point of E3 of ANY type (min, max or saddle) is a zero of F, i.e. a vacuum of our potential shape.
Points: Fricke tau_F = i/sqrt3 (the visible SU(2) SUSY point, D2463/D2465); Gamma_0(3) fixed point 1/2 + i/(2 sqrt3); i and rho as controls.
Measured: relative gradient g = |grad E3| y / E3 (central differences, h = 1e-4, as D2288); Hessian type of E3; F at each point.
Rules: CRITICAL if g < 1e-6. VERDICT: VACUUM AT SUSY POINT if tau_F is CRITICAL; NOT if g > 1e-3; UNCLEAR otherwise.
Disclosed expectation: E3 is invariant under the Fricke involution tau -> -1/(3 tau) (it swaps the two terms) and under x -> -x; tau_F is an isolated fixed point
of the Fricke map, so the gradient must vanish there for any s. I therefore expect CRITICAL (a derivation check, not a discovery); the new information is the
Hessian type at s = 3/2 and whether i and rho stop being critical, as at s = 2.
One run. Script tools/field_engine/fricke32_d2466.py.
