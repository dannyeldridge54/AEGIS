# PREREG C375 — flux vacua on the host with worldsheet-instanton corrections, below the large-complex-structure limit (locked 2026-12-01 ~20:05 CT)
Follows C351 (LCS only: MISS). Prepotential = C351's + F_inst = -(1/(2 pi i)^3) sum_q n_q Li3(exp(2 pi i q.z)), n_q = Gopakumar-Vafa invariants of the mirror
(CYTools compute_gvs, same triangulation and divisor basis as the intersection numbers; degrees as far as compute in 30 min allows; teeth: the quintic's 2875, 609250).
Polylogs by series (|exp(2 pi i q.z)| < 1 checked). Allowed region: the stretched Kahler cone H.Im z >= c with c = 0.5 (was 1); a vacuum is trusted only if the largest
single instanton term is < 10% of the classical F_a it corrects (control of the expansion). Everything else as C351: sparse fluxes, tadpole 1..88, W0 and g_s windows of the
board (C351_windows.json), batched Newton, 20 min of both cores, live progress file.
Outcome: PASS = a trusted vacuum in both windows; PARTIAL = trusted vacua, none in both; MISS = none trusted. A MISS here means the wall is not the LCS approximation alone.
