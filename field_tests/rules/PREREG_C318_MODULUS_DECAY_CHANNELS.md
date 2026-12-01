# PREREG C318: the volume field's decay, done fully (layer L2; Danny 13:46)
Locked 2026-12-01, before any change to the engine.

**Corrections, each a toggle (rail), each off = the current engine:**
- **(1) nH_from_quiver.** The number of Higgs pairs the volume field decays into comes from the visible quiver. The C122 dP3 18-field phase has higgs = 3, so nH = 3 replaces the hard-wired nH = 1 in moduli_dr.calc.
- **(2) sfermion_channel.** Decays into squarks and sleptons, from arXiv:1511.05447 eq. 3.45:
  - Γ = c₀ Γ₀, with c₀ = 90 · (49/4) c⁴ √(1 − 4c²);
  - c = m_soft/m_Φ, with m_soft = m3/2 · Vol^(−p) and m_Φ = m3/2/√Vol, both from the engine;
  - the channel is open only when c < 1/2.

**Test.**
- With (1) and (2) on, set the Giudice–Masiero coupling Z to the values 1511.05447 treats as natural, Z = 1 and Z = 2, with every other dial at the record.
- **Pass (retire knob_zGM):** at Z = 1 or Z = 2, every light keeps its record state.
- **Otherwise:** report the new lower bound on Z (z_needed with nH = 3) and keep the knob, now with a corrected window.

**Teeth.**
- With both toggles off, the board must be identical to the record.
- moduli_dr.control() must still pass.
- c₀ at c = 0.23 must equal 90 × 12.25 × 0.23⁴ × √(1 − 0.2116).
