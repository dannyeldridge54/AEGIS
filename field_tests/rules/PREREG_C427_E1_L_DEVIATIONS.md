# Deviations for PREREG_C427_E1_L (written before the rerun)
D1 (2 Dec 2026 21:12): the first test run of L4 used 4 pi^s sqrt(y)/Gamma(s) for the Chowla-Selberg tail; the board's u1 (and the standard
formula) has 8. A coding error, not a method change: fixed to 8. The first run showed rel. errors 6e-3 to 3e-2 (from the wrong factor);
the zeros part was unaffected. L1 in that test used placeholder layer counts; the engine run takes them from stage 0.2.
