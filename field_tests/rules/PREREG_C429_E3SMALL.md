# PREREG C429 E3SMALL - the LVS small-cycle effect is an E3 instanton in the engine, so U22 (hidden gaugino condensate) does not apply (written 3 Dec 2026 19:24Z)
Found while working the 15 derived OUT: U22 assumes "hidden condensate = LVS small-cycle effect" (C61) and scores Lambda = M_P (W0/Vol^2)^(1/3) against M_s.
But every LVS formula in the engine uses a = 2 pi for the small cycle (field.py line ~136: a_ = 2*math.pi; e2_vacuum.lvs_vol; ufe_derive._vol_lvs / tau_s):
a = 2 pi is the Euclidean D3 (E3) instanton on a rigid divisor (gaugino condensation of SU(N) would give a = 2 pi / N, N >= 2). With an E3 there is no hidden gauge
group and no condensate, so U22's lights test a sector the lead does not contain. B8b (ESTIMATE) already showed a separate hidden SU(N) would need its own cycle.
CHANGE: U22's two lights join the lead's not-applicable list, with this reason. If a hidden gauge sector is added later (own rigid cycle, B8b), U22 comes back.
CONTROL: no other light changes. Check now: the small cycle is a del Pezzo (rigid) divisor - the dP points of a723:x2 are the quiver points; record which divisor.
