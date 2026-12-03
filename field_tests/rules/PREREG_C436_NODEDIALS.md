# PREREG C436 NODEDIALS - the fold-in tool extended to each failing node's own dials (written 3 Dec 2026 ~21:00Z, before any computation)
Danny 14:55-14:57 CT: focus on the UFE with the new tool (C434 fold_in); add in what we can; simplify afterwards.
Why: C434 found 28/36 failing lights blind to (g_s, W0). Their margins must depend on other dials. This scan finds which, and the value each needs.
Engine: sieve.core Core.evaluate(quiver_onehost, state = lead + one override), the same evaluator fold_in.py uses. Lead W0 3.789469, g_s 0.1064907.
S1 single-dial scan: every numeric dial in r['dials'] except W0, g_s, W0_from.
   v0 > 0: v0 * 10^s, s in {-2,-1.5,-1,-0.5,0.5,1,1.5,2}; v0 < 0: same on |v0| keeping the sign, plus the sign flip at |v0|;
   v0 == 0: {-1,-0.1,-0.01,0.01,0.1,1}; integer flags in {0,1,2,3} (and v0 integer <= 10): every integer 0..max(3, v0+2).
   Non-numeric dials skipped and listed. A crash at a point is recorded, not retried.
S2 per failing light (OUT or EDGE at the lead): a dial 'moves' it if its margin (pull for pulls) changes by > 1% of |lead margin| (or > 1e-6 absolute) anywhere in the scan.
   For each moving dial: fold law = best polynomial deg 0-3 in u = ln(v/v0) (or v for zero/sign dials) by BIC (fold_in style); first scanned value where the light is IN;
   board net = OUT+EDGE count at that value minus at the lead (negative = net gain).
S3 dial tier label: from ufe_tiers (DARK/RAILS/NATURAL/TUNED/KNOBS dicts) by name; else name starts with 'knob_' -> KNOB; else 'internal'.
S4 per-light class: FIX-DERIVED = some non-KNOB, non-TUNED dial turns it IN with board net <= 0; FIX-TUNED = only TUNED dials do; FIX-KNOB = only knobs do;
   NO-SINGLE-DIAL = none does. For NO-SINGLE-DIAL lights: pair scan over the 4 most-moving dials (all pairs, the S1 grids, 81 points max per pair).
Teeth (must pass before results are read): T1 knob_S8 moves U48:lensing_S8_DES; T2 'chi' does not move U48:lensing_S8_DES; T3 a planted fake dial name has no effect on any light.
Labels: a dial value that turns a light IN is a REQUIREMENT (target), never a derivation. Nothing is refit into the master values. Outputs: cloud_runs/C436_nodedials.json, NODE_DIALS.md.
