# Deviations from PREREG C114 (fermion wheel)
1. (2026-11-30) M3 added after the lock: quiver + q-deformation c|eps_ijk| (exploratory; it is scored but not used for any verdict beyond "also fails").
   The lock named M2 "symmetric deformation c d_ijk" without fixing d_ijk; d_ijk = delta_ijk (Leigh-Strassler cubic h) was chosen before the first fit was run.
2. (2026-11-30, before fitting) M4 dP1 quiver (Krippendorf-Dolan-Maharana-Quevedo 1002.1790 eq. 47): Y = [[0, Z, -Y], [-rZ, 0, rX], [Y, -X, 0]]
   with (X, Y, Z) the Higgs vevs of each sector and r = Phi_61/Lambda one real geometric ratio shared by all sectors (same blow-up mode).
   Self-check: singular values^2 = (0, |Y|^2 + r^2(|X|^2 + |Z|^2), |X|^2 + |Y|^2 + |Z|^2) reproduced to 1e-8 (exhaustive search over r-placements:
   only this form and its transpose do). Realisation of the published eigenvalues; the paper's basis may differ by rotations (mixing caveat).
   PS: Y_e = Y_d, Y_nu = Y_u, inverse seesaw flavour-blind. k_eff = 4 + 4 + 1 = 9.
   M5 = M4 + one complex first-family entry delta (added to Y[0,0], shared by all sectors; non-perturbative), k_eff = 11.
   Same anchors, same error model, same thresholds as the lock.
