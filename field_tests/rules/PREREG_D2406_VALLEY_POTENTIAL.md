# PREREG D2406 — the potential along the valley of the per-volume function, computed — locked 29 Nov 2026 02:02Z, before any run

**Why.** D2402a withdrew "the valley potential equals our single-field one" (asserted, not computed). D2403: starts at y = 60 roll outward. This run computes the thing.
**Quantities (c = 0, x = 0.3; also x = 0.5 as a second line).** For 60 values of y, evenly spaced in ln y from 1.5 to 200:
 t0(y): the valley (d_t ln E + 1/2 = 0, bisection on [-9, 2]);
 W(y) = F'(y, t0(y)) — computed from the joint function with fourth-order differences (step 1e-2), NOT copied from anything;
 F_single(y) for comparison, same stencil, and the difference W - F_single.
**Derived (fixed now).** (a) the hump: the y where W is largest, and its height; (b) the valley's own field distance: dphi^2 = (1/2)(1 + t0'(u)^2 / 3) du^2, u = ln y; (c) slow-roll along the valley from the end (eps = 1) outward: the y where 50 and 60 e-folds remain (if inside the hump), and there n_s = 1 - 6 eps + 2 eta and r = 16 eps; (d) the same three numbers computed by the same code on F_single (control; must reproduce about 0.959 and 4.2e-4 at 50, or the code is wrong).
**Flag carried from D2405.** On the plateau the size is light and does not follow the valley; (c) assumes it does. So (c) is the BEST case for this container, not a prediction.
**Verdict words.** SURVIVES = 50 e-folds fit inside the hump and at N = 50 n_s is within 0.003 and r within 10% of the control. CHANGED = they fit but the numbers differ. NO ROOM = the hump lies inside the point where the control has 50 e-folds left, so 50 e-folds exist only by starting next to the hump's top.
**Disclosed before the run.** D2403 shows an outward slope at y = 60 in the valley; the control's 50-e-fold point is y = 53. So I expect the hump inside or near y = 53 and the verdict CHANGED or NO ROOM. No number of W has been computed.
**One run.** tools/bridge/valley_potential.py -> field_tests/results/d2406_valley_potential.json.
