# PREREG C432 STATIONS - every node of the board becomes a filtration station (written 3 Dec 2026 ~20:35Z, before any station is run)
Danny 14:26 CT: at every link/twist put a lensing point that feeds a derivation/calculator and a fit; simplify the numbers (vortex math, by the number of
folds/axes); look from several physics perspectives; perturbations; make every node a filtration with all of it.
Base: the lead (quiver_onehost, C429 vacuum W0 3.789, g_s 0.1065, DERIVED tier); the board's own values after one full spin (B.spin()['values']).
Each station = one board unit evaluated LOCALLY (w.fn on its own inputs, all other values held). Stages, in order, fixed now:
 S1 LENS / PERTURB: every numeric input x -> x(1 +- 1e-3): elasticity d ln y / d ln x of every numeric output; and x(1 +- 0.1), x*/3: which lights flip (fragility).
 S2 FIT (wants): for every OUT or EDGE light, every numeric input on a log grid x*10^[-3..3] (49 points): the IN band(s); "want" = the IN point nearest the current value
    (factor and direction). A light with no IN point on any single input is RIGID (needs structure, not a value).
 S3 DERIVE: each wanted input is labelled by its ledger role (master / string-derived / geometry / registry / knob ...): a want on a derived input names the upstream
    chain that would have to move; a want on a knob is a knob.
 S4 PERSPECTIVES / KNOT: for each input, every consumer unit's IN band is collected; the input is a KNOT if the bands of its OUT consumers do not overlap the band that
    keeps its IN consumers IN (all local, single input). The knot table is the multi-perspective view of each link.
 S5 SIMPLIFY (vortex / small-number lens): each want factor f is tested against simple forms: p/q (p, q <= 12), pi^k, phi^k, 2^a 3^b (|k|, a, b <= 4), and the
    digital root of round(f) in base 9 and in base 12 (the Z12 point). NULL: the same test on 20000 log-uniform factors in the same range; a match counts only if its
    precision beats the null at p < 0.01. LENS only, never PASS: numerology is not evidence.
Local cuts: a station moves one input with the rest held, so a want on a derived input ignores its upstream consistency - reported as such. No light definition,
threshold, data value or master changes. Teeth (before the run): a synthetic unit y = x^2 with light IN iff y in [4, 9]: elasticity 2 (1e-6), band x in [2, 3] found
(grid resolution), RIGID detected for a light that ignores x, knot detected for two consumers with disjoint bands, the null rejects a planted random factor.
Outputs: cloud_runs/C432_stations.json, NODE_STATIONS.md; mode `python wheel.py stations`.
