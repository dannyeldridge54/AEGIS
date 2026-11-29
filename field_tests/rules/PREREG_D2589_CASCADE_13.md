# PREREG D2589 — 13-point layered filter cascade with a median at every layer, stacked in the twin-ladder order (left 6 early, right 6 late, centre 1) (Danny 11:00)
Locked 29 Nov 2026 before computing. Model = D2588 (x = 1 - 9 sqrt(3)/56, a = 1, Higgs channel 2 Z^2, f = D^(-4/3)). Dials: log10 m3/2 [9, 13], Z [0, 3], log10 phi0/M_P [-6, 0].
Z input (literature, 1204.2551): the shift symmetry that gives the Z = 1 Higgs belongs to D7 Wilson-line moduli; intersection (bifundamental) states break it. Our Higgs is the SU(2)_L x SU(2)_R
bidoublet at a magnetised-D7 intersection (D2534a) -> Z is NOT fixed by v6; it stays a dial and its median per layer is reported.
V engine items are separated: those independent of Delta N_eff are evaluated once (constant layers); D/H, Y_p and N_eff windows in dN are bisected (tol 1e-9) and checked against 200 direct samples each (must agree 200/200).
Layers, in stacking order:
 L1 inflation tilt: n_s, r, running pulls ok. L2 alpha_s ok. L3 hold: Vol in [5e3, 5e4]. L4 modulus decay: T_R > 5 MeV. L5 baryon room: D <= 1e3. L6 D/H pull ok.
 R7 Y_p pull ok. R8 N_eff pull ok. R9 gravitino decays before wino freeze-out. R10 Omega_wino <= 0.12. R11 dark-photon CMB p_ann <= 3.2e-28. R12 particle items (wino, gluino, proton, alpha drift, sum m_nu, theta12, delta_CP, m_bb) ok.
 C13 centre: at the final median, four-engine forward = backward to 1e-6 with that point's dN; and the cascade run in reverse order (R12 ... L1) reaches the same final survivor set.
At every layer: survivor fraction of the grid, median and inter-quartile range of each dial among survivors. Grid 81 x 121 x 61; resolution check: final medians on the 41 x 61 x 31 grid within 2% of each dial's range.
Also reported: the cascade without L5 (baryon room), since L5 is a filter from an earlier line (D394).
Verdict: PATTERN (cascade non-empty, resolution check passes, C13 passes; report which layers cut and how the medians move) / EMPTY (name the layer that empties it).
