# PREREG C235 — typed-in data literals read from the registry (audit by a helper agent, 2026-12-01)

Locked 2026-12-01, before re-scoring.

The light rules below carry measured values typed in as literals. They now read data_registry.json, the engine's data of record (E18 refresh rule). No rule shape changes; only the number's source.

| unit | literal | registry key |
|---|---|---|
| U13w / U13w0 wino | 700.0 GeV | wino_lower (670, ATLAS 2026-03; U54 already uses it) |
| U40 ν_PSvev | Σm_ν < 0.12 eV | sum_mnu_95 (0.0642) or sum_mnu_95_w0wa, chosen by the same w0 rule U40 already uses for ν_inverse |
| U40 | m_t 172.6 | m_t |
| U40 | 0.0086 eV (√Δm²21) | √dm21 |
| U56 | 1.2933 MeV | m_n_minus_m_p |
| U56, U20 | 938.272 MeV | m_p_GeV × 1e3 |
| U36 | 1/137.036 | 1/alpha_inv |
| U20 | α_s 0.1180 (reference) | alpha_s |

Not changed here (logged for the next session):
- U6's stale hold table (needs a per-volume recomputation).
- U11's table.
- U35's α_L at M_s (~1%).
- The 2.3e10 Higgs-stability bound (it should be derived from the registry m_t, m_h, α_s via U13's own formula).
- U28/U32's 2e6 vs 1.9e6 leptoquark reach.
- The U18 DESI ellipses (should read the U62 registry keys).

Every light that flips is reported as caused by the data source, not by new physics.
