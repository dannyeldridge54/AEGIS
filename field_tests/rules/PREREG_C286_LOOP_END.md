# PREREG C286: end-of-inflation offset in the loop blow-up branch (locked 2026-12-01 09:12 CT, before code or scoring)

## Finding (c_loopinfl, 09:10)
The C266 formulas count e-folds from φ = 0:
- N = (9/16) φ^{8/3}/C;
- n_s = 1 − 5/(4N);
- r = (9/8) φ*²/N².

Inflation ends where |η| = 1, at φ_e^{8/3} = (10/9) C. That point is ΔN_end = (9/16)(10/9) = 0.625 e-folds from φ = 0, exactly. The numeric check gives 0.6247.

nstar.Nstar returns N*, the number of e-folds between horizon exit and the end of inflation. The formula needs N_0 = N* + 0.625.

## Change
In field.py's loopblowup branch, n_s = 1 − 5/(4 (N* + 0.625)) and r = (9/8) (0.06 (N* + 0.625)^{7/22})²/(N* + 0.625)². The N* matching loop is unchanged; it uses the corrected r(N).

## Predictions (quiver_onehost_lbu)
- n_s rises by about 5/(4N²) · 0.625 ≈ 2.8e-4 at N* ≈ 52.
- U4 n_s stays IN.
- r changes by less than 3%.
- No light flips.

## Check
c_loopinfl already verifies the 0.625 offset numerically (dN_end), which agrees within 1e-3. After the change, infl_ns − (1 − 5/(4 (infl_Nstar + 0.625))) = 0 exactly.
