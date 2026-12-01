# C328 result: PASS. Adopted as a postulate; knob_mgD retired (26 → 25).

**Rule.** The dark photon's mass equals the dark plasma frequency at dark recombination, the moment the dark atoms bind:
- m_γD = ω_p,D = √(4π α_D n_e,D / m_e,D) = **1.6e-13 GeV (1.6e-4 eV)**;
- inputs: z = 3.5e9, n_e,D = ρ_DM(z)/m_H,D, α_D = 7.9e-3, m_e,D = 290 GeV, m_H,D = 5.46 TeV, all taken from the engine.

**Board.** Unchanged: score 12, 133 of 136 IN.

**D1 (fixed before adoption).** The first pass divided by ξ twice, because U72's dark_rec_T is already the visible temperature. That gave 1.8e-12 GeV, which also passes. The corrected value is the one adopted.

**Caution.** The window is wide (2.5e-15 to 0.1 GeV, 13 decades), so the pass is weak evidence. What the rule does is replace a fitted number with the binding-epoch plasma property: one less knob, labelled as a postulate.

**Wiring.**
- Rail `dark_photon_plasma` (field.dark_plasma_mass); the knob pass-through keeps the derived value.
- T19 added. Tests 18/18 and controls 45 pass.
- Backups: *_pre_C328.
