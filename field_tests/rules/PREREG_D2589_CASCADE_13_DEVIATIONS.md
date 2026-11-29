# DEVIATIONS D2589
D1 (before any output): script crashed at start — the layered-engine functions (pulls, ev, unmet) live in the four-engine module's nested namespace E['ns'], not E. Fixed the lookup only; no rule, grid or tolerance changed.
