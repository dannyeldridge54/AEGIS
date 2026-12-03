# PREREG C429 CURVE - follow the g_s x dark-proton curve (written 3 Dec 2026 17:18Z, before any search or spin; Danny 11:15 "set that up")
Seen in JGP2 (5.6k points): the joint space collapses onto g_s (vacuum side: 23-25 OUT for g_s 0.105-0.113, 34-36 for g_s >= 0.124) and the dark proton
mass (dark OUT minimum 3 for m_pD/m_p 10-1000), tied through T2 (dark mass exponential in g_s). The dark content barely matters.
REACH: 6 focused vacuum-search rounds (e2_vacuum.targets_band seeds 4290-4295) with Im tau aimed at g_s 0.100-0.125, Nmax 112, the engine's canonical dedup
against every vacuum already found, run_search at order 24 -> the st_02 control filter (trunc, resid, window).
GRAB: every controlled vacuum with g_s in 0.100-0.125 and N <= 112 (new + existing), deduplicated in (W0, g_s).
PRESS per vacuum: one vacuum-side spin (dark at the master); dark side: two cheapest-D7 contents, SU(3) n_f 4 and SU(2) n_f 1 (D7 0), on 25 values of r
from 0.3 to 3000 (log spaced) with xi_D (T1) and dD_p (T2) tied to that vacuum. Full-board spin per point.
REPORT: (a) the g_s cliff: largest g_s with vacuum-side OUT <= 25 and smallest g_s with >= 30, so the step is pinned between two real vacua;
(b) the curve: for each vacuum, the r and m_pD/m_p of its best dark point; (c) the joint best and the top 8 pressed as JGP (C1s, H1b with dark over, C3b, A6),
same hard checks; PASS if the top passes 4/4 with board OUT < 26 (below the JGP floor), EDGE if 4/4 at 26 or 3/4, else FAIL.
No master values change.
