# PREREG C429 STEER - a steered grab-and-press: pattern analysis after every batch, steering on every axis (written 3 Dec 2026 17:36Z, before any steered batch;
# Danny 11:32 "pattern analysis through the data every step of the way ... steer it on every set, up and down, sideways, every tilt")
Scoring is fixed (full board on the fixed board, PREREG_C429_U4WALL; rank = board OUT, then dark OUT, then -IN). Only WHERE the next spins go is adaptive,
by these rules fixed now:
STATE: every spun point (vacuum, dark content, r) with the JGP2 ties (xi_D from the reheating split, dD_p from g_s, shared D7 budget N + D7_c <= 112). Seeded with
the CURVE vacua; vacua deduplicated by physics (same N, W0 and g_s within 1 %).
EACH BATCH, in order (a pattern report is printed for every step):
 S1 vacuum axis: one vacuum-side spin per new vacuum. Tier = vacuum-side OUT <= best + 1. Vacua outside the tier get no dark scan (one sentinel point each at
    the current best dark setting).
 S2 up/down (r): for each tier vacuum and each live content, bisect in log r on both sides of its current best r (and extend past the grid end if the best sits
    at an end), until the step is below 0.05 dex.
 S3 sideways (content): live contents = those whose best dark OUT <= global best + 1; the neighbours of the best content (n_f +-0.5, the other n_c at the same n_f)
    are always tried; dropped contents keep one sentinel.
 S4 tilt (diagonal): from the best point, the joint moves (next tier vacuum up/down in g_s) x (r up/down one step), so the g_s-dark-mass tie is followed along its curve.
 S5 vacuum steering: if the tier vacua span a g_s range [a, b], one focused search round with seeds in [a - 0.004, b + 0.004], N <= 112 before solving and the volume
    aim 2e4-1.3e5; new vacua enter S1 next batch.
STOP: two batches without improving the best, or 8 batches, or 12 000 spins. A sentinel that beats the best of its own group is reported (rule broken, region reopened).
PRESS: the 8 best (at most 2 per vacuum) through C1s, H1b (dark over), C3b, A6 as JGP; PASS if the top passes 4/4 with board OUT < 26, EDGE if 4/4 at 26 or 3/4, else FAIL.
No master values change.
