# PREREG D2634 — RH board: fix the RH5 count wheel; refine RH8 at the knots (2026-11-29)
RH5 v2 (written before any comparison): at a knot, E = (const)^s zeta(s) L(s,chi_D). Its zeros up to T number
 N(T) = [T/2pi ln(T/2pi e) + 7/8] + [T/2pi ln(q T/2pi e) + c_L], with q = 3 (rho) or 4 (i), and c_L = 0 at leading order (the O(1) term is not fixed).
RH8 compass at tau = rho and i, T = 30: sign changes of Lambda = pi^-s Gamma(s) E_v3(tau, 1/2+it) at grids 0.05 / 0.025 / 0.0125.
 Each count is reported, with the median as the result.
PASS: the three grids agree (TRIANGULATED), and |median - RH5 v2| <= 1.5 at both knots.
Check: rho must give 11 (D2629's 11 zeros).
