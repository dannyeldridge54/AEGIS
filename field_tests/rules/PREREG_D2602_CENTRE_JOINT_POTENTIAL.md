# PREREG D2602 — CENTRE: one post-inflation potential for the volume, racetrack (term 12) + two-term LVS-type hold (P engine), derived and run (Danny 11:47: "lock that in the center and derive it")
Locked 29 Nov 2026 before computing.
Joint potential in the size s (canonical phi = sqrt(3/2) ln s, M_P = 1; s ~ tau_b = Vol^{2/3} up to the dictionary lambda: tau_b = lambda s):
 V(s) = V_inf [ r(N) sigma K0 (s - s*)^2 + h F_T(s) (copy, fading) ] + V_2t(s),  V_2t = c_K^2 W0^2 [ -(3 xi/4)/Vol^3 + c/Vol^{10/3} ] (P engine; uplifted to zero at its minimum),
 with D2418's values K0 = 1.67e5, s* = 19.65/6, h = 0.1, ramp k e-folds; V_inf = 3 (H_inf/M_P)^2 with H_inf = 4.96e12 GeV; sigma = racetrack strength scale (dial).
A (curvatures, analytic): racetrack mass m_rt = M_P sqrt(V_inf s*^2 2 sigma K0/1.5); two-term mass m_2t = 0.348 m3/2/sqrt(Vol) (ladder); joint mass m^2 = m_rt^2 + m_2t^2.
B (EFT): m_rt < M_KK(a) = 1.43e15 and (b) 4.89e15 -> sigma window.
C (engine, D2418 code unchanged except K = sigma K0): k = 10 hand-over at sigma = 1e-2 and 1e-3 (h = 0.1), leftover energy L(sigma); r_eff = L x [8e3, 1.6e5] (R3-1 factor).
D (minimum offset): if the two minima are misaligned by delta = ln(s_2t/s*) (dictionary mismatch), the joint minimum sits a field distance
 dphi = sqrt(3/2) |delta| m_2t^2/(m_rt^2 + m_2t^2) from the racetrack minimum where the hand-over leaves the field; r_offset = dphi^2/6. Scan delta in [-3, 3], m3/2 in [5e12, 1.43e15].
E (requirement, D2601 Z = 1 table, log-interpolated in m3/2): r_eff + r_offset <= r_max(m3/2), at every m3/2 in the window, with sigma inside B.
Also: if m_rt >> m_2t the volume is set by the racetrack minimum, so the dictionary condition lambda s* = Vol^{2/3} = 497 (Vol = 1.11e4) becomes the alignment requirement — reported with the delta tolerance it allows.
Verdict: DERIVED-PASS (a sigma window satisfying B, C, E for all delta in [-3, 3]) / DERIVED-CONDITIONAL (passes only for |delta| below a stated value) / DERIVED-FAIL (no sigma satisfies B and C).
