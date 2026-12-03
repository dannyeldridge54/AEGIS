# PREREG C427 C1s - SERAPIS inflaton at the solved volume (written 3 Dec 2026 03:56Z, before the run)
The lead's inflation branch is SERAPIS (wheel_config master 'inflation' = serapis); its tilt coefficient is C = chi/(4 (2 pi)^3 Vol)
(board U3). C1s evaluates the board's own solver (_u4_raw) at the solved Vol: n_s, r, running and their pulls.
PASS if |pull(n_s)| <= 2 and r below its bound and |pull(running)| <= 2; EDGE if |pull(n_s)| <= 3; else FAIL. Also report the Vol window
with |pull(n_s)| <= 2. Deviation note (same commit): C1 (blow-up inflation) is relabelled 'reference model (not the lead's inflaton)';
its numbers and verdict are unchanged.
