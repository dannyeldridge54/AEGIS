# C323 result: PASS. Adopted as a post-hoc postulate.

**Rule.** One coupling κ = 0.088 with a quartic operator for the up sector and a quintic for the down sector:
- ε_up = 3.68e-3;
- ε_down = 2.11e-2, inside the down window (1.62–2.17e-2).

At these values the board is unchanged: score 12, with 130 lights IN and 3 EDGE.

**Sensitivity.** At κ = 0.03 both sectors fail together. Up masses, down masses and both knob windows go OUT, and the CKM light goes EDGE. One coupling really drives both sectors.

**Wiring.**
- The master rail `flavour_vev` is on for the lead. With it on, field.strings computes knob_eps_up and knob_eps_down from knob_kappa (flatdir.py).
- T17 is added. Tests 16/16 and controls 44 all pass.
- Backups: *_pre_C323.

**Knob count.** Two fitted epsilons become one coupling, so the count drops from 27 to 26. The operator orders (4, 5) were chosen after the down window was seen, so this stays labelled post-hoc until a further sector or new data confirms it.

**Still open in R1:** deriving κ itself (a disk amplitude on the dP3 quiver), plus the q powers, the CKM corrections and the neutrino sector.
