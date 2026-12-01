# C318 result: MISS on retiring knob_zGM. Two derived corrections adopted.

**Teeth: all pass.**
- Rails off: the board is identical (score 12).
- The C186 control passes.
- The sfermion width matches 1511.05447 eq. 3.45.
- Controls: 44 PASS. T16 added.

**Corrections, both derived, no fit:**
1. **The quiver has 3 Higgs pairs** (C122 dP3 18-field phase), and the engine had nH = 1. With nH = 3:
   - the volume field decays 3× faster into the visible sector;
   - axion dark radiation at the record drops from 0.0347 to 0.0116;
   - the lowest Z the data allow falls from 4.08 to 2.35.
2. **The squark/slepton channel is open but tiny.** c = m_soft/m_Φ = Vol^(1/2 − p) = 0.082, which gives c₀ = 0.050 against 2Z²nH ≈ 247.

**The test,** Z set to the values 1511.05447 treats as natural:
- **Z = 1:** dark radiation 0.47. Matter asymmetry, extra radiation and moduli dark radiation all go OUT.
- **Z = 2:** dark radiation 0.12. Matter asymmetry goes OUT; extra radiation and moduli dark radiation go EDGE.
- **Z = 2.5–3:** only the matter asymmetry goes EDGE (the Affleck–Dine yield follows T_d).
- **So:** Z must be at least about 3. That is natural-sized, but not the O(1) of the simplest sequestered case. knob_zGM stays, with its window corrected.

**Adopted on the lead (record and PINCH_STATE, backups *_pre_C318):** nH_quiver = 1 and sfermion_channel = 1. These are derived physics, not fits.

**Side effect:** N_eff moves, so the cached CMB light is stale until the fast CMB job reruns on the new input. The job does this automatically.
