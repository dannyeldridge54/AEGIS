# PREREG D2317 — Batch C: the keystone (origin of the plateau + holding the volume) (locked 28 Nov 2026 before running)
Own record first: D1541 (plateau tolerates |q| <~ 0.03 in m_3/2^2 ~ y^-q), D2037 (racetrack on T_vis: m_T/H ~ 3e-5), D2042 (He-Kachru-Westphal toy
ruled out; "known open problem of the field"), D2303, D2306a (single requirement: W large and flat on the plateau, zero at rho).
**C1 — can ANY holomorphic modular superpotential W(S) meet the single requirement? (analytic claim, checked numerically).**
Claim written before checking: with K = -ln(2y), W has modular weight -1. If W is finite and non-zero at the cusp (the only way m_3/2 is not exponentially
growing or decaying at large y) and holomorphic in the interior, then W^4 E_4 is a weight-0 holomorphic function finite at the cusp, hence constant, so
W = c E_4^(-1/4): this is INFINITE at rho (E_4(rho) = 0), not zero, and even so m_3/2^2 = |W|^2/(2y) falls as 1/y (q = 1, far outside |q| <= 0.03).
Numerical checks: (i) |E_4(rho)| < 1e-10 and |E_6(i)| < 1e-10; (ii) for W = E_4^(-1/4): d ln(m_3/2^2)/d ln y at y = 5, 20, 54 within 2% of -1;
(iii) for the two other natural candidates W = E_4/eta^10 (zero at rho) and W = eta^-2: the same slope at y = 20 (expected +5 pi y/3 - 1 and + pi y/3 - 1).
Verdict rule: NO-GO CONFIRMED if (i)-(iii) hold. Then the plateau cannot be the F-term of a modular W(S), and "one requirement" has no holomorphic solution.
**C2 — the remaining route for holding the volume: a Kallosh-Linde racetrack on a SECOND cycle, computed from scratch (no remembered formula).**
W = W0 + A e^(-aT) - B e^(-bT), a = 2 pi/N1, b = 2 pi/N2, K = -3 ln(T + Tbar). For each (N1 < N2 in 2..40; A, B in {0.1, 0.3, 1, 3, 10}): sigma_c from
W' = 0, W0 fixed by W(sigma_c) = 0 (supersymmetric Minkowski point), V(sigma) = e^K (K^{TTbar} |D_T W|^2 - 3 |W|^2) on the real axis, V'' by central differences
(step 1e-4 sigma_c), canonical mass m_sigma^2 = (2 sigma_c^2/3) V''. Keep points with sigma_c > 0 and a sigma_c >= 1 and b sigma_c >= 1 (one-instanton control).
Target: m_sigma >= H = 5.7e12 GeV = 2.34e-6 M_P. Report: number of controlled points, number meeting the target, the range of sigma_c and |W0| among them,
and the point with the largest sigma_c meeting the target. Rule: AVAILABLE if at least 1% of controlled points meet the target; RARE if fewer; NONE if zero.
This tests only whether such a heavy stabiliser exists with natural numbers; it does NOT show that v4's visible cycle (sigma = 20.15, light) is protected.
One run: tools/bridge/batch_c.py. Fixes via DEVIATIONS.
