# PREREG C289: knob census, retiring every knob the derived physics does not need (locked 2026-12-01 10:02 CT, before running)

## Rule
1. For each candidate and each knob in its state of record (C191), set that knob to off (0.0, the unit default, i.e. the derived path) with everything else held. Record the score and Φ.
2. A knob is a **retire candidate** when, set to off on its own, the score is unchanged and Φ rises by no more than 1. Φ is the sieve objective: pulls² plus softplus bound penalties plus discrete residuals.
3. **Joint test:** set all retire candidates to off together, then refit the rest with sieve.fit (C281 rules).
   - If the joint score is unchanged and Φ_joint ≤ Φ_record + 1, every candidate retires.
   - Otherwise, drop candidates one by one, starting with the largest single-knob ΔΦ, until it holds.
4. **Retired knobs** are frozen at off in PINCH_STATE frozen (the existing frozen-knob mechanism, C272). The ledger counts them as derived (no longer fitted).
5. This is a simplification, not a physics claim. A retired knob means the derived formula already does the knob's job at the fit.

## Predictions (written before running)
- **P1.** At least the Fisher-dead knobs (zero Jacobian columns at the fit: 22–27 per candidate, sieve.fit 09:3x) retire on every candidate.
- **P2.** Knobs that stand in for underived numbers do not retire: Ω_Λ (knob_OmegaL), ⁷Li (knob_Li7), the flavour ε/q, τ_Y, and the dark-energy w0/wa.
- **P3.** No candidate's score changes.

## Census record
The census is recorded with its numbers in PREREG_C289_KNOB_CENSUS_RESULT.md. C281's "any freeze also needs the census and a deviation entry" is satisfied by that file.
