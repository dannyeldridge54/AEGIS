# RESULT C388 — the vortex circle of the lead host (2 Dec 2026). Lock: PREREG_C388_VORTEX_CIRCLE.md.
30 orbifold sectors fall into 8 orbits under the units mod 30 {1,7,11,13,17,19,23,29} (one per divisor of 30: gcd 1, 2, 3, 5, 6, 10, 15, 30).
| Test | Result |
|---|---|
| T1 grouping (equal state counts in every sector of an orbit) | PASS (all 8 orbits) |
| T2 charge conjugation (charges same or swapped within an orbit) | FAIL: the unit orbit {1,7,...,29} mixes charge types; the other 7 orbits pass |
| T3 axis (twisted h21 states only in non-unit sectors) | PASS: sectors 10, 15, 20 (gcd 10, 15) - the '3-6-9-type' axis |
Reading: the circle structure is real (counts and the non-unit axis), but the multiplication loops do not preserve Hodge type in the unit orbit, so 'periods once per
orbit' is NOT a general shortcut. For the twisted moduli the orbits {10,20} and {15} pass T2 ('same'): 3 sectors -> 2 representatives there.
Rodin's mod-9 wheel: comparison only, nothing scored.
