# PREREG D2468 — hidden/visible shape-slope ratios in the stored Z6' survivors (locked before running)
From D2467 (corrected reading, disclosed here): a constant S-part in the hidden coupling does NOT help; what term 12 needs is the ratio of the y-SLOPES,
R = |slope_hidden| / |slope_SU(3)| ~ 0.035-0.055 (before k c factors; at most a further factor 1/8 from k c). Slope of a stack = shape part of its volume,
-(2/3)(V - U) per unit varrho (0708.2285 eq. 2.9 inequality, b = 0), from the bulk (P, Q, U, V) = first 4 entries.
Data: tools/seed/z6p_scan3a.json (2,000 stored survivors). Report: counts of stack-a cycles; for each survivor, R_min over hidden stacks with non-zero slope;
the smallest R_min in the sample; the number of survivors with a zero-slope stack a (SU(3) independent of the rolling shape).
Verdict: REACHABLE if some survivor has R_min <= 0.44 (= 0.055 x 8, the most k c can help); OUT OF REACH (sample) otherwise. Separately flag ZERO-SLOPE-SU(3)
models (they escape D2467's premise entirely).
Disclosed expectation: stack a is one of the 4 shape-free cycles (D2464); (1,1,0,0) has zero slope. Smallest nonzero hidden slope among the 20 bulk cycles is
2/3 (for (0,1,0,-1)), so with a = (0,0,1,-1) (slope 4/3) R_min >= 0.5 -> I expect OUT OF REACH unless a has a larger slope.
One run. Script tools/seed/z6p_slopes_d2468.py.
