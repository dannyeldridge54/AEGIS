# C430 GAUGEABS deviation (referee round 4, G1; written before the rerun)
D1: the code compared 1/g_s with the board alpha_G_inv (35.2 at the lead, its own running average), not the locked SM-only target (~44.7, 42.9). Fix: target = 42.9 (the smaller of the two locked values, generous to the model). Verdict expected unchanged (OUT).
