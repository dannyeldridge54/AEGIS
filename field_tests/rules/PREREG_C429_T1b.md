# PREREG C429 T1b - tadpole vs n_s with one D7 wall (written 3 Dec 2026 16:20Z, before the run)
Reason: field.py sets walls = 2 when a mirror dark quiver is assumed (C146: the dark wall copies the visible quiver's D7 charge, 24 each),
so room_left = 136 - 2 x 24 = 88. D1b found the mirror dark sector cannot fix its own lights for any r, and B3b fixed the visible D7
spectrum from tadpoles alone. T1b asks the same question as T1 with walls = 1 (visible quiver only; the dark sector not a full D7 copy):
room_left = 136 - 24 = 112, and with the 7 O3 planes (A5c) 113.75. PASS if some window vacuum has N <= room_left AND |pull(n_s)| <= 2;
report how many, the best (board IN, n_s pull), and whether the current v2 vacuum (N 125) fits. FAIL otherwise. Measurement only: no
master value or vacuum choice changes; switching the lead to walls = 1 would be a model change for Danny to decide.
