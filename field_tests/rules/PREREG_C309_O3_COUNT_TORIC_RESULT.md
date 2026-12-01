# C309 result: NO VERDICT (the internal cross-check fails). A new finding: the "72" was wrong.

**Teeth: all pass.** The run takes 1.4 s cached, 3.4 s cold.
- Quintic: h11 = 1, h21 = 101, χ = −200, χ(H) = 55.
- Quintic orientifold x1 → −x1: O7 χ = 55 plus 1 O3, which equals the Lefschetz total of 56.
- P(1,1,1,6,9)[18]: h11 = 2, h21 = 272, χ = −540.
- Host built from its weights: h11 = 13, h21 = 49, χ = −72.

**Host involution x2 → −x2 (3 fine regular triangulations; the random generator found 2 beyond the first).**
- O7: two components. D_x2 has χ = 6 and one exceptional divisor has χ = 2, so χ(O7) = 8.
- Fixed curves (O5-type) appear: one with D_a·D_b·(D_a + D_b) = −4, so χ = 4 and the curve is non-empty; two with degree 0.
- O3 points: 9 in two phases and 10 in one (3 or 4 of them at toric corners).
- Total: about 21–22, odd in two phases. That is inconsistent with the parity rule below.

**Independent count from deformations.**
- There are 58 degree-30 monomials and 14 automorphisms, giving 44 polynomial deformations out of h21 = 49.
- Of these, 22 come from invariant P. By the quintic orientifold check, those deformations are odd under the involution.
- So h21+ − h21− = b is odd and |b| ≤ 5.
- If h11− = 0, then χ(Fix) = 4 + 26 − 2b ∈ {20, 24, …, 40}.

**Conclusions.**
1. The G60 premise χ(Fix) = 72 contradicts the deformation count. Its source is not traceable in the engine, and it is retracted.
2. The toric count (about 21–22) sits near the bottom of the allowed range but fails the parity rule and depends on the phase. The likely cause is the non-favorable host: toric divisors split on X, which the toric-only count cannot see.
3. Fixed curves would mean O5-planes, which a standard O3/O7 orientifold cannot contain. Either the involution needs a different lift or that curve is an artefact of the same splitting. This is now a real question about the host's orientifold, not a missing tool.

**Status.** U36:O3_poles stays EDGE, and the board's D3 room (136) is not changed until the fixed set is settled.

**Next.** As an independent check, pick a random invariant P and find the fixed points numerically, chart by chart, on the explicit hypersurface. That gives the true fixed set, including non-toric components.
