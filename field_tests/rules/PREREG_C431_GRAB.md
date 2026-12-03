# PREREG C431 GRAB - grab every OUT light at once, press each free master dial both ways, steer by combining (written 3 Dec 2026 ~20:25Z, before any spin)
Danny 14:17 CT: "now that you have a full visual of everything ... do a grab and a press and steer it."
Base: LEAD_CAND quiver_onehost at the C429 vacuum (W0 3.789, g_s 0.1065, W0_from flux), DERIVED tier as wired (field.spin_field, all knobs off). W0/g_s are NOT moved (only real flux vacua may move them; C429 STEER owns that axis).
GRAB: the base OUT and EDGE sets, read once.
PRESS (round 1): every free master dial of the lead, moved one step each way, fixed now (ufe_grab.MOVES): numeric x3 and /3 (zero-valued dials: their two
  named nonzero settings), on/off flags flipped, categorical dials to each alternative, p to 0.5 and 1.0. One spin per move; record OUT/EDGE and which lights flip.
STEER (round 2+): start from the base; add the improving moves greedily in order of gain (accept a move only if (OUT, EDGE) improves lexicographically at the combined point);
  then press again around the new point with the same move set; stop at a null round (no move improves) or 4 rounds.
Score: (OUT count, EDGE count), lower is better. No light definition, threshold or data value changes.
Labels: every moved dial is a master choice (postulated or knob). A steered point is a LENS result - adoption is Danny's call; it is reported with which lights it
  gains AND breaks. A move that improves only by switching a knob ON is reported as a knob, never as derived.
