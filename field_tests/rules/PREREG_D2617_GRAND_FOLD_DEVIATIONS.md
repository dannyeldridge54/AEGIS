# DEVIATIONS D2617
D1 (after the first run, before the rerun): the compass came back SPLIT (8/11 agreement with D2554). Cause found: on a singular line P(wP, wQ) the counter counted only interior points (both coordinates
 non-zero) and dropped the line's vertices that lie on X (e.g. x2 = 0 in x1^2 x2 + x2^3). Fix: points = interior + [vertex P on X if every restricted monomial contains x_Q] + [vertex Q likewise].
 The 6 validation models still pass 6/6 with the fix. No goalpost or tolerance changed. Extra vector reported (not in the lock): h21 from the Jacobian-ring Poincare series (untwisted h21), which must equal
 h21 whenever the shape has no genus > 0 curve of singularities — computed after the fix: 138/138 such shapes agree; 70ddd85daa95 gives h21_poly = 13 (supports the new (16,13), not D2554's (19,16)).
