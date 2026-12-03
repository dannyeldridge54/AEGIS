# PREREG C449 NODESLOT - every node can fold a missing term into itself (written 3 Dec 2026 ~22:05Z CT 16:02, before code or run)
Danny 15:58 CT: add the nodes' ability to fold it in.
Idea: a global move changes a quantity for every node that reads it (and breaks neighbours). A NODE SLOT changes only how ONE node reads one input: a correction factor f on input x
inside unit U's formula (U sees f*x, every other node still sees x). This is the standard place a missing leading-order term lives (a factor in one formula), and it is local by construction.
S1 for each failing light (lead board), for each numeric non-DATA input of its unit: the node-local IN window (C437 window, fine grid C447) gives the slot factor window [flo, fhi].
S2 the slot patch = wrap(U): fn(**dict(kw, x = f*kw[x])) with f = the window point nearest 1 (in log); scored by C443 patchfold.score (board fixed/broke, 13 vacua, +-5% perturbations).
S3 accept a slot if it fixes the light, breaks nothing, F3 >= 0.9 and F4 >= 0.8 -> NODE-SLOT-FIX; else the next input; none -> NODE-SLOT-NONE (the node cannot absorb it alone: needs a new input/mechanism).
S4 slot state: all accepted slots applied together, scored once -> joint fixed/broke; conflicts between slots folded back (drop the slot that breaks most, re-score, until clean).
S5 each accepted slot: EFT size delta = |ln f| at the node's epoch scale (C441 epochs) -> class (delta < 0.1 small correction / 0.1-1 O(1) / > 1 not a correction); lens proposer (C437, p_LE carried);
   a DERIVE TICKET naming the node, the input, the factor window and the question 'what term in U's formula supplies this factor'.
S6 web: slots are added to the C446 node web as a node property (nodes report their slot), so the web shows which nodes absorb their own tension and which pass it on.
TEETH: T1 slot f = 1 is the identity (net 0); T2 a slot only affects its own unit (a planted slot on U87 gs_m leaves U86/U45/U82 unchanged even though they read gs_m);
T3 on med_pk the trough slot on CL finds a factor window containing the true 0.25 and breaks nothing (local, unlike the global dose move).
Labels: slots are requirements on formulas (KNOB until a derivation supplies the term). Engine: nodeslot.py, `python wheel.py nodeslot` (any domain via FL.use). Outputs: cloud_runs/C449_nodeslot.json, NODE_SLOT.md.
