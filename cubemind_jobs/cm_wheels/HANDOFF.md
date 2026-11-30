# CubeMind handoff — Potter's Wheel engine (Wheel Engine v6), 29 Nov 2026
Origin: built in Danny's read-only cloud chat; installed and re-checked in the AEGIS session (D2628).
What it is: equations become tokens on wheels. Each wheel spins to a number; strings wire the wheels into one board; reverse spin finds equations from data, always against a shuffled random control.
Files:
 - wheel_engine.py (the engine)
 - improve_run.py (self-test; needs only numpy + sympy)
 - goalpost_board.json (all 22 UFE goalposts, 25 wheels with U10 split)
 - board3d.html (3-D view)
 - reference/*_results.json (the original chat's outputs)
Rules (from the builder; keep them):
 1. Token ids are APPEND-ONLY. Ids 0-93 are reserved (30 named kinds: LIGHT, TENSION, UNITS, NOISE, CONVERGE, FRAGILITY, SOURCE, LANG, ...; plus 64 spares). Never renumber.
 2. Learn only from records tagged VERIFIED:1 (wheels that reproduced a locked repo result).
 3. Merges (learned token pairs) are PRIORS, never evidence. A pattern counts only if it beats its random control (look_elsewhere_p < 0.05).
 4. A clean-looking constant is not evidence: the constant recogniser's own control gave p = 0.42.
 5. The four_engine `running` output is noisy at ~0.4%: never quote running finer than that, and do not build a stand-in for it.
 6. Raw runs are ground truth and are never deleted; corrections use supersede(), not delete.
Checked in AEGIS (D2628):
 - The U10 chain reproduces the six D2621 predictions to 4.4e-16.
 - n_s at chi 12 is 0.9680 (Vol 1.92e4) and 0.9727 (Vol 1.111e4), matching D2615.
Open:
 - wheel_memory.py (Wheel Memory, the recall/index/export layer) was NOT received; memory_run/upgrade_run cannot run until it arrives.
 - U10's wheel still uses the fixed 1.65; the derived replacement is D2626 (R^4 = s^4(1+R), Delta N = 2.858 y/(1+y)).
 - g_s: the board uses 0.23 (W0 8.2), aegis_engine uses 1.1547 (W0 3.7). Undecided (U8).
What CubeMind does now: run run.py (the self-test). File its JSON line under tools/wheels. Then use the board as an index: tag each goalpost run with its wheel id.
