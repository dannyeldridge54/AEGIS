# PREREG C210 — can the one-host's own geometry supply the hypercharge D7 cycle? (G33)

Locked 2026-12-01. This is a geometric availability check, like C207.

C161 found that the knob τ_Y = 79–89 (D7 U(1) mixing into Y with c = 1/2) turns sin²θ_W and α(M_Z) IN on the one-host. The shift in α_Y⁻¹ is 2c²τ ≈ 42, so the needed cycle is τ_need(c) = [79, 89] · 0.25/c² for c ∈ {1/6, 1/3, 1/2, 2/3, 1, 3/2}.

## Test
Host a723d5aa1c7b:x2. For every toric divisor other than the quiver's dP3 point and the dark point (9, −1):
- Sample the Kähler cone (random LP vertices plus random interior mixtures, 4000 points), with every point rescaled to Vol = 4.52e4.
- Record the range of τ_D.

## Outcomes
- AVAILABLE if some divisor's range overlaps τ_need(c) for some allowed c.
- NOT AVAILABLE otherwise.

Either way, τ_Y is not stabilised by this test. In LVS, the moduli beyond τ_b and τ_s need extra stabilisation (D-terms or loops), so AVAILABLE means "the geometry allows it", not "derived".

## Positive control
The same sampler must reproduce the LVS hierarchy on this host: some sampled point must have Vol/τ_dP3^{3/2} > 1e3, as C121 found for the dP3 point.
