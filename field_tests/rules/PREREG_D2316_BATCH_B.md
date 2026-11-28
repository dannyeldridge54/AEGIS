# PREREG D2316 — Batch B: is the force threshold Btilde = -3.54 reachable from discrete N = 2 sector content, with no continuous dial? (locked 28 Nov 2026 before running)
Own notes first: D1880 (locked scan of the Z6-II fold's two N = 2 sectors: the rho torus fixed by theta^3 and the i torus fixed by theta^2; per-unit-b shifts
from E_rho = -ln(Im rho |eta(rho)|^4) and E_i = -ln(|eta(i)|^4)), D1881 (physical normalisation = variant A: b' of the N = 1 spectrum, no extra group
factor; weight-0 matter contributes T(R)(1 + 2n)), D2284 (d(1/alpha_s) = Btilde/(4 pi), Btilde = sum_j E_j (b'_3 - 12/7 b'_2 + 5/7 b'_1)_j; target centre -3.54,
1 sigma range [-4.34, -2.73]). v4's alpha_s = 0.1142 ALREADY includes one Higgs pair (D1880/D1881 closure), so this scan is for content BEYOND it.
Content scanned (per plane j = rho, i): n_d = 0..3 extra vector-like doublet pairs, n_t = 0..2 vector-like colour-triplet pairs, modular weight n = 0
(factor 1) — and, separately, n = -1 (factor -1) for the doublets. Per pair: doublets (b'_1, b'_2, b'_3) += (3/5, 1, 0) -> c = -9/7; triplets += (2/5, 0, 1) -> c = +9/7.
Btilde = sum_j E_j * (9/7) * f * (n_t,j - n_d,j).
Variant P (primary, as D1880): E_j from the complex structure only (E_rho, E_i computed from the eta function in the script).
Variant S (sensitivity): E_j + ln t_j with t_j = sqrt(20.15) = 4.489 for both planes (torus areas inferred from sigma_vis = 20.15 — an ASSUMPTION, flagged).
For every content: alpha_s and its pull from thresholds.evaluate(Btilde, 0).
Rules: REACHABLE-DISCRETE if at least one content with total extra pairs <= 3 gives |pull(alpha_s)| <= 1 in variant P. Report the minimal such content, the
full list of passing contents, the fraction passing (for look-elsewhere), and the same for variant S. If none passes in P: NOT REACHABLE with this content.
The verdict is conditional on (a) the v4 visible stack actually having that N = 2 content, (b) the heterotic-form threshold carrying over to D7 branes
(D1881 caveat), (c) control at g_s = 1.155. One run; fixes via DEVIATIONS.
