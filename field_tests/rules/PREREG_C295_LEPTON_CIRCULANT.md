# PREREG C295: the lepton circulant rail, R1a (locked 2026-12-01, before running)

## Postulate (from C292)
- The three charged-lepton families carry the Z3 charges 0, 1 and 2 at ρ.
- The Yukawa is a Z3 circulant, and √m is its squared root form. This gives √m_k = μ(1 + a·cos(δ + 2πk/3)).
- The constants are a = √2 and δ = 2/9 rad, the Koide–Brannen values.
- This is post-data: it is known to fit the pole masses. It replaces two fitted knobs (knob_eps_lepton, knob_q_lepton) with two postulated constants and adds no new evidence.

## Rail
- Master dial `lepton_circulant` (0 = off, the default; 1 = on).
- When on, U42 (knob mode) predicts e/τ and μ/τ from the formula instead of the knobs. The anchors and weights are the fermion wheel's own (M_Z, log-σ 0.15).
- The ~1–3 % gap between pole and M_Z running for leptons is inside that weight and is not corrected.

## Test, on the lead (quiver_onehost_lbu) at the state of record
1. Rail on; knob_eps_lepton and knob_q_lepton off (None, frozen).
2. **PASS** needs all of the following:
   - U42:lepton_masses stays IN;
   - the score is unchanged;
   - Φ rises by no more than 2 (two pulls replaced) after a sieve.fit refit of the remaining dials.
3. **If PASS:** the two knobs retire into the postulate column of the ledger (labelled "postulated: Koide–Brannen circulant", not "derived"). The rail stays on for the lead.
4. **Control:** with the rail off and the knobs at the record, the score and Φ reproduce exactly.

## Prediction (written before running)
PASS. The formula gives e/τ = 2.876e-4 and μ/τ = 0.05946 against the M_Z anchors 2.795e-4 and 0.05887: pulls of +0.19σ and +0.07σ.
