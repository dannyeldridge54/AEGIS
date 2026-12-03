# PREREG C429 COND - the labelled conditional build (written 3 Dec 2026 19:00Z, before the run; Danny 12:07 "all at once": derived record + conditional version together)
The derived record stays the 15-OUT point (TARGET3 moves + DHIGGS + baryo_mech lepto). This run builds a CONDITIONAL version on top of it: per-observable KNOBs
(every knob_* field.py reads) are steered to clear as many of the 15 as possible with the FEWEST knobs; every knob in the result is labelled CHOICE (not derived).
Method: each knob on a wide grid (+-0.01..100, both signs); greedy ascent adding the knob value that clears the most remaining lights with no new OUT; pairs of knobs
inside one unit tried when no single knob clears a light. Report: OUT after knobs, the knob list with values, and the lights no knob reaches.
The conditional version is never reported as derived and never replaces the record; adopting it is Danny's call.
