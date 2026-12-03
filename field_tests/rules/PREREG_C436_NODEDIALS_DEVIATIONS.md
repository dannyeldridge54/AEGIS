# DEVIATIONS for PREREG_C436_NODEDIALS (written 3 Dec 2026 ~21:10Z, after S1-S4 ran, before any further run)
Observed: S1-S4 ran (teeth T1-T3 pass). 29 of 34 failing lights show NO movers. Cause: sieve.core recomputes derived quantities (Vol, H_INF, alpha_G_inv, ...) from (g_s, W0),
so a state override of a derived value is overwritten; only free dials/knobs reach the nodes. S1-S4 results stand as recorded (they answer: which FREE dials move each light).
D1 (added S5, node-local fold): for every failing light on the live board (field.wire on the lead, 151 lights), call its own unit with all inputs at their lead values and scan ONE input at a time:
   v0 > 0: v0*10^e, e = -3..3 step 0.25; v0 == 0: +-{1e-3,1e-2,0.1,1,10}; v0 < 0: as v0 > 0 on |v0| keeping sign, plus the sign flip; integer flags 0..max(3, v0+2).
   Record the light at each point; 'needed' = scanned value with the light IN nearest to v0 in log distance; factor = needed/v0.
   Input role: 'upstream:<unit>' if another unit outputs it, else the field ledger role (master/derived/rail/knob/...) from field.wire's where-map, else 'dial'.
D2 S5 classes per light: NODE-FIXABLE-UPSTREAM (an upstream-computed input turns it IN -> the requirement is on that upstream unit's physics), NODE-FIXABLE-DIAL, NODE-FIXABLE-KNOB,
   NODE-STUCK (no single input turns it IN; pairs of its two widest-swing inputs then scanned on the same grids, step 0.5).
Labels unchanged: every 'needed' value is a requirement, never a derivation. Outputs added to cloud_runs/C436_nodedials.json under 'node_local' and to NODE_DIALS.md.
