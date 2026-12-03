# PREREG C427 E1 and lens track L1, L3, L4 (written 2 Dec 2026 21:05 CST, before the stages run)

E1 dark energy: the solved spectrum's lightest field (volume modulus, stage C2) vs H0: a thawing quintessence needs m <~ H0 ~ 1.5e-42 GeV.
If no field in the solved spectrum is that light, w = -1 (cosmological constant, C390/C392). Score (w0, wa) = (-1, 0) against every
DESI_w0wa_* registry entry with its correlation (2D Gaussian, chi^2 with 2 dof -> sigma). Verdict: PASS if the largest tension < 2 sigma,
EDGE if < 3 sigma, else DATA (the CC is the derived answer; the data tension is reported, nothing refit).

L2 removed: Danny, 28 Nov 2026, retired TorsionLambda ("old model that doesn't really fit"). Not run.

L1 vortex funnel (H-D2592), LENS: the 0.2 search layers (candidates -> controlled -> in window -> distinct in window -> board-best 1).
Statistic: coefficient of variation (CV) of the log survival ratios between consecutive layers. Null: 20000 random cascades with the same
first and last counts and the same number of layers (uniform random breakpoints in log space). p = share of null with CV <= observed.
Constant-ratio funnel claimed if p < 0.05. Backward reading = reciprocal ratios (true by construction; reported, not scored).

L3 dual engines (D2593), LENS regression: + / - residue engines mod 10^k - 1 and 10^k + 1, CRT gatherer returns a*b exactly for 2000
random pairs, k = 1..16; layer fusion (10^2k - 1) = (10^k - 1)(10^k + 1). PASS-as-regression if all exact.

L4 E(rho, s) (prize lens), LENS: Epstein zeta of the hexagonal lattice at rho: E(rho, s) = (sqrt3/2)^s 6 zeta(s) L(s, chi_-3), checked at
s = 3/2, 2, 5/2 to 30 digits against the direct lattice sum (Chowla-Selberg via mpmath, independent route); zeros of zeta(s) L(s, chi_-3) for
0 < t < 30 located and their real parts measured (|Re s - 1/2| < 1e-20). Known mathematics; recorded as a FACT check, not a proof of anything.
