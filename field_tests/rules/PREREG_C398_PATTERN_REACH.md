# PREREG C398 — pattern-first reach for the vacuum (Danny 13:04: don't scan everything, we know where the pattern is). Locked 2 Dec 2026.

Gate 0 (computed before this lock, exploratory, with teeth):
- host_scan2 (generator-labelled characters, O7 reach first, checkpointed): reproduces C393/C396 on a723 P1-P4 in 0.5 s (was ~6 min).
- weight_screen: W0 != 0 at a symmetric point iff the Omega-partner degrees sum_i <u q_i> give an index-2 forbidden subgroup (weights only).
  Teeth: a723 (full-ring result), quintic, sextic (Q(sqrt-3)), octic (Q(i)), dectic - 5/5 PASS.
- Catalogue c90_index: 1704 hosts in 1.0 s -> 79 induced -> 77 with an O7-compatible invertible point (C398_reach_hosts.json).
- The lead a723 and the mirror adf9 are NOT induced (adf9 P1: forbidden set of Z_120 units not a subgroup, and no induced base orbit).

Locked next reach gates (in this order, cheapest first; each survivor list reported as is):
R3 geometry: h11 >= 2 (LVS needs >= 2 Kähler moduli) and a toric divisor that is del Pezzo (LVS small cycle) - from the toric data.
R4 O7 room: D3 tadpole room (fold ring, build_rings) and exact h21_- (Jacobian parity + twisted count) per (host, flip).
R5 budget: N_min of the direct W0 != 0 flux (exact lattice at the symmetric point, checkpointed) and the coupling window g_s >= N_min / room_left
   on the reach engine (with control g_s <= 0.5 and the board's KL gate m_3/2 >= H_inf).
PRESS: only R5 survivors get the full vacuum solve and the board rewire. A host change replaces the lead host; that is reported, not assumed.
