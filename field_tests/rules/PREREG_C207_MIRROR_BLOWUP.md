# PREREG C207 — does the mirror host have a third shrinkable del Pezzo for a blow-up inflaton?

Locked 2026-12-01. This is a geometric availability check, not a prediction of r.

C206 says the mirror needs r ≲ 1e-7, which points to Kähler-moduli (blow-up) inflation (Conlon & Quevedo, hep-th/0509012). That needs a third small del Pezzo cycle, besides the quiver's P² (D5, collapsed) and the LVS cycle (D6, dP8), and all three must shrink together at large volume.

## Candidates
These come from the ring cache of adf9c88ce30c:x1, by the topological dP test: D³ = 9 − n, c2·D = 2n − 6.
- The P² image pair (10, 0) / (10, 1).
- The dP1 image pair (11, 0) / (11, 1).
Both pairs are exchanged by the orientifold. Each pair is taken together: its even combination is the h11+ modulus.

## Test
Use fold_board.maxratio (the routine C110/C121 used). Maximise Vol / max(τ_i)^{3/2} over the Kähler cone, with D5, D6 and the pair all small at once.
- Shrinkable (LVS-like) if the ratio > 1e3, the same threshold as C110.
- Report each pair, and D5 + D6 alone as the control: it must pass, since C110 already found D5 shrinkable with D6 for LVS.

## Caveat (stated now)
A pair that the orientifold exchanges needs the instanton on both images. Whether it gives the right non-perturbative term for blow-up inflation is not settled by this test. A pass means "geometrically available", not "inflaton derived".
