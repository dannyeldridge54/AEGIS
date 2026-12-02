# PREREG C388 — the vortex circle of the lead host: do multiplication loops (units mod 30, the Galois action) group the 30 orbifold sectors? Locked 2 Dec 2026.
Danny 11:30: torus in the centre, build outward; Rodin's 1-2-4-8-7-5 loop (units mod 9 under doubling) and 3-6-9 axis (non-units) as the analogy.
Objects: sectors k = 0..29 of W/<J> at P1 (counter lgorb.py, calibrated in C387). Units mod 30: {1,7,11,13,17,19,23,29}. Orbits of k under k -> u k mod 30.
T1 (grouping): the total number of (c,c) states in sector k (all charges, before projection) is the same for every k in one orbit. PASS if true for all orbits.
T2 (charge conjugation): within an orbit, the projected states' charges map (qL,qR) -> (qL,qR) or (qR,qL) (report which); PASS if every orbit is consistent.
T3 (axis): every twisted h21 state sits in a sector with gcd(k,30) > 1 (the '3-6-9-type' non-unit axis). PASS / FAIL.
Reduction factor reported: 30 sectors -> number of orbits. If T1 and T2 pass, step 2 computes periods per orbit representative only.
Rodin's mod-9 wheel is drawn for comparison only; no claim is scored on it.
