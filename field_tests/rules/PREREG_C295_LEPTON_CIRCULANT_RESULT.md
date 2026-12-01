# C295 result: the lepton circulant rail (run 2026-12-01 after lock; one wiring deviation, D1)

**PASS.**

| Case | Score | Φ | U42:lepton_masses |
|---|---|---|---|
| Control (rail off, knobs at the record) | 12 | 34.948 | IN |
| Rail on, knob_eps_lepton and knob_q_lepton off, after the refit | 12 | 34.948 | IN |

- The not-IN set is unchanged: the O3 count, the LVS barrier and scalar_axion.
- Φ does not move because the lepton pair sits inside its bound window either way: the predicted pulls are +0.19σ and +0.07σ.

**Adopted on the lead:**
- the state of record has lepton_circulant = 1;
- knob_eps_lepton and knob_q_lepton are frozen at None (PINCH_STATE);
- backups are PINCH_STATE_pre_C295.json and C191_fitall_quiver_onehost_lbu_pre_C295.json.

**Ledger:** two fitted knobs become two postulated constants, a = √2 and δ = 2/9, labelled "postulated: Koide–Brannen Z3 circulant".
- This is not a derivation. The relation is post-data (Koide 1981, Brannen 2006).
- What it buys is structure: the charged-lepton masses come from one scale and the Z3 shape at ρ.
- **Still open:** why a = √2 and δ = 2/9. D1823 says δ needs a continuous source.
