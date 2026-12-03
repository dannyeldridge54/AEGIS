# PREREG C442 SIMPLIFOLD - simplification as the last stage of the folding mechanism (written 3 Dec 2026 ~21:45Z CT 15:40, before code or run)
Danny 15:34 CT: do the simplification once everything is folded, and make it part of the folding mechanism.
Input: the C440 requirement state + its irreducible residue (cloud_runs/C440_pairpress.json), the C441 EFT classes, the C438 conflict statuses.
S1 coupling graph (under the requirement state): for each residue light, scan each numeric input of its unit on v*10^e, e = -3..3 step 0.25; edge light-input if the light's state changes anywhere.
S2 hubs: an input that moves residue lights in >= 4 distinct units is a HUB (a centre quantity, e.g. Vol, g_s); hubs are listed and left out of S3.
S3 ingredients: connected components of residue lights joined by shared non-hub inputs; lights of the same unit always joined. One component = one missing ingredient.
S4 per ingredient: lights, units, inputs, EFT classes, the C430 SIMPLIFY block names (ufe_simplify.block), conflicts touching it (C438), and the requirement-state moves whose input is in it.
S5 moves grouped into sectors: two moves share a sector if some unit reads both inputs.
S6 headline: residue N -> K ingredients (+ hubs); requirement moves M -> J sectors. Compared with C430 SIMPLIFY (9 required).
TEETH: T1 every pair of residue lights in one unit lands in one ingredient; T2 a planted light with no edges is its own ingredient; T3 at least one input is a hub, or the report says none.
Engine: simplifold.py, `python wheel.py simplifold`; the full fold chain `python wheel.py foldall full` = foldloop -> foldconflict -> foldall -> pairpress -> eft (C441 output) -> simplifold.
Labels: grouping only, no derivation. Outputs: cloud_runs/C442_simplifold.json, SIMPLIFOLD.md.
