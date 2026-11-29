# PREREG D2567 — three engines pulsing side by side until the field is stable (Danny 09:36-09:37: like the Janus pulsing, three spinning and reaching out at once; layer it until it's stable)
Locked 29 Nov 2026 before computing.
Engines (each pulse p = 1, 2, ... adds one layer):
 V (visible, knot rho): strings (m, n), max(|m|,|n|) <= 2^p (both orientations; the reversed strings = the negative side of the lattice), field E(tau,3/2) = sum' y^{3/2}/|m + n tau|^3 and its
   y-derivative, on the line x = 1/2; output F(y) = (4/9) y^2 (d_y ln E)^2 at y = 1, 2, 5, 20.
 D (dark, knot i): same on x = 0, output F at y = 1.5, 2, 5, 20.
 N (negative space, the s <-> 1-s mirror): E(tau, -1/2) by its wound-string (Bessel) series, terms n = 1..2^p:
   E(tau,-1/2) = -zeta(3) y^{3/2}/(2 pi^2) - y^{-1/2}/6 - (4/pi) y^{1/2} sum_n sigma_2(n)/n K_1(2 pi n y) cos(2 pi n x)   [Chowla-Selberg at s = -1/2; constant terms derived by the limit
   Gamma(-1+e) zeta(-2+2e) -> -2 zeta'(-2) = zeta(3)/(2 pi^2); derivation mine, checked by the identity below]; output F at the same points as V and D.
Stability rule: an engine is STABLE at the first pulse where every output changes by < 1e-4 (relative) from the previous pulse. The FIELD is stable when all three are stable AND the cross-check
holds: N's E(tau,-1/2) = -E(tau,3/2)/(4 pi^2) with V's/D's E, to 1e-3 at every point (D2501's identity). Max pulse 12 (strings up to 4096 per side; ~6.7e7 per point).
Counts per pulse: strings connected (V, D), wound strings (N, with divisor weight), and on V for p <= 10: Eisenstein-prime strings (norm m^2 + mn + n^2 a prime = 1 mod 3 or = 3, or m + n rho
= unit x a rational prime = 2 mod 3). Report-only: whether any per-pulse count is a Mersenne number (H-D2558 storage; no claim).
Verdict: STABLE at pulse P (report P and the strings counted per engine) or NOT-STABLE by pulse 12.
