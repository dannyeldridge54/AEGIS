# C324 result: MISS under the aligned-ray approximation, which is the wrong tool for this host
**Fast solver.** τ is eliminated exactly (τ̄ = F·Π / H·Π), then Newton runs on all (flux, start) pairs at once in numpy.
- 157,000 flux choices with N_flux ≤ 88 and |flux| ≤ 40 run in 14 s on 2 cores, about 100× faster than the slow solver.
- Teeth: the slow solver confirms the fast solver's quintic vacua to 5e-13. T18 covers both solvers.

**Result.** Exactly 1 vacuum at LCS, at g_s ≈ 1e9, which is unphysical. There are none at weak coupling and none in the band.

**Why.**
- Along the only integer ray in the mirror's Kähler cone that the solver could find (the stretched-cone tip), κ_eff = 5.1e7.
- The flux potential scales like κ (Im z)³, so a vacuum at Im z ≳ 0.5 needs flux quanta far beyond the D3 tadpole room of 88.
- The aligned approximation therefore cannot reach this host's vacua, whatever the truth about the host is.

**What a real answer needs** (this is the wall):
- the full multi-moduli problem: Newton in 43 toric dimensions plus the axio-dilaton, with 2 × 2(h21 + 1) = 200 integer flux components under the tadpole;
- the 6 non-toric moduli of the non-favourable mirror, whose periods are not given by toric data at all;
- vacua with small flux quanta at large κ exist only on special flux lattices (perturbatively flat vacua or symmetric loci), not from random search.

**Status.** G13/G26 stay placeholders. The fast solver and the mirror data are built and teethed, ready for the multi-moduli extension.
