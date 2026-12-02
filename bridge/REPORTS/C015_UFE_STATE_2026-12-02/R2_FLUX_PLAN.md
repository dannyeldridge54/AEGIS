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
| C379 A higher-degree GVs | too heavy for the cloud container (h11 = 49): moved to the PC session (bridge C014 step 6) |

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

## Research loop 2 Dec 2026 (6 rounds, stopped at a null round) — items the plan above did not have
| Item | Why it helps | Source |
|---|---|---|
| JAXVacua is a released pip package (`pip install jaxvacua`), with FluxVacuaFinder (Newton refinement), tadpole, Hessian; periods: LCS, coniLCS, one-parameter hypergeometric, or user callables | replaces route 3 (no port needed); our interior periods can be plugged in as a callable | [docs](https://jaxvacua.readthedocs.io/), [pypi](https://pypi.org/project/jaxvacua/) |
| Higher-order stabilisation: cubic/quartic terms fix quadratically massless fields at LG points | the 2 left after C381 (x5 -> -x5) may be fixed at cubic/quartic order | [2406.03435](https://arxiv.org/pdf/2406.03435), [2604.01384](https://arxiv.org/html/2604.01384v2) |
| First fully stabilised Minkowski vacua (2^6 model): N_flux 40, 86 quadratic + 5 quartic = all 91; found by random small-integer flux combinations of the SUSY flux lattice basis | the recipe for the interior point: sample small integer fluxes, then order-by-order | [2407.16756](https://arxiv.org/abs/2407.16756v1) |
| Periods of weighted hypersurfaces at the LG point (Gamma-function series), Mellin-Barnes | the missing input for N_flux / g_s / W0 at our invertible point | [hep-th/9308005](https://arxiv.org/pdf/hep-th/9308005), [hep-th/9609215](https://ar5iv.labs.arxiv.org/html/hep-th/9609215) |
| Flux vacua at enhanced-symmetry loci of multi-parameter weighted models; invariant flux keeps the solution on the invariant subspace | confirms the C380 restriction; warns non-invariant moduli need separate treatment | [hep-th/0506245](https://arxiv.org/pdf/hep-th/0506245) |
| Orientifold database (reflection involutions of KS hypersurfaces, h11 <= 12): h21_-, O-planes, Q_D3; h21_- via Lefschetz from the O-plane Euler characteristic | route 5 host screen, and Lefschetz gives the parity of our 6 twisted moduli | [2204.13115](https://www.arxiv.org/pdf/2204.13115), [data](https://github.com/AndreasSchachner/CY_Orientifold_database) |
| Toric orientifold fixed loci and O-plane charges; D3 tadpole formula (2.30) from N_O3 and fixed-surface Euler characteristics; catalogue in progress | Q_D3 for x5 -> -x5 (O7 on {x5 = 0}) | [2611.22785](https://arxiv.org/pdf/2611.22785) |
| Divisor-exchange / multi-reflection involutions | more involutions than the 2 sign flips of C381 | [2407.02565](https://arxiv.org/pdf/2407.02565), [2111.03078](https://arxiv.org/pdf/2111.03078) |
| D7 moduli stabilisation costs D3 charge ("tadpole menace"); ratio >= 7/16 vs 15/58 allowed (weak-Fano F-theory) | a constraint the plan did not list: the O7/D7 sector also eats the 88 | [2112.00013](https://arxiv.org/pdf/2112.00013) |
| Genetic algorithms / RL for flux vacua | backs route 4 | [1907.10072](https://arxiv.org/pdf/1907.10072), [2107.04039](https://arxiv.org/abs/2107.04039) |
| Typical |W0| vs flux; JAX Kahler-moduli scan: W0 0.1-100 gives LVS / LVS-like coexisting vacua | sanity for W0 = 10 and the Kahler side | [1310.6694](https://arxiv.org/pdf/1310.6694), [2507.00615](https://arxiv.org/html/2507.00615v1) |
| Mass spectra of IIB flux vacua (analytic) | null model for the C380/C381 rank fractions | [2212.02533](https://arxiv.org/pdf/2212.02533) |
Revised next steps (best first): (a) higher-order terms for the 2 massless directions at x5 -> -x5 (algebra, same code); (b) Lefschetz for the twisted 6 and
Q_D3 via (2.30); (c) LG-point periods (9308005) -> N_flux, g_s, W0 at the point; (d) random small-integer flux sampling on the SUSY lattice at the point
(2407.16756 recipe), JAXVacua with our periods as a callable.
