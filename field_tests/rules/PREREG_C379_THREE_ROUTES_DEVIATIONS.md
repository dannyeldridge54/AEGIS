# C379 deviations
- D1 (arm A, 08:05): the stored C375 mirror file could not be matched to a rebuilt CY object (the old data file belonged to another polytope). The mirror was rebuilt from the
  weights: Newton polytope of P(7,2,12,6,3)[30] (58 points, reflexive) -> mirror h11 49, h21 13, chi 72 (host 13/49/-72), 43 toric divisors - same geometry, different basis
  (kappa entries differ by up to 15). Arm A therefore uses ONE consistent rebuilt set (kappa, c2, Kahler cone, tip, GVs) - its own teeth: degree-one GVs vs C375's 46 lines
  (count and n = 1) in the new basis.
- D2 (arm C, 08:20): p for the PFV search = the smallest integer point strictly inside the Kahler cone (LP, margins 1..8.5, round/ceil: H.p >= 2, sum 9843), not the stretched-cone
  tip (tip-scaled p gives tadpoles > 88 for every flux). On the slice kappa(p,p,M) = 0 the form -kappa(M,M,p) is positive definite (eigenvalues 0.022 ... 1.3e4, as Hodge index says).
- D3 (arm C teeth): the first flatness check divided by f.S.Pi, which itself vanishes on the flat direction (ratio ~1 for every variant - a check bug, caught by the teeth).
  Rescaled by the size of the pieces: the DKMM map f_X = (0, M), f_F = (b.M, A.M), h_F = (0, K) gives W and D_a W = 0 along z = p tau to 2e-16; racetrack teeth exact.
- D4 (arm B, 08:40, before any arm B result scored): raising only the cap re-selects the same top candidates (tadpole <= 85 already ranked first) - first results matched the
  C378 census to 4 digits. Arm B now traces ONLY the candidates the extra room newly allows: tadpole bands 89-300, 301-1000, 1001-3000. Same 4 targets, everything else unchanged.
- D5 (09:02, Danny "can you help them"; locked before it runs): PROBE - anchors off (Hodge + IASD lattice, no W0 target), tau = i/g_s at g_s = 0.05, 0.121, 0.25, 0.5, two targets
  each, tadpole <= 88, the full tracer. Question: does this mirror model hold ANY controlled flux vacuum? Yes -> the derived (g_s, W0) conflict with the geometry; no -> the
  mirror model (43/49 moduli, degree-one lines) is the limit (arm A).
  Arm B so far: band 89-300 behaves like <= 88 (held 0.93-0.98, endpoints runaway); 301-1000 has no anchored candidates; 1001-3000 paths lost at t ~ 0.003.
- D6 (arm A, 10:10): CYTools compute_gvs on the rebuilt mirror (h11 = 49) did not finish even the volume-graded degree-1 pass in 90 min on the cloud
  container (2 cores, 30/90-min background limits; first ungraded attempt also stopped). Arm A is moved to the PC session (bridge C014, step 6),
  unchanged rules; its verdict is NOT scored here.
