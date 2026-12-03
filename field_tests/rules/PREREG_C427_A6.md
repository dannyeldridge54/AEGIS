# PREREG C427 A6 - uplift and dS (written 2 Dec 2026 21:55 CST)
Disclosure: one exploratory scan (same potential, uplift factors 0.5-1.6) was seen before this lock (Minkowski reachable near 1.15x, runaway
beyond ~1.5x). Method: LVS potential in (Vol, tau_s) with the solved W0, g_s, A = 1, a = 2 pi, xi = |chi| zeta(3)/(2 (2 pi)^3):
V = 8 a^2 A^2 sqrt(tau_s) e^{-2 a tau_s}/(3 Vol) - 4 a A W0 tau_s e^{-a tau_s}/Vol^2 + 3 xi W0^2/(4 g_s^1.5 Vol^3) + delta/Vol^(4/3)
(anti-D3 in a warped throat). Find delta for V_min = 0 by bisection; Hessian of V in (ln Vol, tau_s) at the minimum.
PASS if a Minkowski minimum exists with both Hessian eigenvalues > 0; also report the largest dS uplift before the runaway and the Vol shift.
Labelled: two-field truncation (complex structure and dilaton integrated out at the solved point).
