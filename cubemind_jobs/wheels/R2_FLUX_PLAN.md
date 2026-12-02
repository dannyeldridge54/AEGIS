# R2 plan — the flux number W0 (gaps G13, G26). Updated 2026-12-02 (Danny 09:31-09:34: "add all that info to the plan", "find more ways to help")

## Where we are (C375-C379, all locked, all pushed)
| Test | Result |
|---|---|
| C375 random fluxes, 46 lines | 3052 tried, 0 converged |
| C378 constructed fluxes (Hodge/IASD lattice anchored at g_s 0.121, W0 10), full tracer | 69 integer endpoints, 0 controlled (68 runaway, 1 unphysical); closest g_s 0.03-0.04, W0 15-17 at a conifold point |
| C378 pinch (GKP throat) | clean throat + derived values needs N ~ 2e4-1e5 |
| C379 B tadpole bands | 89-300 like <= 88 (hold 93-98 %, run away); 301-1000 no anchored candidates; 1001-3000 lost at t ~ 0.003 |
| C379 C small-W0 (PFV) | full-rank N needs tadpole ~700 (rank 10 @ 62, 20 @ 132, 30 @ 248, 40 @ 606); board breaks at W0 <= 1 (14-17 OUT) |
| C379 probe, anchors off | no controlled vacuum at g_s 0.05, 0.121, 0.25, 0.5 (best hold 4 %) |
| C379 A higher-degree GVs | running (volume-graded, CYTools) |

## What the literature says (read 2026-12-02)
| Finding | Numbers | Source |
|---|---|---|
| Same wall at h21 = 50 (LCS, perturbative + GV check) | 1e5 vacua, NONE within tadpole; min N_flux ~1400 (s>=1, c>=0.01) up to 21384; fit N > 2100c + 880 | [2207.13721](https://arxiv.org/pdf/2207.13721) |
| JAXvacua scaling (autodiff + JIT + vmap) | >100x from JIT, ~100x more from vmap; success 50 % at h21 5, <1 % at h21 >= 20; min N_flux 270 at h21 25 | [2306.06160](https://arxiv.org/pdf/2306.06160) |
| Tadpole at LCS grows faster than linear | N_flux >~ (h21)^{1-g/2}[10^-2.6 h21^2.7 c]^g, g = 1, 3 | [2109.00029](https://arxiv.org/pdf/2109.00029) |
| Symmetric fluxes beat it at h21 = 51 | N_flux 32-36 fixes all 52 fields (2-4 effective parameters); needs a symmetric CY | [2304.04789](https://arxiv.org/pdf/2304.04789) |
| Interior symmetric points: W0 != 0 masses many moduli cheaply | Fermat 4-fold: N_flux = 3 fixes >= 1052 real moduli, |W0| ~ 238; rank ~0.56 (h - h_inv) over 609 models | [2211.05128](https://arxiv.org/pdf/2211.05128) |
| Non-geometric (Gepner 2^6) point | all moduli massive within the tadpole bound; ratio slightly beyond the conjecture | [2407.16758](https://arxiv.org/abs/2407.16758v1) |
| Exact vacua via symmetry + mirror map | Z2 / Z6 loci reduce to elliptic curve / K3 conditions; finite enumerable sets | [2404.12422](https://arxiv.org/pdf/2404.12422) |
| Evolutionary search >> random (K3xK3) | Q_min ~ D - 2, min 25 vs bound 24 | [2103.03250](https://arxiv.org/pdf/2103.03250) |
| Working dS constructions | h21 3-8, h11 93-150, Q = 2 + h11 + h21; PFV + conifold; 2.4e8 flux choices, ~50 core-years | [2406.13751](https://arxiv.org/html/2406.13751v2), [2505.00149](https://web3.arxiv.org/pdf/2505.00149) |

| Deep exhaustive scans (JAXvacua successor) | 1.2e8 vacua for 2 effective moduli (symmetric locus of P[1,1,1,6,9][18], full h21 = 272); tricks: flux bounds from ISD-matrix eigenvalues, linearised pruning before solving, SL(2,Z)/Sp(6,Z) duplicate removal, jax.vmap; min abs W0 5.5e-5 | [2501.03984](https://arxiv.org/pdf/2501.03984) |
| LG / Fermat point 1^9 (exact Gamma-function periods) | 63 moduli + tau; tadpole 12; at most 26 massive at N_flux 12; full mass needed N_flux 69 (> 12) - interior points are not a free lunch for 3-folds | [2210.03706](https://arxiv.org/pdf/2210.03706) |

## Checked here
- Polytope automorphisms of our host (P(7,2,12,6,3)[30]) and its mirror: identity only -> no TOROIDAL/permutation symmetry for the symmetric-flux ansatz.
- BUT the host polynomial admits an invertible (Berglund-Hubsch) form: x1^4 x2 + x2^15 + x3^2 x4 + x4^5 + x5^10 (degree 30 with weights 7,2,12,6,3) -> a point in the interior of complex-structure moduli space with a large discrete phase symmetry (the 2211.05128 / 2407.16758 route).

## Routes, best first
1. **Interior symmetric point of THIS host** (no new geometry): the invertible-polynomial point; decompose the 49 moduli under its phase symmetry; turn on invariant flux with W0 != 0; count obstructed moduli (Hessian rank) vs tadpole. Needs the periods at that point (LG / hypergeometric, or the symmetry-reduced Picard-Fuchs). Test: rank of the mass matrix and N_flux.
2. **Orientifold choice**: an involution with h21_+ > 0 leaves only h21_- complex-structure moduli to stabilise. Check which involutions of the host exist and their h21_-.
3. **Speed**: port the period/Jacobian/tracer to JAX (jit + vmap) - the literature reports 1e2-1e4x.
4. **Evolutionary search** (differential evolution + local 'spider' moves) on the integer fluxes, seeded by the anchored lattice.
5. **Host change** (structural): small h21, large h11 with Q = 2 + h11 + h21 (the dS-construction pattern), keeping the board's other requirements - a new host search.
6. Arm A (higher-degree GVs) - finish; last check within the LCS model.
7. Engineering we can adopt now: ISD-eigenvalue flux bounds (our Hodge form already gives them - make them explicit cuts), linearised pruning (our drift/predicted step - already in), monodromy/Sp(2n,Z) duplicate removal (our folding is result-level only - move it to candidates).

## Budget note
Tadpole room on the lead host is 136; the dark wall (mirror sector) uses 2 x 24 = 48, leaving 88 (G50). C379 arm B showed 89-300 does not help at large volume, so freeing the dark wall's 48 would not change the R2 verdict by itself.
