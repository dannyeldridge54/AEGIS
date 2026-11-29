# PREREG cm_mersenne_range (29 Nov 2026, Danny 10:28: scale the layering; CubeMind runs a range above the cloud run)
Locked before queueing. The folded engine of D2581 with the wheel scaled to 13 and rings beyond it (Danny 10:29): trial-factor candidates q = 2kp + 1 from the k-classes mod
60060 (= 4 x 3 x 5 x 7 x 11 x 13) with q = +-1 (mod 8) and q coprime to 3..13, then ring checks q mod r != 0 for each prime r = 17..61 before the power test (ring-fold Lucas-Lehmer as before; rho string per prime found) on prime exponents 100,000 <= p <= 140,000,
using gmpy2 if importable (reported), all CPU cores but one, below-normal priority (the research runner's default). Checkpoint file progress.json after every exponent.
Known Mersenne exponents in this range (OEIS A000043, from memory): 110503, 132049.
Pass rules: found == [110503, 132049] exactly (if the range is fully tested); every rho string verifies (m^2 + mn + n^2 = M); used_gmpy2 reported. If the time limit stops it, the job is VOID
and progress.json shows how far it got.
