# PREREG C264: gauge running continues to the winding scale for D3 branes at a singularity (locked 2026-12-01 07:15 CT, before any change)

## Finding that motivates it (C259 wall trace)
- **Shared root.** Tracing all 49 remaining walls upstream, 39 depend on Vol.
- **One ladder.** The three candidates sit on one volume ladder:

| Candidate | Vol | M_s (GeV) |
|---|---|---|
| mirror | 1.8e3 | 9.4e15 |
| one-host | 5.6e4 | 1.7e15 |
| blow-up | 4.7e6 | 1.7e14 |

- **The walls trade sides along it.** Only the small-volume mirror has the gauge couplings meeting and no matter-asymmetry wall; the larger volumes fail those but pass the low-energy side.
- **The common assumption.** Every gauge-running path in the engine stops at M_s.

## Physics (source)
Conlon & Palti, arXiv:0901.4350 (Gauge Threshold Corrections for Local String Models). For D3 branes at singularities in a large bulk, the bulk RR-tadpole states cut the threshold integral off at the winding scale. The running therefore continues to M_X = (M_P/M_s)^{1/3} M_s ~ V^{1/6} M_s.
- The field-theory argument is Kaplunovsky–Louis with the Konishi and super-Weyl anomalies.
- The string calculation supports it for D3/D3. It does **not** for D3/D7.
- Our quivers are D3 branes at dP singularities, so they are in scope.

## Rule (locked)
- **New assumption dial** `winding_running` (0 = old: running stops at M_s; 1 = C264).
- **With 1:**
  - The SM/PS gauge running in field.py runs up to M_X = Vol^{1/6} · M_s, with M_s from scales.MS (C250). This applies to the dP3 branch (t2 = ln(M_X/M_soft)) and the PS-unification branch.
  - In the unification branch, the measured unification scale is M_X, not M_s.
  - Vol is solved from M_X = Vol^{1/6} · MS(Vol, g_s), i.e. Vol = (g_s^{1/4} M_P / (sqrt(4 pi) M_X))^3.
- **Unchanged.** Every other use of M_s: the AD cutoff, the KK scale, U9w, the moduli and the proton.
- **Self-check (two ways).**
  - The closed form for Vol must match a numeric root of M_X = Vol^{1/6} MS(Vol, g_s) to 1e-10.
  - At Vol = 1e4 and g_s = 0.1: M_X / M_s = 10^{4/6} = 4.6416.

## Predictions, scored only after the switch (written before computing)
- **P1.** The mirror's inferred Vol moves up from 1.8e3 to the 1e4–1e5 decade. Hand estimate ≈ 7.7e4 at its g_s 0.116.
- **P2.** One-host's U53 a2_a3_meet and U56 alpha_MZ move toward IN. They will not get worse.
- **P3.** Open, not predicted: whether U36 matter_asymmetry moves. The AD cutoff stays at M_s under this rule.

## Procedure
1. Switch alone, at the fitted dials, `winding_running` = 1 on all three candidates. Report the flips.
2. Then one composer refit each (C258 never-backward).

Every outcome is reported. If P1 or P2 fails, C264 is reported as not supported. No other dial is turned to rescue it.
