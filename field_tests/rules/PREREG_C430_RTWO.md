# PREREG C430 RTWO - one loop ratio, two observables (written 3 Dec 2026 13:50 before the precise solve)
With the corrected hypercharge running (REFFIX R1), solve loop_R from sin2w_MZ = 0.23122 (RAILS tier, all else fixed). Then PREDICT alpha_EM^-1(M_Z) at that R.
PASS if |pred - 127.951| <= 2*sigma_eff where sigma_eff = 1.0 (theory: one-loop running, thresholds ignored); EDGE <= 3; else FAIL.
Also report whether R_solved lies in agent R2's band (4.3e-4 - 0.071) or only in the band widened by the CCQ (-pi^2) factor (to ~0.7).
