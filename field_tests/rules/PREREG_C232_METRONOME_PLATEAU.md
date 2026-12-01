# PREREG C232 — the metronome can tell plateau wander from a real tick

Locked 2026-12-01.

## Finding
On quiver_onehost_bu the metronome kept reporting W0 'moved' every swing. Scanning W0 over 3–15 changes no light except U57 cores at W0 = 7. W0 sits on a flat valley: its window wanders, but nothing physical moves.

## Rule
After each swing, score the candidate (lungs.score) at the new centres.
- If a window moved but the set of lights (name → IN/EDGE/OUT) is identical to the set before the swing, the swing is 'plateau wander'.
- Plateau wander counts as settled; the windows that moved are reported as plateau dials.
- A swing that changes any light is a real tick, as before.
