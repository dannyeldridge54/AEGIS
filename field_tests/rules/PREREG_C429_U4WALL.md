# PREREG C429 U4WALL - board fix: a failed inflation solve only fails the inflation lights (written 3 Dec 2026 17:27Z, before the change; Danny 11:24 "fix it")
Found: live_board._u4_safe marks EVERY U4 light OUT (u4_wall) when the SERAPIS solver throws (Vol below ~1.6e4). Checked before the fix by spinning u4 at
7 tilt constants C (5e-7 .. 4.5e-6): only n_s, r, running (+ pull_running_ACT) depend on C; D/H, Y_p, alpha_s, alpha drift, dN_eff, delta_CP, m_bb,
sum m_nu, theta12 do not. So the wall over-counted 8-10 lights per failure.
FIX: on a SERAPIS exception, the C-independent U4 outputs are taken from u4 at the adopted C (1.25e-6) and the inflation outputs are failed:
light_n_s, light_r, light_running OUT, n_s/r/running = nan, u4_wall = 1 (kept as the report flag). Also: an unphysical n_s (outside 0.5-1.5) returned without
an exception is treated the same way (u4_wall = 1; inflation lights OUT, r included).
Control after the fix: (a) Vol 5e4 / 7.5e4 lights unchanged; (b) Vol 1.17e4 has exactly the inflation lights OUT and the other U4 lights equal to Vol 5e4's.
Effect expected: no change in the good volume band; vacua below Vol ~1.6e4 lose the spurious 8 OUT. No master value changes.
