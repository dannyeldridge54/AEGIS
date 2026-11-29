# PREREG D2504 — DEVIATIONS (after a crash at start-up, before any rerun)
D1. The first run crashed before integrating: math.cosh((y_w - y)/w) overflowed at the start point (y ~ 60, argument ~ -1200) in dW. Nothing was computed.
Fix (code only): dW(y) = 0 when |(y_w - y)/w| > 300 (cosh^-2 < 1e-260 there). Model, rule and verdict mapping unchanged.
