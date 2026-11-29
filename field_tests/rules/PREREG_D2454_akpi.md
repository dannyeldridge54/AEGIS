# PREREG D2454 — the switch-on strength of the hidden groups the Z6' landscape actually allows, locked 29 Nov 2026 ~10:40Z before running
**Input (D2453, literature).** In SM-like Z6' (= Z6-II) orientifolds the hidden sector has at most three extra branes: SO/Sp(2N) with N <= 3 (arXiv:0806.3039;
the tadpole is the limit). The largest, SO(6) or Sp(6), has dual Coxeter number 4. With D2428's a kappa = 4 pi m / h, h = 4: m = 1 gives a kappa = pi,
m = 1/2 (the SO/Sp kappa = 2 normalisation, if it halves the S-coefficient) gives pi/2.
**Runs.** Same code as D2424 / D2437 / D2443 / D2448, loaded unchanged (tools/bridge/akpi_check.py), a kappa = pi and pi/2.
**Verdicts (fixed, the original rules).** Hand-over PASS (size within 1% of s*, leftover < 1, backreaction at 50 and 60 e-folds < 1e-2) and n_s/r SAFE (|n_s shift|
< 0.0015, |r shift| < 10% vs control at N* = 50 and 55). Expectation (disclosed): pi lies between the passing 3 and 4, so it should pass both; pi/2 lies between
1.0 (D2424 PASS, D2437 SHIFTED) and 2 (PASS + SAFE), so it may fail the n_s rule.
**One run.**
