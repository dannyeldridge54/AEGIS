# PREREG D2574 — the hold with the strong-coupling (full E(tau,3/2)) alpha'^3 term at rho (exit 2 of D2566)
Locked 29 Nov 2026 before computing. At g_s ~ 1 the alpha'^3 coefficient is not its weak-coupling value: zeta(3) g_s^{-3/2} -> E(tau,3/2)/2 (Green-Gutperle). At tau = rho, E(rho,3/2) =
8.89274510040 (five-ring anchor) vs the weak-coupling 2 zeta(3) (sqrt3/2)^{3/2} = 1.938: x4.59. So xi(rho) = -chi E(rho,3/2)/(4 (2 pi)^3) = -chi x 8.963e-3: chi = -12 -> xi = +0.1076;
chi = +12 -> -0.1076. Engine: D2559/D2566's code with xi fixed to these values (implemented by the equivalent g_s_eff = 0.418), variant A (P^2 condensate N_s 2-8, W0 1e-4..10) and
variant B (+ big-cycle condensate N_b 10-300, W0 1e-4, 1e-2, 1).
Verdict: FULL-E-HOLDS if a stable minimum with 5e3 <= Vol <= 5e4 exists for chi = -12 (mirror side) or chi = +12; report which; else NONE. Minima at Vol > 1e12 with ~0 Hessian are excluded as
flat-region artefacts (D2566's rule, now written in advance).
