# PREREG D2474 — Danny's packing test: is each vacuum the densest packing? (locked before running)
Danny (05:34): "denser elements have tightly packed molecules — think of it like this, test."
Fact used (literature, from memory, to be cited after): E(tau, s) = sum' y^s / |m + n tau|^(2s) is the lattice energy of the lattice Z + tau Z; for every s > 1 it is
minimised at the hexagonal (densest-packing) lattice (Rankin 1953; Cassels 1959; Ennola 1964).
Measured (shapes.E, s = 3/2): packing density d(tau) = pi (lambda1/2)^2 / Im(tau), lambda1 = shortest nonzero |m + n tau|, at: rho, i, the level-3 minimum
tau0 = 1/2 + i/(2 sqrt3) (D2466), its partner 3 tau0, the Fricke point i/sqrt3 (D2466 saddle, visible-SUSY shape D2463) and 3 i/sqrt3 = i sqrt3; plus E(tau, 3/2) at each.
Tests (fixed):
 T1 (level 1): the SL(2,Z) vacuum rho has the largest d of the set, d(rho) = pi/(2 sqrt3) = 0.9069 to 1e-6.
 T2 (level 3): at tau0 BOTH lattices are hexagonal: d(tau0) = d(3 tau0) = 0.9069 and E(tau0) = E(3 tau0) = E(rho) to 1e-8 relative.
 T3 (Fricke): at i/sqrt3 neither lattice is hexagonal (d < 0.9).
Verdict: PACKING RULE HOLDS if T1, T2, T3 all pass ("every minimum of our field is the configuration where every lattice it contains is the densest packing;
the saddle is not"). FAILS otherwise.
Disclosed expectation: all pass (tau0 is SL(2,Z)-equivalent to rho by tau -> -1/tau then +2, by hand). Consequence disclosed in advance: the packing rule then picks
tau0, not the visible-SUSY Fricke point, as the level-3 vacuum — a tension with D2470 for the untilted (b = 0) lattice; tilted T3 (b = 1/2, Re tau = 1/2) not tested here.
One run. Script tools/field_engine/packing_d2474.py.
