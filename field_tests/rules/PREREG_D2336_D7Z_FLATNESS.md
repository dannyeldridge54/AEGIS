# PREREG D2336 — flatness of a seven-brane position-modulus F-term in the dilaton (28 Nov 2026)
Written and pushed before any computation. One run.
**Model (form read from Jockers-Louis hep-th/0409098 eq. 4.17/4.20, constants absorbed into z, h11=1, G=a=0):**
K = -ln(2y - |z|^2) - 3 ln(2t),  S = x + i y,  W = W0 + mu^2 z.  t = 10, mu = 1, |z|^2 = 1e-3 (z real), x = 0.
**Computed:** full Kahler metric over (S, z) by symbolic differentiation, inverse metric, D_I W.
 (a) |F_z|^2 = e^K K^{z zbar} |D_z W|^2 ; (b) V_F(S,z sector) = e^K K^{I Jbar} D_I W D_Jbar W-bar (T sector cancels -3|W|^2, no-scale).
Grid y = 1..60 (60 log-spaced points). Fit ln(quantity) = c - q ln y.
**PASS:** case W0 = 0: |q| <= 0.03 for (a). Reported, not pass/fail: q for (b) with W0 = 0; q for (a),(b) with W0 = 1; the y above which the mu term dominates.
**Not tested here:** the modular factor K^{SSbar}|d ln Lambda^4|^2 (one-loop), volume stabilisation, the size of mu.
