# PREREG C322: one quartic coupling for both quark sectors (R1 build)
Locked 2026-12-01 14:12, before reading knob_eps_down, knob_q_down or their windows in this session.

**Module.** flatdir.py, teeth 2/2. ε = ⟨Φ⟩/M_s for a flat direction lifted by W = κ Φ⁴/M_s and pushed by the soft mass. The up-quark window (3.18–4.26e-3) maps to κ = 0.066–0.118, with the record at 0.088.

**Prediction.** If one κ, one operator order (n = 4) and one soft mass serve both sectors, then ε_down = ε_up.

**Test.** Set knob_eps_down to the rule's value at the up-sector record κ = 0.088, which gives ε_down = 3.68e-3. Every other dial stays at the record.
- **Pass:** every light keeps its record state. Then one coupling κ replaces two knobs (eps_up and eps_down).
- **Miss:** report the down sector's own κ window and whether the two windows overlap. If they overlap, a shared κ survives in principle with re-fitted q powers. If they don't, the two sectors need different operators.
