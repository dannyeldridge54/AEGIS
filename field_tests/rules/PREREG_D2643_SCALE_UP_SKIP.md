# PREREG D2643 — scale up with the patterns and skip the work in between (Danny 20:41)
## A. Mersenne exponents (pattern: exponential growth PW-exp, ratio per index)
Train ONLY on the first 20 exponents (found by our own engine, D2629/cm_vortex_lens): 2 ... 4423. Fit ln p_n = a + b n (OLS, Theil-Sen, finite-difference: the three compass vectors).
Predict p_21 ... p_52 with no testing in between.
Truth: the 52 known exponents (GIMPS list up to 136279841).
Theory vector: Lenstra-Pomerance-Wagstaff, ratio 2^(e^-gamma) = 1.4757 per index; the count of exponents <= x ~ (e^gamma/ln 2) ln x.
Report:
 - fraction of p_21..p_52 within a factor of 2 / 4 of the prediction;
 - predicted count up to 136279841 (fit, LPW) vs 52.
PASS: >= 50% within a factor of 4 AND the LPW count within 15% of 52.
## B. Riemann zeros (pattern: smooth law + oscillating remainder)
For n = 10^3, 10^4, 10^5, 10^6, 10^7: predict t_n by inverting the smooth law N(t) = (t/2pi) ln(t/2pi e) + 7/8 = n - 1/2 (no earlier zeros computed).
Truth: mpmath.zetazero(n).
Compass:
 - V1 the smooth prediction;
 - V2 mpmath;
 - V3 Gram's law: is t_n between the Gram points g_(n-2) and g_(n-1)?
Report the error in units of the local mean spacing 2pi/ln(t/2pi).
PASS: |error| < 1 mean spacing at every n.
Neither part is a proof of anything; this measures how far the patterns let us jump.
