# PREREG C246 — fewer probe points per breath (Danny 05:26: "Go for it")

Locked 2026-12-01.

## Change
protonbreath.breathe uses n = 9 grid points instead of 17 (setting wheel_config 'breath_points'). The bisection that resolves every light change is unchanged: down to 1% of the box (linear) or a 2% ratio (log). Transitions are still located to the same resolution. What can be lost is a light that flips and flips back inside one coarse interval.

## Acceptance test (before adopting)
Breathe every dial of all three live candidates at n = 17 and at n = 9, and compare:
- (a) the islands of best score and the centre_on_best flag per dial;
- (b) the set of (lens, from, to) transitions per direction;
- (c) the composer's fit-all not-IN lists.

Adopt n = 9 if (c) is identical on all three candidates, and (a)/(b) differ on ≤ 5% of dials with every difference listed. Otherwise keep 17 and log why.
