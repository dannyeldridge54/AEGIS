# PREREG C429 T1 - D3 tadpole vs SERAPIS n_s over every window vacuum (written 3 Dec 2026 16:00Z, before the stage runs)
Disclosure: before this lock I saw that the board's D3 budget (U82) is room_left = fold_room_whitney 136 - D7-wall budget 48 = 88, that
the v2 vacuum has N = 125 (> 88, so U82 is correctly OUT - my earlier note "it would sit at the edge" was wrong and is corrected), that
the N histogram of the 263 window vacua has only 3 with N <= 88 (N = 80, 80, 85), and that the N = 85 vacuum has SERAPIS n_s +11.4 sigma
and one N = 80 vacuum (Vol 4.4e3) is outside the SERAPIS solver range.
Method: every walker candidate (W0, g_s, N); tadpole-consistent iff N + 7/4 x 0 <= room_left (O3 shift reported separately: +1.75 with
the 7 O3 planes of A5c); SERAPIS n_s pull from the board's own solver at Vol = lvs_vol(W0, g_s). Count vacua that satisfy both
(tadpole and |pull(n_s)| <= 2). PASS if at least one; FAIL if none (then report the closest of each kind and the room or wall budget
that would be needed). This is a measurement over the existing search; it changes no vacuum choice.
