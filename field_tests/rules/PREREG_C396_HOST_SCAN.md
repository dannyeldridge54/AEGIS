# PREREG C396 — symmetric-point scan on the other hosts (close-out item 0.1: weak coupling inside the room). Locked 2 Dec 2026 before reading results.

Code r2engine/lab/host_scan.py (teeth: reproduces C393 on a723:x2 - P1 only O7-compatible, forbidden {1,7,9,17}, induced orbits 8 + 2; PASS before lock).
Hosts: adf9c88ce30c:x1 = P(5,20,3,4,8)[40] (room 264, room_left 240) and 042dbd0e33ec:x3 = P(11,4,3,24,6)[48].
For every invertible point: O7 compatibility (W even in the flipped variable), Omega-orbit CM test (W0 != 0 directly possible), induced W0 = 0 base orbits.
H1: an O7-compatible point with an induced Omega orbit exists -> exact W0 != 0 ISD flux there (then: lattice + tadpole minimum, next lock).
H2: otherwise, O7-compatible points with induced base orbits -> combined-vacuum route as in C394 (mass/absorption check next lock).
H3: neither -> the host has no symmetric-point route; reported.
Budget reading: with the C394 scaling N ~ N_min / g_s, a host with room_left 240 allows g_s >= N_min / 240.
