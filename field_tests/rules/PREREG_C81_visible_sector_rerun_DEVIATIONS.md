# Deviations from PREREG C81 (sha 40caecaf…)
1. R2 (467f U(5)): run with the C61c lattice range (-1,0,1), first <= 11 even generators, as in C61c/d, not |c| <= 2 (5^11 points is out of budget). Result is a search-limited closure, stated as such.
2. R3: 467f is not in the C66 stage-1 list (it failed the toric screen); it is added to the stage-3 run as pair 467f6f7cb2fc:x0 (O7 = D0, C53).
3. (C86, 30 Nov 2026) Population widened from the 77 C66 pairs to the 187 (fold, O7) pairs of the C84 triangle screen over cy_index_v2 (h11 <= 45); same stage-3/4 gates, same locked index and control.
4. (C86) Stage 4's B-C check is "the Sp(1)_L and Sp(1)_R divisors meet", as locked. A Higgs bidoublet (1,2,2) needs zero modes on B∩C: with F = 0 on Sp stacks the count is h0(K^1/2) on that curve, which is 0 on a P1 (or a union of P1s).
   Added as a NEW gate (H1: B∩C has a component of genus >= 1), reported separately; it does not change the locked verdicts.
5. (C87) Flux search upgraded from brute force |c| <= 2 to an exact Smith-normal-form solve of the linear gates (unbounded c), with the quadratic gate on an LLL-reduced kernel (|k| <= kbox). Regression: reproduces C72's old-coefficient pass on 084c x2 (and more), and none under the corrected index.
