# PREREG D2319 — Batch E: does a known fold contain the "single object"? Exceptional seven-branes at constant coupling rho (locked 28 Nov 2026 before running)
Literature read first (fetched): Dasgupta-Mukhi, "F-theory at constant coupling", hep-th/9606044 — F-theory on K3 has constant-coupling branches exactly at
tau = i and tau = e^{i pi/3}; orbifold limits: T^4/Z3 at rho with E6 x E6 x E6; T^4/Z6 at rho with E8 x E6 x SO(8); T^4/Z4 at i with E7 x E7 x SO(8);
24 seven-branes each; coupling of order one; geometric (Kodaira/Tate) description.
Dual Coxeter numbers (the N in a gaugino-condensate exponent a = 2 pi/N): SO(8) 6, E6 12, E7 18, E8 30.
Computation: the Batch C racetrack (same code path, tools/bridge/batch_c.py functions re-implemented identically) for the pairs available on each branch:
Z6 at rho: (6, 12), (6, 30), (12, 30); Z4 at i: (6, 18); [Z3 at rho has three equal E6 factors: no racetrack from equal exponents — recorded, not run].
Part 1 (natural prefactors A, B in {0.1, 0.3, 1, 3, 10}): for each pair the range of sigma_c, the fraction of controlled points (a sigma, b sigma >= 1) with
m_sigma >= H = 5.7e12 GeV, and the m_sigma range.
Part 2 (v4's visible cycle sigma = 20.15, fixed by alpha_G^-1 = sigma + 9 Im rho = 27.94): for each pair the ratio A/B needed to put sigma_c = 20.15, the
resulting m_sigma (B = 1) and |W0|. Naturalness labels: NATURAL if 0.01 <= A/B <= 100; MILD if within a further factor 10; TUNED otherwise.
Rules: FOUND if some pair on the rho branch is heavy (m_sigma >= H) at sigma = 20.15 with A/B NATURAL or MILD; PARTIAL if heavy only at smaller sigma;
NOT FOUND otherwise. Also record, as a coincidence to be assessed and given NO evidence weight: v4's condensate ranks are 6 (visible) and 12 (dark) — the dual
Coxeter numbers of SO(8) and E6 on the Z6 branch.
Scope: this tests only the stabiliser. It does not build the Standard Model on these branes, does not show N = 1 supersymmetry on a threefold, and does not
compute the tadpole of a compact model.
