# DEVIATIONS for PREREG_D2396 (written before the rerun, 28 Nov 2026)
**Run 1:** crashed before producing any number (the product for eta underflows to zero at large y, and its logarithm is undefined). No result was seen.
**D1 — numerical fix only:** evaluate L in its logarithmic form, L = -ln y + (pi/3) y - 4 sum_n ln|1 - q^n|, which is the same function without the underflow.
Nothing else changes: same grid, same strengths, same verdict rule.
