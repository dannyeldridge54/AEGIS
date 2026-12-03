# PREREG C429 TARGET2 - deviations
D1 (3 Dec 18:16Z, before rerun): run 1 is void. (a) Its base used WH._lights directly (38 OUT, including lights spin_field marks not-applicable), while every
comparison used spin_field (26 OUT), so "cleared" lists counted non-applicable lights. Fix: lights always from spin_field; wire/_lights only for the numbers.
(b) Touch detection was unconditional, so it missed moves that only act when a rail is on (p touches dN_axion only with sfermion_channel = 1 - the motivating
example was not found). Fix: touches are also measured with each RAIL switched on (conditional touch); pairs = (rail, dial-grid value) for every dial that touches
a target unit under that rail, plus dial x dial pairs inside a unit. Scoring unchanged.
