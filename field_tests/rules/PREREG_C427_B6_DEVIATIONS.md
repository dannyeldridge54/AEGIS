# Deviations for PREREG_C427_B6 (and the M_s used in B4, B7) - written before the rerun
D1 (2 Dec 2026 22:40 CST): the lock said M_s = M_P/sqrt(Vol) and called it "the board's convention". That was wrong: the board's
convention (scales.MS) is M_s = g_s^(1/4) M_P / sqrt(4 pi Vol) (standard), 2.85e15 GeV at the solved vacuum instead of 1.75e16.
The first B6 run (PASS, d23 = 0.87) used the wrong scale. Correction: every C427 stage uses scales.MS. The pass test is unchanged.
B4 (M_R = M_s e^(-2 pi tau_s)) and B7 (M_X = M_s) are rerun with the same correction.
