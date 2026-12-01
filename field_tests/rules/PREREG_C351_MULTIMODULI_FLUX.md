# PREREG C351 — explicit flux vacua on the host with every toric complex-structure modulus at once (locked 2026-12-01 ~17:55 CT)
Why: C324's aligned one-ray model failed (kappa_eff = 5.1e7 pushes every vacuum past the D3 room). Danny 17:45: do the full solve.
Model: LCS prepotential from the mirror (P(7,2,12,6,3)[30] mirror: h11 = 49, 43 toric; basis of 43): F = -(1/6) k_abc z^a z^b z^c + (1/2) a_ab z^a z^b + b_a z^a + xi,
a_ab = (k_aab mod 2)/2 (labelled: integral-basis convention), b_a = c2_a/24, xi = -zeta(3) chi/(2 (2 pi i)^3), chi = -72 of the host. Periods (1, z^a, 2F - z^a F_a, F_a), pairing
S = [[0, I], [-I, 0]]. tau eliminated in closed form (tau-bar = f.S.Pi / h.S.Pi, as C324). Unknowns: 43 complex z^a; Newton with the real 86x86 Jacobian (finite differences).
APPROXIMATIONS (labelled): the 6 non-toric moduli are not in the model; no worldsheet-instanton corrections (LCS only).
Fluxes: integer f, h in Z^88, sparse (3-8 non-zero entries each, |entry| <= 4), tadpole N = h.S.f in 1..88 (the D3 room of C324).
Accepted vacuum: |D_a W|, |D_tau W| < 1e-8 (re-checked independently), Im z inside the mirror's Kahler cone (every hyperplane H.Im z >= 1: LCS validity), g_s = 1/Im tau in (0, 1).
Teeth: with n = 1 (quintic: k = 5, c2 = 50, chi = -200) the multi-moduli code must give the same D_z W as fluxvac.Model at random points (rel. 1e-10) and find quintic vacua.
Outcome: PASS if >= 1 accepted vacuum with W0 in the board's own IN window for W0 (measured on the record before the search) and g_s in the board's window;
PARTIAL if accepted vacua exist but none in both windows (report the nearest); MISS if none accepted (report how many converged and why they were rejected: cone, g_s, tadpole).
Budget: 20 minutes of both cores. A MISS is a real result (the LCS tadpole problem, 2010.10519), not a bug, if the teeth pass.
