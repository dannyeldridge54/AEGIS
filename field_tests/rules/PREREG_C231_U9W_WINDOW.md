# PREREG C231 — U9w gravitino window from the field's own W0 and volume (rule fix)

Locked 2026-12-01.

## Finding
U9w tests 2.72e12 ≤ m32 ≤ 9.93e14 GeV. Those numbers are the D-note's window for the old fold point (Vol 1.92e4, g_s 1.15; D72_D75 line 29064):
- W0 ≥ 0.1 gives the lower edge.
- m32 ≤ M_KK gives the upper edge.
The window is volume-specific, but it has been applied unchanged to candidates at other volumes.

## Rule (same physics, the field's own numbers)
- IN if 0.1 ≤ W0 ≤ 100 and m32 ≤ M_KK.
- M_KK = M_s/Vol^{1/6}, with M_s = M_P/√Vol (the field's own string scale).

## Control
At Vol 1.92e4 and g_s 1.1547 the rule must reproduce the old edges within 2%: m32 2.72e12 at W0 0.1, and M_KK 9.93e14.
