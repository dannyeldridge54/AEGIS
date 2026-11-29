# DEVIATIONS — PREREG D2422 (written 29 Nov 2026 before the rerun)
D1. The first run crashed in N7's postulate step (NameError: SSTAR not defined there; the same line also mixed a literal "1%" with %-formatting).
It crashed before any result was printed or saved; no number was seen. Fix, text only: SSTAR read from _ft() in postulates(), message built with an
f-string. Physics, scan grid, checks and verdict unchanged.
