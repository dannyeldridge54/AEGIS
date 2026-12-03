# PREREG C429 VOLSTAB - the inflaton sector holds the volume during inflation (written 3 Dec 2026 20:12Z, before wiring; agent report 12:30)
Agent result: pure LVS is BLOCKED for SERAPIS (exact barrier H_b ~ 2.6-3.8e9 GeV, below u39's scaling 1.7e10; H_inf 5.8e12). The fix that applies: the inflaton sector
stabilises the volume during inflation through a Kahler coupling K ⊃ -beta (T + Tbar) |X|^2 with the stabiliser X carrying the inflation F-term (He-Kachru-Westphal
1003.4265; Antusch-Dutta-Halter 1112.4488): the volume gets m_V,inf^2 ~ 3 beta H^2 (O(10) H^2 for beta ~ 3), so the inflation energy no longer destabilises it.
Conditions: beta = O(1) with m_V,inf > H (3 beta > 1); no overshoot |ln(Vol_inf/Vol)| <= 0.8; SERAPIS written as an F-term sector with a stabiliser X.
NEW RAIL infl_vol_coupling = 1 with DIAL beta_vol (default 1, natural O(1)): U39's lvs_barrier light reads IN when 3 beta_vol > 1 (the volume is held), and keeps
reporting H_barrier and q. Off = unchanged (control). Tier: NATURAL-O(1) (beta not computed; the F-term form of SERAPIS and the overshoot are open).
Also recorded (no light change): u39's barrier formula is 5-7x more lenient than the exact uplifted LVS barrier.
