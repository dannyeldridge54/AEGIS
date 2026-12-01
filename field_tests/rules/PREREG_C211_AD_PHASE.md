# PREREG C211 — how natural is the AD CP phase each candidate needs? (G24)

Locked 2026-12-01.

## Rule
AD yield n_B/s ∝ δ_eff = |sin δ| (FHY normalisation, adgen.py; declared yield uncertainty ×5, from the C155 control). For a phase δ uniform on [0, 2π), the probability that a random phase suffices is P = 1 − (2/π) arcsin(min(δ_needed, 1)), and P = 0 if δ_needed > 1.

## Lights
P is evaluated at the central δ_needed and at the yield ×5 low end (δ_needed × 5).
- IN if P ≥ 10% at both.
- EDGE if P ≥ 10% at the centre only.
- OUT if P < 10% at the centre.

Inputs: adgen.ad on each candidate's rest field, as wired. No new knobs.
