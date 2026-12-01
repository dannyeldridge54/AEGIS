# PREREG C206 — U39 tensor ratio: can the volume modulus hold during inflation?

Locked 2026-12-01. Disclosure: a rough mental estimate of the two candidates was made while picking this test (it suggested both sit above the barrier). The rule below is the published one, with its stated O(1) uncertainty, not tuned to that estimate.

## Rule (Conlon, Kallosh, Linde & Quevedo, arXiv:0806.0809)
In LVS the barrier that holds the volume modulus is V_barrier ~ m_{3/2}^3 M_P. Inflation energy above it decompactifies the volume. So H_inf ≲ H_b = m_{3/2}^{3/2} / M_P^{1/2}, with M_P = 2.435e18 GeV (stronger than the KKLT bound H ≲ m_{3/2} that U39 uses now).

## Light (new: U39 light_lvs_barrier), with ratio q = H_inf / H_b
- IN if q ≤ 1.
- EDGE if 1 < q ≤ 10 (the O(1) barrier coefficient, declared ×10).
- OUT if q > 10.

U39 also reports r_max_LVS = r_used / q², the largest tensor ratio the barrier allows, and LiteBIRD's reach (σ(r) ≈ 1e-3, so a 3σ detection needs r ≳ 3e-3; target from knowledge, not re-searched).

## Positive control
At H = m32^{3/2}/M_P^{1/2} exactly, q = 1. And H_b < m32 for every m32 < M_P, so the LVS bound is stronger than KKLT, as 0806.0809 states.

## Scope and escape routes (stated before scoring)
- The bound assumes the inflaton's energy sits on top of the LVS potential.
- Inflatons that are themselves LVS moduli (fibre, blow-up) evade it only if their own potential is subleading, V_inf ≪ V_barrier. That again means H ≲ H_b, so the escape doesn't change the light.
- A different stabilisation during inflation (e.g. a KL-type racetrack) would be a new mechanism. It is not on the board and is not assumed.

## Inputs
m32, r_infl / H_INF as wired. The current states are scored as they stand.
