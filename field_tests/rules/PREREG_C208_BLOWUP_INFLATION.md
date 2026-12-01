# PREREG C208 — blow-up (Kähler-moduli) inflation on the mirror: COBE, n_s, r (G50)

Locked 2026-12-01, before any number is computed for the candidate.

## Model (Conlon & Quevedo, hep-th/0509012)
- Potential: V(τ) = (g_s/8π) M_P⁴ [ β W0²/Vol³ − 4 W0 a A τ e^{−aτ}/Vol² ], with β = 3ξ/(4 g_s^{3/2}) and ξ = χ_eff ζ(3)/(2(2π)³), χ_eff = 72 (host).
- Canonical field: φ = √(4λ/(3 Vol)) τ^{3/4} M_P, with λ = 0.4714/√(D³) for the inflaton dP (P² pair from C207: D³ = 9 each, so λ = 0.157). The pair counts as one effective cycle; the declared ×2 uncertainty in λ·A covers it.
- Slow roll in φ: ε, η; inflation ends at max(ε, |η|) = 1. N* is the e-folds back from the end. A_s = V/(24π² ε M_P⁴); n_s = 1 − 6ε + 2η; r = 16ε.
- Inputs: Vol 6.65e4, g_s 0.12, W0 ∈ [7.8, 10] (fit to rest), a = 2π (ED3), A scanned over [0.1, 10], N* ∈ [45, 60].

## Questions and lights
1. **COBE.** IN if some (W0, A, N*) in the stated ranges gives A_s = 2.1e-9 within 10%. EDGE if it is reachable only by stretching A to [0.01, 100]. OUT otherwise. Also report the Vol that COBE needs at A = 1.
2. **n_s at the COBE point.** IN within 2σ of Planck 0.9649 ± 0.0042; EDGE within 3σ; OUT beyond.
3. **r.** Must be below the C206 barrier ceiling (1.1e-7) — a consistency check.

## Positive control
In the limit aτ ≫ 1 the numerics must reproduce n_s = 1 − 2/N* within 1% of (1 − n_s) at N* = 50 (the Conlon–Quevedo analytic result).

## Not addressed (stated now)
- Loop corrections from D7s on the inflaton cycle (Cicoli, Burgess & Quevedo, 0808.0691) can spoil flatness. This test assumes no D7 wraps the P² pair.
- The image-pair instanton caveat from C207.
